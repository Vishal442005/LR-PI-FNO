import torch
import torch.nn as nn
import numpy as np
from typing import Tuple, Dict

# =====================================================================
# Frequency-Domain Sobolev H^1 Derivative Engine (Algebraic j*omega)
# =====================================================================

def compute_fourier_derivatives_1d(v: torch.Tensor, dt: float = 1.0) -> torch.Tensor:
    B, T, C = v.shape
    orig_dtype = v.dtype
    # Compute real Fast Fourier Transform along temporal dimension in float32
    v_fft = torch.fft.rfft(v.float().contiguous(), dim=1) # shape: (B, T//2 + 1, C)
    
    # Generate continuous circular frequency grid omega = 2 * pi * k / (T * dt)
    freqs = torch.fft.rfftfreq(T, d=dt, device=v.device) # shape: (T//2 + 1,)
    omega = 2.0 * np.pi * freqs.unsqueeze(0).unsqueeze(-1) # shape: (1, T//2 + 1, 1)
    
    # Multiply by complex j * omega
    j = torch.tensor(1j, device=v.device, dtype=v_fft.dtype)
    dv_fft = j * omega * v_fft
    
    # Inverse RFFT to return to time domain
    dv_dt = torch.fft.irfft(dv_fft, n=T, dim=1).to(orig_dtype)
    return dv_dt

def compute_fourier_spatial_derivatives_2d(p: torch.Tensor, dphi: float = 2.0 * np.pi / 64) -> torch.Tensor:
    B, T, N_phi = p.shape
    orig_dtype = p.dtype
    p_fft = torch.fft.rfft(p.float().contiguous(), dim=2)
    freqs = torch.fft.rfftfreq(N_phi, d=dphi, device=p.device)
    k_phi = 2.0 * np.pi * freqs.unsqueeze(0).unsqueeze(0)
    j = torch.tensor(1j, device=p.device, dtype=p_fft.dtype)
    dp_fft = j * k_phi * p_fft
    dp_dphi = torch.fft.irfft(dp_fft, n=N_phi, dim=2).to(orig_dtype)
    return dp_dphi

# =====================================================================
# Coupled Multi-Physics Governing Losses
# =====================================================================

class MultiPhysicsLossEngine(nn.Module):
    """
    Computes residuals for:
    1. Elastohydrodynamic Lubrication (EHL) Reynolds Equation
    2. Paris-Erdogan Fatigue Crack Propagation Law with Irreversibility
    3. Brayton Gas-Path Entropy Degradation Law
    """
    def __init__(
        self,
        lambda_pde: float = 0.1,
        lambda_paris: float = 0.1,
        lambda_mono: float = 0.5,
        eta_0: float = 0.04,        # Base lubricant dynamic viscosity (Pa*s)
        alpha_p: float = 2.2e-8,    # Barus piezo-viscous coefficient (Pa^-1)
        beta_T: float = 0.03,       # Viscosity thermal coefficient (K^-1)
        C_paris: float = 2.5e-11,   # Paris-Erdogan material crack rate
        m_paris: float = 3.2,       # Paris exponent
        gamma_air: float = 1.4      # Specific heat ratio for air
    ):
        super().__init__()
        self.lambda_pde = lambda_pde
        self.lambda_paris = lambda_paris
        self.lambda_mono = lambda_mono
        self.eta_0 = eta_0
        self.alpha_p = alpha_p
        self.beta_T = beta_T
        self.C_paris = C_paris
        self.m_paris = m_paris
        self.gamma_air = gamma_air

    def barus_roelands_viscosity(self, p: torch.Tensor, T: torch.Tensor, T_0: float = 313.15) -> torch.Tensor:
        """Dynamic piezo-viscous thermal viscosity: eta(p, T) = eta_0 * exp(alpha_p*p - beta_T*(T - T_0))."""
        # Clamp p and T to physical ranges
        p_clamped = torch.clamp(p, min=0.0, max=2.5e9) # max 2.5 GPa contact pressure
        T_clamped = torch.clamp(T, min=280.0, max=450.0)
        return self.eta_0 * torch.exp(self.alpha_p * p_clamped - self.beta_T * (T_clamped - T_0))

    def reynolds_ehl_residual(
        self,
        p: torch.Tensor,
        h: torch.Tensor,
        T: torch.Tensor,
        omega_shaft: torch.Tensor,
        rho: float = 870.0
    ) -> torch.Tensor:
        """
        Computes the residual of the 1D circumferential Elastohydrodynamic Reynolds Equation:
            R_reynolds = ∂_phi( (rho * h^3 / (12 * eta)) * ∂_phi p ) - (omega/2) * ∂_phi(rho * h) - ∂_t(rho * h)
        """
        eta = self.barus_roelands_viscosity(p, T)
        dp_dphi = compute_fourier_spatial_derivatives_2d(p)
        
        # Flux term: (rho * h^3 / 12*eta) * ∂p/∂phi
        flux = (rho * (h ** 3) / (12.0 * eta + 1e-6)) * dp_dphi
        dflux_dphi = compute_fourier_spatial_derivatives_2d(flux)
        
        # Couette wedge term: (omega_shaft / 2) * ∂(rho * h)/∂phi
        drhoh_dphi = compute_fourier_spatial_derivatives_2d(rho * h)
        wedge_term = (omega_shaft.view(-1, 1, 1) / 2.0) * drhoh_dphi
        
        # Squeeze term: ∂(rho * h)/∂t
        squeeze_term = compute_fourier_derivatives_1d(rho * h)
        
        residual = dflux_dphi - wedge_term - squeeze_term
        # Sobolev H^1 norm: L2 norm of residual + L2 norm of its spatial derivative
        h1_loss = torch.mean(residual ** 2) + 0.1 * torch.mean(compute_fourier_spatial_derivatives_2d(residual) ** 2)
        return h1_loss

    def paris_erdogan_residual(
        self,
        a_crack: torch.Tensor,
        sigma_hertz: torch.Tensor,
        f_load: float = 30.0
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        """
        Stochastic Paris-Erdogan Fatigue Crack Growth:
            da/dt = f_load * C_paris * (Y * Delta_sigma * sqrt(pi * a))^m
        subject to strict irreversibility: da/dt >= 0 (no self-healing crack!).
        """
        da_dt = compute_fourier_derivatives_1d(a_crack)
        Y_geom = 1.12
        a_pos = torch.clamp(a_crack, min=1e-5, max=10.0) # mm
        
        # Stress intensity factor Delta_K in MPa * sqrt(m)
        sigma_mpa = sigma_hertz * 1e-6 # Convert Pa to MPa
        delta_K = Y_geom * sigma_mpa * torch.sqrt(np.pi * a_pos * 1e-3)
        delta_K = torch.clamp(delta_K, min=0.0, max=100.0)
        
        # da/dt in mm/cycle (multiply m/cycle by 1e3)
        da_dt_theory = f_load * (self.C_paris * 1e3) * (delta_K ** self.m_paris)
        ode_residual = torch.mean((da_dt - da_dt_theory) ** 2)
        
        # Monotonicity penalty: penalize any negative crack growth da/dt < 0
        mono_penalty = torch.mean(torch.relu(-da_dt))
        return ode_residual, mono_penalty

    def brayton_efficiency_residual(
        self,
        p_ratio: torch.Tensor,
        t_ratio: torch.Tensor,
        rul_pred: torch.Tensor
    ) -> Tuple[torch.Tensor, torch.Tensor]:
        """
        Brayton Cycle Polytropic Compressor Efficiency:
            eta_comp = ((P30/P24)^((gamma-1)/gamma) - 1) / ((T30/T24) - 1)
        Penalizes positive efficiency spikes (d_eta/dt > 0) and non-monotonic RUL increases.
        """
        exponent = (self.gamma_air - 1.0) / self.gamma_air
        eta_comp = (torch.pow(torch.clamp(p_ratio, min=1.01), exponent) - 1.0) / (torch.clamp(t_ratio, min=1.01) - 1.0)
        
        deta_dt = compute_fourier_derivatives_1d(eta_comp.unsqueeze(-1)).squeeze(-1)
        drul_dt = compute_fourier_derivatives_1d(rul_pred.unsqueeze(-1)).squeeze(-1)
        
        # Penalize thermodynamic efficiency improvement without overhaul: deta/dt > 0
        brayton_mono = torch.mean(torch.relu(deta_dt))
        # Penalize non-monotonic RUL self-healing: drul/dt > 0 (strictly drul/dt <= -1 ideal)
        rul_mono = torch.mean(torch.relu(drul_dt + 0.8))
        return brayton_mono, rul_mono

    def forward(
        self,
        fields: Dict[str, torch.Tensor],
        rul_pred: torch.Tensor,
        rul_target: torch.Tensor,
        domain_mode: str = "auto"
    ) -> Tuple[torch.Tensor, Dict[str, float]]:
        """
        Domain-separated composite physics-informed loss:
            - domain_mode="turbofan" (C-MAPSS / N-CMAPSS): enforces Brayton thermodynamic
              efficiency monotonicity + RUL degradation-rate monotonicity; strictly zeroes EHL/Paris.
            - domain_mode="bearing" (PRONOSTIA / XJTU-SY): enforces 1D EHL Reynolds PDE +
              Paris-Erdogan fatigue crack ODE + crack irreversibility; strictly zeroes Brayton.
        """
        if domain_mode not in ("auto", "turbofan", "bearing"):
            raise ValueError(f"Unsupported domain_mode: {domain_mode}")

        # 1. Data loss on RUL
        rul_error = torch.mean((rul_pred - rul_target) ** 2)

        reynolds_loss = torch.tensor(0.0, device=rul_pred.device)
        paris_loss = torch.tensor(0.0, device=rul_pred.device)
        crack_mono = torch.tensor(0.0, device=rul_pred.device)
        brayton_mono = torch.tensor(0.0, device=rul_pred.device)
        rul_mono = torch.tensor(0.0, device=rul_pred.device)

        use_bearing = (domain_mode == "bearing") or (
            domain_mode == "auto" and ("pressure" in fields and "film_thickness" in fields)
        )
        use_turbofan = (domain_mode == "turbofan") or (
            domain_mode == "auto" and ("p_ratio" in fields and "t_ratio" in fields)
        )

        # 2. Bearing Domain: Reynolds EHL PDE + Paris-Erdogan Crack Growth ODE
        if use_bearing:
            if "pressure" in fields and "film_thickness" in fields:
                reynolds_loss = self.reynolds_ehl_residual(
                    fields["pressure"],
                    fields["film_thickness"],
                    fields.get("temperature", torch.ones_like(fields["pressure"]) * 320.0),
                    fields.get("omega", torch.ones(fields["pressure"].shape[0], device=rul_pred.device) * 188.5)
                )
            if "crack_depth" in fields and "hertz_stress" in fields:
                paris_loss, crack_mono = self.paris_erdogan_residual(
                    fields["crack_depth"],
                    fields["hertz_stress"]
                )
            elif "crack_depth" in fields and fields["crack_depth"].ndim == 3:
                da_dt = compute_fourier_derivatives_1d(fields["crack_depth"])
                crack_mono = torch.mean(torch.relu(-da_dt))

        # 3. Turbofan Domain: Brayton Thermodynamic Efficiency + Degradation-Rate Monotonicity
        if use_turbofan:
            if "p_ratio" in fields and "t_ratio" in fields:
                brayton_mono, rul_mono = self.brayton_efficiency_residual(
                    fields["p_ratio"],
                    fields["t_ratio"],
                    rul_pred
                )
            else:
                drul_dt = compute_fourier_derivatives_1d(rul_pred.unsqueeze(-1)).squeeze(-1)
                rul_mono = torch.mean(torch.relu(drul_dt + 0.8))

        # Composite total
        loss_total = (
            rul_error
            + self.lambda_pde * reynolds_loss
            + self.lambda_paris * paris_loss
            + self.lambda_mono * (crack_mono + brayton_mono + rul_mono)
        )

        metrics = {
            "loss_data": float(rul_error.item()),
            "loss_reynolds": float(reynolds_loss.item()),
            "loss_paris": float(paris_loss.item()),
            "loss_brayton": float(brayton_mono.item()),
            "loss_mono": float((crack_mono + brayton_mono + rul_mono).item()),
            "loss_total": float(loss_total.item())
        }
        return loss_total, metrics
