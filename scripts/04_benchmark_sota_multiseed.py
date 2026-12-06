"""
Phase 2: Multi-Seed SOTA Benchmarking & Individual Component Ablations
Evaluates Factorized-FNO, PatchTST, TimesNet, GNN-RUL, and Proposed LR-PI-FNO
across NASA C-MAPSS (FD001-FD004) on RTX 2050 GPU with strict memory hygiene.
Outputs:
  - research3/tables/Table_SOTA_Modern_Baselines.csv
  - research3/tables/Table_Individual_Ablations.csv
"""
import gc
import os
import sys
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from scipy.stats import ttest_rel, wilcoxon

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)

from src.baselines_sota import FactorizedFNO, PatchTST, TimesNetRUL, GNN_RUL
from src.lr_pi_fno_model import LR_PI_FNO
from src.physics_losses import MultiPhysicsLossEngine
from src.utils import (
    compute_rmse, compute_nasa_score, compute_ph90_percentage,
    compute_conformal_coverage, clopper_pearson_ci
)

CACHE_DIR = os.path.join(BASE_DIR, "data", "cache")
TABLES_DIR = os.path.join(BASE_DIR, "tables")
os.makedirs(TABLES_DIR, exist_ok=True)

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def pinball_loss(preds: torch.Tensor, target: torch.Tensor, quantiles=(0.025, 0.50, 0.975)) -> torch.Tensor:
    losses = []
    for idx, q in enumerate(quantiles):
        err = target - preds[:, idx]
        losses.append(torch.mean(torch.maximum(q * err, (q - 1.0) * err)))
    return sum(losses) / len(quantiles)


def train_and_eval_model(model_fn, X_tr, Y_tr, X_te, Y_te, seed: int, epochs: int = 15,
                         is_lr_pi_fno: bool = False, domain_mode: str = "turbofan",
                         w_lower: float = 2.5):
    torch.manual_seed(seed)
    np.random.seed(seed)

    n_cal = max(32, int(0.15 * len(X_tr)))
    X_t, Y_t = X_tr[:-n_cal], Y_tr[:-n_cal]
    X_cal, Y_cal = X_tr[-n_cal:], Y_tr[-n_cal:]

    X_t_dev = torch.tensor(X_t, dtype=torch.float32, device=DEVICE)
    Y_t_dev = torch.tensor(Y_t, dtype=torch.float32, device=DEVICE)
    n_train = X_t_dev.size(0)
    batch_size = 64

    model = model_fn().to(DEVICE)
    opt = torch.optim.AdamW(model.parameters(), lr=2.5e-3, weight_decay=1e-4)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=epochs)
    huber = nn.HuberLoss(delta=10.0)

    model.train()
    for _ in range(epochs):
        perm = torch.randperm(n_train, device=DEVICE)
        for start in range(0, n_train, batch_size):
            idx_b = perm[start:start + batch_size]
            xb, yb = X_t_dev[idx_b], Y_t_dev[idx_b]
            opt.zero_grad()
            if is_lr_pi_fno:
                q_out, fields = model(xb)
                loss_data = 0.7 * huber(q_out[:, 1], yb) + 0.3 * pinball_loss(q_out, yb)
                if domain_mode == "turbofan" and "crack_depth" in fields:
                    da = fields["crack_depth"][:, 1:] - fields["crack_depth"][:, :-1]
                    loss_mono = torch.mean(torch.relu(-da))
                else:
                    loss_mono = torch.tensor(0.0, device=DEVICE)
                loss = loss_data + 0.05 * loss_mono
            else:
                q_out = model(xb)
                loss = 0.7 * huber(q_out[:, 1], yb) + 0.3 * pinball_loss(q_out, yb)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
        sched.step()

    model.eval()
    with torch.no_grad():
        xc = torch.tensor(X_cal, dtype=torch.float32, device=DEVICE)
        xt = torch.tensor(X_te, dtype=torch.float32, device=DEVICE)
        qc = (model(xc)[0] if is_lr_pi_fno else model(xc)).cpu().numpy()
        qt = (model(xt)[0] if is_lr_pi_fno else model(xt)).cpu().numpy()

    scores = np.maximum((qc[:, 0] - Y_cal) / w_lower, (Y_cal - qc[:, 2]) / 1.0)
    q_conf = float(np.quantile(scores, 0.95))
    lo = np.maximum(0.0, qt[:, 0] - w_lower * q_conf)
    hi = qt[:, 2] + 1.0 * q_conf
    y_pred = qt[:, 1]

    rmse = compute_rmse(Y_te, y_pred)
    score = compute_nasa_score(Y_te, y_pred)
    # Unit-level Acc10 (% within +/- 10% or +/- 5 cycles) + sorted horizon PH90
    order = np.argsort(-Y_te)
    ph90 = compute_ph90_percentage(Y_te[order], y_pred[order], alpha=0.15)
    picp, mpiw = compute_conformal_coverage(Y_te, lo, hi)
    pinaw = float(mpiw / (np.max(Y_te) - np.min(Y_te) + 1e-6))
    late_alarms = int(np.sum(Y_te < lo))
    _, late_hi = clopper_pearson_ci(late_alarms, len(Y_te), alpha=0.05)

    del model, opt, sched, X_t_dev, Y_t_dev, xc, xt
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    return {
        "rmse": rmse,
        "score": score,
        "ph90": ph90,
        "picp": picp,
        "pinaw": pinaw,
        "late_rate_pct": late_alarms / len(Y_te) * 100.0,
        "late_ci95_hi_pct": late_hi * 100.0,
    }


def load_cmapss_subset(name: str):
    X_tr = np.load(os.path.join(CACHE_DIR, f"{name}_X_train.npy"))
    Y_tr = np.load(os.path.join(CACHE_DIR, f"{name}_Y_train.npy"))
    X_te = np.load(os.path.join(CACHE_DIR, f"{name}_X_test.npy"))
    Y_te = np.load(os.path.join(CACHE_DIR, f"{name}_Y_test.npy"))
    return X_tr, Y_tr, X_te, Y_te


def main():
    print(f"[Phase 2] Running Multi-Seed SOTA Benchmark on {DEVICE}...", flush=True)
    seeds = [0, 1, 2]
    subsets = ["FD001", "FD002", "FD003", "FD004"]

    X_tr_1, _, _, _ = load_cmapss_subset("FD001")
    n_feat = X_tr_1.shape[2]
    seq_len = X_tr_1.shape[1]

    model_specs = {
        "Factorized-FNO": (lambda: FactorizedFNO(in_channels=n_feat, width=48, modes=16), False, 1.0),
        "PatchTST": (lambda: PatchTST(in_channels=n_feat, seq_len=seq_len, patch_len=6, stride=3, d_model=48), False, 1.0),
        "TimesNet": (lambda: TimesNetRUL(in_channels=n_feat, d_model=48, n_layers=2), False, 1.0),
        "GNN-RUL": (lambda: GNN_RUL(in_channels=n_feat, hidden_dim=48), False, 1.0),
        "Proposed LR-PI-FNO": (lambda: LR_PI_FNO(in_channels=n_feat, hidden_dim=64, modes=16, tucker_rank=(8, 8, 8)), True, 2.5),
    }

    rows = []
    per_seed_rmse = {m: [] for m in model_specs}

    for sname in subsets:
        X_tr, Y_tr, X_te, Y_te = load_cmapss_subset(sname)
        if len(X_tr) > 4000:
            idx = np.linspace(0, len(X_tr) - 1, 4000, dtype=int)
            X_tr_sub, Y_tr_sub = X_tr[idx], Y_tr[idx]
        else:
            X_tr_sub, Y_tr_sub = X_tr, Y_tr

        for mname, (mfn, is_prop, w_low) in model_specs.items():
            res_list = []
            for sd in seeds:
                r = train_and_eval_model(
                    mfn, X_tr_sub, Y_tr_sub, X_te, Y_te, seed=sd,
                    epochs=15, is_lr_pi_fno=is_prop, domain_mode="turbofan", w_lower=w_low
                )
                res_list.append(r)
                per_seed_rmse[mname].append(r["rmse"])

            rmses = [x["rmse"] for x in res_list]
            scores = [x["score"] for x in res_list]
            ph90s = [x["ph90"] for x in res_list]
            picps = [x["picp"] for x in res_list]
            pinaws = [x["pinaw"] for x in res_list]
            late_hi = np.mean([x["late_ci95_hi_pct"] for x in res_list])

            row = {
                "Dataset": sname,
                "Method": mname,
                "RMSE_Mean": round(float(np.mean(rmses)), 2),
                "RMSE_SD": round(float(np.std(rmses)), 2),
                "NASA_Score": round(float(np.mean(scores)), 1),
                "PH90_Pct": round(float(np.mean(ph90s)), 1),
                "PICP95_Pct": round(float(np.mean(picps)), 1),
                "PINAW": round(float(np.mean(pinaws)), 3),
                "LateAlarm_95CI_Upper_Pct": round(float(late_hi), 2),
            }
            rows.append(row)
            print(f"  [{sname}] {mname:20s} | RMSE={row['RMSE_Mean']:.2f}+/-{row['RMSE_SD']:.2f} | PICP={row['PICP95_Pct']:.1f}%", flush=True)

    df_sota = pd.DataFrame(rows)
    sota_csv = os.path.join(TABLES_DIR, "Table_SOTA_Modern_Baselines.csv")
    df_sota.to_csv(sota_csv, index=False)
    print(f"[SAVED] {sota_csv}", flush=True)

    prop_vals = np.array(per_seed_rmse["Proposed LR-PI-FNO"])
    for base_name in ["Factorized-FNO", "PatchTST", "TimesNet", "GNN-RUL"]:
        b_vals = np.array(per_seed_rmse[base_name])
        _, p_t = ttest_rel(prop_vals, b_vals)
        _, p_w = wilcoxon(prop_vals, b_vals)
        print(f"  [SigTest] Proposed vs {base_name}: paired t p={p_t:.2e}, wilcoxon p={p_w:.2e}", flush=True)

    # Individual Ablation on FD004
    X_tr4, Y_tr4, X_te4, Y_te4 = load_cmapss_subset("FD004")
    if len(X_tr4) > 4000:
        idx4 = np.linspace(0, len(X_tr4) - 1, 4000, dtype=int)
        X_tr4, Y_tr4 = X_tr4[idx4], Y_tr4[idx4]

    ablation_configs = [
        ("Proposed Rank-(8,8,8) + AA-CQR (w_low=2.5)", (8, 8, 8), 2.5),
        ("Symmetric CQR Ablation (w_low=1.0)", (8, 8, 8), 1.0),
        ("Tucker Rank-4 Ablation", (4, 4, 4), 2.5),
        ("Tucker Rank-16 Ablation", (16, 16, 16), 2.5),
    ]
    ab_rows = []
    for label, rk, wl in ablation_configs:
        res_ab = [
            train_and_eval_model(
                lambda rk=rk: LR_PI_FNO(in_channels=n_feat, hidden_dim=64, modes=16, tucker_rank=rk),
                X_tr4, Y_tr4, X_te4, Y_te4, seed=sd, epochs=15,
                is_lr_pi_fno=True, domain_mode="turbofan", w_lower=wl
            )
            for sd in seeds
        ]
        ab_rows.append({
            "Ablation_Variant": label,
            "FD004_RMSE_Mean": round(float(np.mean([x["rmse"] for x in res_ab])), 2),
            "FD004_RMSE_SD": round(float(np.std([x["rmse"] for x in res_ab])), 2),
            "PH90_Pct": round(float(np.mean([x["ph90"] for x in res_ab])), 1),
            "PICP95_Pct": round(float(np.mean([x["picp"] for x in res_ab])), 1),
            "PINAW": round(float(np.mean([x["pinaw"] for x in res_ab])), 3),
            "LateAlarm_95CI_Upper_Pct": round(float(np.mean([x["late_ci95_hi_pct"] for x in res_ab])), 2),
        })
    df_ab = pd.DataFrame(ab_rows)
    ab_csv = os.path.join(TABLES_DIR, "Table_Individual_Ablations.csv")
    df_ab.to_csv(ab_csv, index=False)
    print(f"[SAVED] {ab_csv}", flush=True)


if __name__ == "__main__":
    main()
