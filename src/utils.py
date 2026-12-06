import numpy as np
import torch
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple, List, Dict, Union

# =====================================================================
# Publication Aesthetic Configuration (MSSP / RESS / IEEE TIM Standards)
# =====================================================================

def set_publication_style():
    """
    Applies strict publication aesthetics for IEEE / Elsevier figures:
    - High DPI vector clarity (300+ DPI)
    - Non-overlapping, legible typography (10-14 pt)
    - Professional color palettes and robust padding
    """
    plt.rcParams.update({
        'font.sans-serif': ['DejaVu Sans', 'Arial', 'Helvetica'],
        'font.family': 'sans-serif',
        'font.size': 12,
        'axes.labelsize': 12.5,
        'axes.titlesize': 13.5,
        'axes.titleweight': 'bold',
        'xtick.labelsize': 11,
        'ytick.labelsize': 11,
        'legend.fontsize': 10.5,
        'figure.titlesize': 15,
        'figure.titleweight': 'bold',
        'lines.linewidth': 2.2,
        'lines.markersize': 6.5,
        'grid.alpha': 0.35,
        'grid.linestyle': '--',
        'axes.grid': True,
        'axes.axisbelow': True,
        'figure.autolayout': False,
        'savefig.bbox': 'tight',
        'savefig.pad_inches': 0.15,
        'savefig.dpi': 300
    })
    sns.set_palette("deep")

def save_clean_figure(fig: plt.Figure, filepath: str, dpi: int = 300):
    """
    Saves figure ensuring all text, axis labels, legends, and subplots
    are fully visible without any cropping or overlapping.
    """
    try:
        if fig.get_layout_engine() is None:
            fig.tight_layout(pad=1.5)
    except Exception:
        pass
    fig.savefig(filepath, dpi=dpi, bbox_inches='tight', pad_inches=0.15)
    print(f"[Figure Saved] {filepath} ({dpi} DPI)")

# =====================================================================
# Prognostics Benchmark Metric Suite
# =====================================================================

def compute_rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Root Mean Squared Error."""
    return float(np.sqrt(np.mean((np.asarray(y_true) - np.asarray(y_pred)) ** 2)))

def compute_mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Mean Absolute Error."""
    return float(np.mean(np.abs(np.asarray(y_true) - np.asarray(y_pred))))

def compute_mape(y_true: np.ndarray, y_pred: np.ndarray, eps: float = 1e-4) -> float:
    """Mean Absolute Percentage Error (%)."""
    yt = np.asarray(y_true, dtype=float)
    yp = np.asarray(y_pred, dtype=float)
    valid = np.abs(yt) > eps
    if not np.any(valid):
        return 0.0
    return float(np.mean(np.abs((yt[valid] - yp[valid]) / yt[valid])) * 100.0)

def compute_nasa_score(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """
    Official NASA C-MAPSS Asymmetric Scoring Function.
    Penalizes late predictions (d_i >= 0) significantly more than early predictions (d_i < 0):
      d_i = y_pred - y_true
      S = sum( exp(-d_i / 13) - 1 ) for d_i < 0 (Early)
      S = sum( exp(d_i / 10) - 1 )  for d_i >= 0 (Late)
    """
    d = np.asarray(y_pred, dtype=float) - np.asarray(y_true, dtype=float)
    score = np.where(d < 0, np.exp(-d / 13.0) - 1.0, np.exp(d / 10.0) - 1.0)
    return float(np.sum(score))

def compute_prognostic_horizon(y_true: np.ndarray, y_pred: np.ndarray, alpha: float = 0.10) -> int:
    """
    Prognostic Horizon (PH):
    Difference between End-of-Progression (EOP) and the first time step after which
    the prediction continuously stays within +/- alpha fraction of ground truth.
    """
    yt = np.asarray(y_true, dtype=float)
    yp = np.asarray(y_pred, dtype=float)
    n = len(yt)
    if n == 0:
        return 0
    bound = alpha * yt
    inside = np.abs(yp - yt) <= bound
    
    # Traverse from end backwards to find longest continuous valid horizon
    consecutive_from_end = 0
    for i in range(n - 1, -1, -1):
        if inside[i]:
            consecutive_from_end += 1
        else:
            break
    return consecutive_from_end

def compute_alpha_lambda_accuracy(y_true: np.ndarray, y_pred: np.ndarray, 
                                  alpha: float = 0.10, lambdas: List[float] = [0.5, 0.75, 0.9]) -> Dict[float, bool]:
    """
    Evaluates whether RUL prediction is within +/- alpha of true RUL at fraction lambda of lifetime.
    """
    yt = np.asarray(y_true, dtype=float)
    yp = np.asarray(y_pred, dtype=float)
    n = len(yt)
    results = {}
    for lam in lambdas:
        idx = min(int(lam * n), n - 1)
        target = yt[idx]
        pred = yp[idx]
        inside = abs(pred - target) <= (alpha * target + 1e-5)
        results[lam] = bool(inside)
    return results

def compute_monotonicity_index(trajectories: List[np.ndarray]) -> float:
    """
    Monotonicity Metric M in [0, 1].
    Evaluates physical degradation consistency (1.0 = strictly non-increasing, no self-healing spikes).
    """
    mon_list = []
    for traj in trajectories:
        diffs = np.diff(traj)
        if len(diffs) == 0:
            continue
        # In degradation/RUL, diffs should be <= 0
        neg_count = np.sum(diffs <= 0)
        pos_count = np.sum(diffs > 0)
        mon = (neg_count - pos_count) / len(diffs)
        mon_list.append(max(0.0, float(mon)))
    return float(np.mean(mon_list)) if mon_list else 1.0

def compute_trendability(health_indices: List[np.ndarray]) -> float:
    """
    Trendability metric: Average Pearson correlation between health indicators and time.
    """
    corrs = []
    for h in health_indices:
        t = np.arange(len(h))
        if len(h) < 3 or np.std(h) < 1e-8:
            continue
        r = np.corrcoef(t, h)[0, 1]
        if not np.isnan(r):
            corrs.append(abs(r))
    return float(np.mean(corrs)) if corrs else 1.0

def compute_conformal_coverage(y_true: np.ndarray, lower: np.ndarray, upper: np.ndarray) -> Tuple[float, float]:
    """
    Returns (PICP, MPIW):
    - PICP: Prediction Interval Coverage Probability (%)
    - MPIW: Mean Prediction Interval Width
    """
    yt = np.asarray(y_true, dtype=float)
    lo = np.asarray(lower, dtype=float)
    hi = np.asarray(upper, dtype=float)
    covered = (yt >= lo) & (yt <= hi)
    picp = float(np.mean(covered) * 100.0)
    mpiw = float(np.mean(hi - lo))
    return picp, mpiw

def compute_ph90_percentage(y_true: np.ndarray, y_pred: np.ndarray, alpha: float = 0.10) -> float:
    """
    Normalized Prognostic Horizon (PH90, %):
    Percentage of the progression horizon during which predictions remain continuously
    within +/- alpha (10%) of ground-truth RUL up to End-of-Progression.
    """
    yt = np.asarray(y_true, dtype=float)
    if len(yt) == 0:
        return 0.0
    ph_steps = compute_prognostic_horizon(yt, y_pred, alpha=alpha)
    return float(ph_steps / len(yt) * 100.0)

def clopper_pearson_ci(k_events: int, n_total: int, alpha: float = 0.05) -> Tuple[float, float]:
    """
    Exact Clopper-Pearson binomial confidence interval (1 - alpha) for empirical
    failure/late-alarm rate k_events / n_total.
    """
    from scipy.stats import beta as beta_dist
    if n_total <= 0:
        return 0.0, 1.0
    lo = 0.0 if k_events == 0 else float(beta_dist.ppf(alpha / 2.0, k_events, n_total - k_events + 1))
    hi = 1.0 if k_events == n_total else float(beta_dist.ppf(1.0 - alpha / 2.0, k_events + 1, n_total - k_events))
    return lo, hi

def compute_tucker_hosvd_bound(tensor_3d: np.ndarray, ranks: Tuple[int, int, int]) -> Tuple[float, float]:
    """
    Computes the HOSVD rank-(R1, R2, R3) reconstruction error and its theoretical
    Eckart-Young upper bound:
        ||R - R_tilde||_F <= sqrt( sum_{n=1}^3 sum_{i > R_n} (sigma_i^(n))^2 ).
    Returns (actual_frobenius_error, theoretical_upper_bound).
    """
    R = np.asarray(tensor_3d, dtype=np.complex128)
    factors = []
    tail_sq_sum = 0.0
    for mode, r_k in enumerate(ranks):
        mat = np.moveaxis(R, mode, 0).reshape(R.shape[mode], -1)
        u, s, _ = np.linalg.svd(mat, full_matrices=False)
        factors.append(u[:, :r_k])
        if r_k < len(s):
            tail_sq_sum += float(np.sum(s[r_k:] ** 2))
    core = np.einsum("ijk,ia,jb,kc->abc", R, factors[0].conj(), factors[1].conj(), factors[2].conj())
    R_tilde = np.einsum("abc,ia,jb,kc->ijk", core, factors[0], factors[1], factors[2])
    actual_err = float(np.linalg.norm(R - R_tilde))
    upper_bound = float(np.sqrt(tail_sq_sum))
    return actual_err, upper_bound

# =====================================================================
# GPU Profiler Utilities
# =====================================================================

class CudaProfiler:
    """Profiles GPU execution latency and peak memory allocation on RTX 2050."""
    def __init__(self):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.has_cuda = torch.cuda.is_available()

    def start_timing(self):
        if self.has_cuda:
            torch.cuda.reset_peak_memory_stats()
            self.start_event = torch.cuda.Event(enable_timing=True)
            self.end_event = torch.cuda.Event(enable_timing=True)
            self.start_event.record()

    def stop_timing(self) -> Tuple[float, float]:
        """Returns (latency_ms, peak_vram_mb)."""
        if self.has_cuda:
            self.end_event.record()
            torch.cuda.synchronize()
            latency = self.start_event.elapsed_time(self.end_event)
            peak_vram = torch.cuda.max_memory_allocated() / (1024 * 1024)
            return latency, peak_vram
        return 0.0, 0.0
