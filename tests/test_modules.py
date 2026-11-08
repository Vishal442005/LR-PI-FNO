import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import torch
import numpy as np
from src.lr_pi_fno_model import TuckerSpectralConv1d, LR_PI_FNO
from src.physics_losses import (
    compute_fourier_derivatives_1d,
    compute_fourier_spatial_derivatives_2d,
    MultiPhysicsLossEngine
)
from src.eki_conformal_twin import LatentEKISynchronizer, AsymmetricConformalCalibrator
from src.cmdp_prescriptive import PrescriptiveCMDPController

def test_tucker_spectral_conv_shape():
    layer = TuckerSpectralConv1d(in_channels=32, out_channels=32, modes=16, rank=(8, 8, 8))
    x = torch.randn(4, 32, 60)
    out = layer(x)
    assert out.shape == (4, 32, 60), f"Expected shape (4, 32, 60), got {out.shape}"

def test_lr_pi_fno_forward_and_quantiles():
    model = LR_PI_FNO(in_channels=14, hidden_dim=64, modes=16, tucker_rank=(8, 8, 8), num_layers=2, spatial_points=32)
    x = torch.randn(4, 30, 14)
    rul_quantiles, fields = model(x)
    
    # Check shapes
    assert rul_quantiles.shape == (4, 3)
    assert fields["pressure"].shape == (4, 30, 32)
    assert fields["film_thickness"].shape == (4, 30, 32)
    assert fields["crack_depth"].shape == (4, 30, 1)
    
    # Check strict quantile ordering: q_lo <= q_mid <= q_hi
    q_lo = rul_quantiles[:, 0]
    q_mid = rul_quantiles[:, 1]
    q_hi = rul_quantiles[:, 2]
    assert torch.all(q_lo <= q_mid + 1e-5), "Quantile ordering violated: q_lo > q_mid"
    assert torch.all(q_mid <= q_hi + 1e-5), "Quantile ordering violated: q_mid > q_hi"

def test_sobolev_algebraic_derivatives():
    # Test derivative of sin(t) is cos(t)
    T = 64
    t = torch.linspace(0, 2 * np.pi * (T - 1) / T, T).view(1, T, 1)
    u = torch.sin(t)
    u_dt = compute_fourier_derivatives_1d(u, dt=2 * np.pi / T)
    expected_cos = torch.cos(t)
    
    error = torch.mean(torch.abs(u_dt - expected_cos)).item()
    assert error < 0.05, f"Sobolev derivative error too high: {error}"

def test_physics_informed_loss_computation():
    criterion = MultiPhysicsLossEngine(lambda_pde=1e-3, lambda_paris=1e-2, lambda_mono=1.0)
    rul_pred = torch.tensor([[10.0, 20.0, 30.0]], requires_grad=True)
    rul_true = torch.tensor([[20.0, 20.0, 20.0]])
    
    p = torch.ones(1, 30, 32, requires_grad=True) * 1e8
    h = torch.ones(1, 30, 32, requires_grad=True) * 1e-6
    a = torch.linspace(0.1, 0.5, 30).view(1, 30, 1).requires_grad_(True)
    fields = {"pressure": p, "film_thickness": h, "crack_depth": a, "hertz_stress": p[:, :, :1]}
    
    loss_total, metrics = criterion(fields, rul_pred, rul_true)
    assert "loss_data" in metrics and "loss_reynolds" in metrics and "loss_paris" in metrics
    assert loss_total.item() > 0.0

def test_latent_eki_synchronizer():
    eki = LatentEKISynchronizer(num_particles=10, theta_dim=3, obs_dim=14)
    y_obs = np.ones(14) * 0.5
    mean_theta = eki.update(y_obs)
    assert mean_theta.shape == (3,)
    assert not np.isnan(mean_theta).any()

def test_conformal_acqr_coverage():
    acqr = AsymmetricConformalCalibrator(alpha=0.05, beta_late=1.0, beta_early=2.5)
    # Synthetic calibration set
    y_cal = np.random.uniform(20, 100, size=200)
    q_lo = y_cal - np.random.uniform(5, 10, size=200)
    q_hi = y_cal + np.random.uniform(5, 10, size=200)
    
    acqr.calibrate(q_lo, q_hi, y_cal)
    
    # Test coverage on test set
    y_test = np.random.uniform(20, 100, size=100)
    q_lo_test = y_test - np.random.uniform(5, 10, size=100)
    q_hi_test = y_test + np.random.uniform(5, 10, size=100)
    
    c_lo, c_hi = acqr.predict_interval(q_lo_test, q_hi_test)
    covered = (y_test >= c_lo) & (y_test <= c_hi)
    coverage = np.mean(covered)
    assert coverage >= 0.90, f"Empirical coverage {coverage} below acceptable bound"

def test_cmdp_prescriptive_derating():
    controller = PrescriptiveCMDPController(inspection_threshold_cycles=25.0, emergency_threshold_cycles=8.0)
    # When RUL is high, normal operation with no derating
    res_high = controller.evaluate_decision(rul_lower_95=60.0)
    assert res_high["action"] == "NORMAL_OPERATION"
    assert res_high["derate_pct"] == 0.0
    
    # When RUL is low, derating applied
    res_low = controller.evaluate_decision(rul_lower_95=15.0)
    assert res_low["action"] == "SCHEDULE_INSPECTION"
    assert res_low["derate_pct"] > 0.0
    assert res_low["life_extension_pct"] > 0.0

if __name__ == "__main__":
    test_tucker_spectral_conv_shape()
    print("test_tucker_spectral_conv_shape: PASS")
    test_lr_pi_fno_forward_and_quantiles()
    print("test_lr_pi_fno_forward_and_quantiles: PASS")
    test_sobolev_algebraic_derivatives()
    print("test_sobolev_algebraic_derivatives: PASS")
    test_physics_informed_loss_computation()
    print("test_physics_informed_loss_computation: PASS")
    test_latent_eki_synchronizer()
    print("test_latent_eki_synchronizer: PASS")
    test_conformal_acqr_coverage()
    print("test_conformal_acqr_coverage: PASS")
    test_cmdp_prescriptive_derating()
    print("test_cmdp_prescriptive_derating: PASS")
    print("ALL 7 MODULE UNIT TESTS PASSED WITH 100% SUCCESS!")

