"""
Phase 1 Rigor Unit Tests:
1. Strict domain separation in MultiPhysicsLossEngine (turbofan vs. bearing)
2. PH90 normalized prognostic horizon & Clopper-Pearson binomial confidence bounds
3. Tucker Rank-(R1, R2, R3) HOSVD Eckart-Young spectral truncation error bound
"""
import os
import sys
import numpy as np
import torch

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.physics_losses import MultiPhysicsLossEngine
from src.utils import compute_ph90_percentage, clopper_pearson_ci, compute_tucker_hosvd_bound

def test_domain_separation_turbofan_zeroes_bearing_losses():
    engine = MultiPhysicsLossEngine(lambda_pde=0.1, lambda_paris=0.1, lambda_mono=0.5)
    B, T, N_phi = 2, 16, 16
    fields = {
        "pressure": torch.rand(B, T, N_phi) * 1e8,
        "film_thickness": torch.rand(B, T, N_phi) * 1e-6 + 1e-6,
        "crack_depth": torch.linspace(0.05, 0.5, T).view(1, T, 1).expand(B, T, 1),
        "hertz_stress": torch.ones(B, T, 1) * 5e8,
        "p_ratio": torch.linspace(12.0, 10.5, T).view(1, T).expand(B, T),
        "t_ratio": torch.linspace(2.2, 2.3, T).view(1, T).expand(B, T),
    }
    rul_pred = torch.linspace(100.0, 10.0, T).view(1, T).expand(B, T)
    rul_target = torch.linspace(100.0, 10.0, T).view(1, T).expand(B, T)

    _, m_turbo = engine(fields, rul_pred, rul_target, domain_mode="turbofan")
    assert m_turbo["loss_reynolds"] == 0.0, "Turbofan mode must NOT compute Reynolds EHL loss"
    assert m_turbo["loss_paris"] == 0.0, "Turbofan mode must NOT compute Paris crack loss"

    _, m_bearing = engine(fields, rul_pred, rul_target, domain_mode="bearing")
    assert m_bearing["loss_brayton"] == 0.0, "Bearing mode must NOT compute Brayton gas-path loss"
    assert m_bearing["loss_reynolds"] > 0.0, "Bearing mode must compute Reynolds EHL loss"

def test_ph90_and_clopper_pearson():
    yt = np.linspace(100.0, 10.0, 20)
    yp = yt.copy()
    yp[:5] += 30.0 # Early error, then within +/-10% for last 15/20 steps = 75%
    ph90 = compute_ph90_percentage(yt, yp, alpha=0.10)
    assert abs(ph90 - 75.0) < 1e-6

    lo, hi = clopper_pearson_ci(k_events=0, n_total=100, alpha=0.05)
    assert lo == 0.0 and 0.03 < hi < 0.04

def test_tucker_hosvd_truncation_bound():
    rng = np.random.default_rng(42)
    R = rng.normal(size=(16, 12, 12)) + 1j * rng.normal(size=(16, 12, 12))
    actual_err, upper_bound = compute_tucker_hosvd_bound(R, ranks=(8, 8, 8))
    assert actual_err <= upper_bound + 1e-8, f"Actual {actual_err} exceeded bound {upper_bound}"
