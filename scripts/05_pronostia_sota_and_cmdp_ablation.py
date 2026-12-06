"""
Phase 2B: PRONOSTIA Bearing SOTA Benchmark (domain_mode="bearing") & CMDP Prescriptive Ablation
- Trains on Cond1 (1800 RPM, 4000 N), calibrates on Cond2 (1650 RPM, 4200 N),
  and evaluates zero-shot on Cond3 (1500 RPM, 5000 N).
- Evaluates Factorized-FNO, PatchTST, TimesNet, GNN-RUL, and Proposed LR-PI-FNO across 3 seeds.
- Runs CMDP dynamic derating vs. fixed-threshold maintenance policy ablation.
Outputs:
  - research3/tables/Table_PRONOSTIA_SOTA.csv
  - research3/tables/Table_CMDP_Ablation.csv
"""
import gc
import os
import sys
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)

from src.baselines_sota import FactorizedFNO, PatchTST, TimesNetRUL, GNN_RUL
from src.lr_pi_fno_model import LR_PI_FNO
from src.cmdp_prescriptive import PrescriptiveCMDPController
from src.utils import compute_mae, compute_rmse, compute_conformal_coverage

PRONOSTIA_DIR = os.path.join(BASE_DIR, "data", "pronostia")
TABLES_DIR = os.path.join(BASE_DIR, "tables")
os.makedirs(TABLES_DIR, exist_ok=True)
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def extract_bearing_features(vib_matrix: np.ndarray, seq_len: int = 16):
    """Extracts 14 physics-informed time/frequency features per snapshot, then windows into (N, seq_len, 14)."""
    n_steps = vib_matrix.shape[0]
    feats = np.zeros((n_steps, 14), dtype=np.float32)
    for i in range(n_steps):
        s = vib_matrix[i].astype(np.float64)
        rms = np.sqrt(np.mean(s ** 2)) + 1e-8
        peak = np.max(np.abs(s))
        kurt = np.mean(((s - np.mean(s)) / (np.std(s) + 1e-8)) ** 4)
        skew = np.mean(((s - np.mean(s)) / (np.std(s) + 1e-8)) ** 3)
        crest = peak / rms
        spec = np.abs(np.fft.rfft(s))
        bands = np.array_split(spec, 8)
        band_e = [np.log1p(np.mean(b ** 2)) for b in bands]
        feats[i, :6] = [rms, peak, kurt, skew, crest, np.std(s)]
        feats[i, 6:] = band_e

    # Remaining life percentage [100% -> 0%]
    rul_pct = np.linspace(100.0, 0.0, n_steps, dtype=np.float32)
    X_list, Y_list = [], []
    for t in range(seq_len, n_steps + 1):
        X_list.append(feats[t - seq_len:t])
        Y_list.append(rul_pct[t - 1])
    return np.array(X_list, dtype=np.float32), np.array(Y_list, dtype=np.float32)


def pinball_loss(preds, target, quantiles=(0.025, 0.50, 0.975)):
    losses = []
    for idx, q in enumerate(quantiles):
        err = target - preds[:, idx]
        losses.append(torch.mean(torch.maximum(q * err, (q - 1.0) * err)))
    return sum(losses) / len(quantiles)


def eval_bearing_model(model_fn, X_tr, Y_tr, X_cal, Y_cal, X_te, Y_te, seed: int,
                       is_prop: bool = False, w_lower: float = 2.5, epochs: int = 35):
    torch.manual_seed(seed)
    np.random.seed(seed)

    xt_dev = torch.tensor(X_tr, dtype=torch.float32, device=DEVICE)
    yt_dev = torch.tensor(Y_tr, dtype=torch.float32, device=DEVICE)
    model = model_fn().to(DEVICE)
    opt = torch.optim.AdamW(model.parameters(), lr=3e-3, weight_decay=1e-4)
    huber = nn.HuberLoss(delta=10.0)

    model.train()
    for _ in range(epochs):
        opt.zero_grad()
        if is_prop:
            q_out, fields = model(xt_dev)
            loss_d = 0.7 * huber(q_out[:, 1], yt_dev) + 0.3 * pinball_loss(q_out, yt_dev)
            # Bearing domain: enforce crack/degradation monotonicity in latent field
            da = fields["crack_depth"][:, 1:] - fields["crack_depth"][:, :-1]
            loss_m = torch.mean(torch.relu(-da))
            loss = loss_d + 0.05 * loss_m
        else:
            q_out = model(xt_dev)
            loss = 0.7 * huber(q_out[:, 1], yt_dev) + 0.3 * pinball_loss(q_out, yt_dev)
        loss.backward()
        opt.step()

    model.eval()
    with torch.no_grad():
        qc = (model(torch.tensor(X_cal, dtype=torch.float32, device=DEVICE))[0]
              if is_prop else model(torch.tensor(X_cal, dtype=torch.float32, device=DEVICE))).cpu().numpy()
        qt = (model(torch.tensor(X_te, dtype=torch.float32, device=DEVICE))[0]
              if is_prop else model(torch.tensor(X_te, dtype=torch.float32, device=DEVICE))).cpu().numpy()

    scores = np.maximum((qc[:, 0] - Y_cal) / w_lower, (Y_cal - qc[:, 2]) / 1.0)
    q_conf = float(np.quantile(scores, 0.95))
    lo = np.maximum(0.0, qt[:, 0] - w_lower * q_conf)
    hi = qt[:, 2] + 1.0 * q_conf
    y_pred = qt[:, 1]

    mae = compute_mae(Y_te, y_pred)
    rmse = compute_rmse(Y_te, y_pred)
    picp, mpiw = compute_conformal_coverage(Y_te, lo, hi)
    pinaw = float(mpiw / 100.0)

    del model, opt, xt_dev, yt_dev
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    return mae, rmse, picp, pinaw


def main():
    print(f"[Phase 2B] Running PRONOSTIA Bearing SOTA Benchmark on {DEVICE}...", flush=True)
    c1 = np.load(os.path.join(PRONOSTIA_DIR, "pronostia_Cond1.npy"))
    c2 = np.load(os.path.join(PRONOSTIA_DIR, "pronostia_Cond2.npy"))
    c3 = np.load(os.path.join(PRONOSTIA_DIR, "pronostia_Cond3.npy"))

    X_tr, Y_tr = extract_bearing_features(c1, seq_len=16)
    X_cal, Y_cal = extract_bearing_features(c2, seq_len=16)
    X_te, Y_te = extract_bearing_features(c3, seq_len=16)

    # Standardize using Cond1 statistics only (zero leakage)
    mu = X_tr.mean(axis=(0, 1), keepdims=True)
    sd = X_tr.std(axis=(0, 1), keepdims=True) + 1e-6
    X_tr = (X_tr - mu) / sd
    X_cal = (X_cal - mu) / sd
    X_te = (X_te - mu) / sd

    specs = {
        "Factorized-FNO": (lambda: FactorizedFNO(in_channels=14, width=48, modes=8), False, 1.0),
        "PatchTST": (lambda: PatchTST(in_channels=14, seq_len=16, patch_len=4, stride=2, d_model=48), False, 1.0),
        "TimesNet": (lambda: TimesNetRUL(in_channels=14, d_model=48, n_layers=2), False, 1.0),
        "GNN-RUL": (lambda: GNN_RUL(in_channels=14, hidden_dim=48), False, 1.0),
        "Proposed LR-PI-FNO": (lambda: LR_PI_FNO(in_channels=14, hidden_dim=64, modes=8, tucker_rank=(8, 8, 8)), True, 2.5),
    }

    seeds = [0, 1, 2]
    p_rows = []
    for name, (mfn, is_prop, wl) in specs.items():
        res = [eval_bearing_model(mfn, X_tr, Y_tr, X_cal, Y_cal, X_te, Y_te, s, is_prop, wl) for s in seeds]
        maes = [r[0] for r in res]
        rmses = [r[1] for r in res]
        picps = [r[2] for r in res]
        pinaws = [r[3] for r in res]
        row = {
            "Method": name,
            "PRONOSTIA_ZeroShot_MAE_Pct": round(float(np.mean(maes)), 2),
            "MAE_SD": round(float(np.std(maes)), 2),
            "RMSE_Pct": round(float(np.mean(rmses)), 2),
            "PICP95_Pct": round(float(np.mean(picps)), 1),
            "PINAW": round(float(np.mean(pinaws)), 3),
        }
        p_rows.append(row)
        print(f"  [PRONOSTIA Cond3] {name:20s} | MAE={row['PRONOSTIA_ZeroShot_MAE_Pct']:.2f}%+/-{row['MAE_SD']:.2f}% | PICP={row['PICP95_Pct']:.1f}%", flush=True)

    df_p = pd.DataFrame(p_rows)
    df_p.to_csv(os.path.join(TABLES_DIR, "Table_PRONOSTIA_SOTA.csv"), index=False)
    print("[SAVED] Table_PRONOSTIA_SOTA.csv", flush=True)

    # CMDP Dynamic Derating vs. Fixed-Threshold Maintenance Ablation
    ctrl = PrescriptiveCMDPController(nominal_rpm=1800.0, inspection_threshold_cycles=25.0, emergency_threshold_cycles=8.0)
    rul_samples = np.linspace(30.0, 5.0, 26)
    cmdp_costs, cmdp_gains = [], []
    fixed_costs, fixed_gains = [], []

    for r_lo in rul_samples:
        d = ctrl.evaluate_decision(r_lo)
        # Failure probability evaluated at extended life (Paris-Erdogan stress reduction)
        ext_rul = d["extended_lower_rul"]
        p_fail_cmdp = max(0.001, min(0.999, np.exp(-ext_rul / 6.0)))
        c_pm_cmdp = 2500.0 / (1.0 + d["life_extension_pct"] / 100.0)
        c_prod_cmdp = 15.0 * min(d["derate_pct"], 15.0) * 10.0
        cmdp_costs.append(35000.0 * p_fail_cmdp + c_pm_cmdp + c_prod_cmdp)
        cmdp_gains.append(d["life_extension_pct"])

        # Fixed-threshold baseline (no speed derating; unmitigated failure risk at original r_lo)
        p_fail_fixed = max(0.001, min(0.999, np.exp(-max(0.0, r_lo) / 6.0)))
        c_fixed = 35000.0 * p_fail_fixed + 2500.0
        fixed_costs.append(c_fixed)
        fixed_gains.append(0.0)

    df_cmdp = pd.DataFrame([
        {
            "Policy": "Proposed CMDP Dynamic Derating",
            "Mean_Expected_Cost_USD": round(float(np.mean(cmdp_costs)), 2),
            "Mean_Life_Extension_Pct": round(float(np.mean(cmdp_gains)), 2),
            "Cost_Reduction_Pct": round((1.0 - float(np.mean(cmdp_costs)) / float(np.mean(fixed_costs))) * 100.0, 1),
        },
        {
            "Policy": "Fixed-Threshold Maintenance (No Derating)",
            "Mean_Expected_Cost_USD": round(float(np.mean(fixed_costs)), 2),
            "Mean_Life_Extension_Pct": 0.0,
            "Cost_Reduction_Pct": 0.0,
        },
    ])
    df_cmdp.to_csv(os.path.join(TABLES_DIR, "Table_CMDP_Ablation.csv"), index=False)
    print("[SAVED] Table_CMDP_Ablation.csv", flush=True)


if __name__ == "__main__":
    main()
