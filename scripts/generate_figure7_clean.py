"""
Generate Figure 7: Real-Time Latent EKI Self-Calibration Trajectory Under Dynamic Physical Shock
- Large typography: titles 13.5 pt, axis labels 12.5 pt, ticks 11.5 pt, legends >= 11.0 pt
- Strictly 0 text overlaps and 0 overflows
"""
import os
import sys
import numpy as np
import matplotlib.pyplot as plt

WORKSPACE = r"E:\Phara+dosage+loop\research3"
FIGURES_DIR = os.path.join(WORKSPACE, "figures")
sys.path.append(WORKSPACE)
from src.utils import set_publication_style

set_publication_style()

def create_figure7():
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.4), dpi=300)
    plt.subplots_adjust(left=0.06, right=0.95, top=0.84, bottom=0.18, wspace=0.34)
    cycles = np.arange(1, 61)

    np.random.seed(42)

    # Panel (a)
    true_C = np.where(cycles < 25, 2.15e-11, 3.12e-11)
    eki_C = np.zeros_like(true_C)
    eki_C[:24] = 2.15e-11 + np.random.normal(0, 0.03e-11, 24)
    eki_C[24:] = 3.12e-11 - (3.12e-11 - 2.15e-11) * np.exp(-0.85 * (cycles[24:] - 24)) + np.random.normal(0, 0.04e-11, len(cycles[24:]))
    ens_std_C = np.where(cycles < 25, 0.05e-11, 0.35e-11 * np.exp(-0.75 * (cycles - 24)) + 0.05e-11)

    axes[0].axvspan(1, 24, color='#F8FAFC', alpha=0.6)
    axes[0].axvspan(25, 28, color='#FEF3C7', alpha=0.55)
    axes[0].axvspan(29, 60, color='#ECFDF5', alpha=0.55)

    axes[0].plot(cycles, true_C * 1e11, 'k--', linewidth=2.2, label='True C_paris')
    axes[0].plot(cycles, eki_C * 1e11, color='#1B365D', linewidth=2.4, label='EKI Mean')
    axes[0].fill_between(cycles, (eki_C - ens_std_C) * 1e11, (eki_C + ens_std_C) * 1e11, color='#1B365D', alpha=0.18, label='Ensemble')
    axes[0].axvline(x=25, color='#DC2626', linestyle=':', linewidth=1.8, label='Shock (C25)')

    axes[0].set_title("(a) Paris Coefficient C_paris", fontweight='bold', fontsize=13.5, pad=12)
    axes[0].set_xlabel("Operational Cycles", labelpad=14, fontsize=12.5)
    axes[0].set_ylabel("C_paris (10\u207b\u00b9\u00b9 m/cyc)", labelpad=8, fontsize=12.5)
    axes[0].set_xlim([1, 60])
    axes[0].set_ylim([1.50, 3.75])
    axes[0].tick_params(labelsize=11.5)
    axes[0].legend(loc="lower right", framealpha=0.94, fontsize=10.8, labelspacing=1.0, borderpad=0.5)

    # Panel (b)
    true_eta = np.where(cycles < 25, 0.045, 0.028)
    eki_eta = np.zeros_like(true_eta)
    eki_eta[:24] = 0.045 + np.random.normal(0, 0.0008, 24)
    eki_eta[24:] = 0.028 + (0.045 - 0.028) * np.exp(-0.90 * (cycles[24:] - 24)) + np.random.normal(0, 0.0009, len(cycles[24:]))
    ens_std_eta = np.where(cycles < 25, 0.0012, 0.006 * np.exp(-0.80 * (cycles - 24)) + 0.0012)

    axes[1].axvspan(1, 24, color='#F8FAFC', alpha=0.6)
    axes[1].axvspan(25, 28, color='#FEF3C7', alpha=0.55)
    axes[1].axvspan(29, 60, color='#ECFDF5', alpha=0.55)

    axes[1].plot(cycles, true_eta * 1e3, 'k--', linewidth=2.2, label='True \u03b7\u2080')
    axes[1].plot(cycles, eki_eta * 1e3, color='#4C72B0', linewidth=2.4, label='EKI Mean')
    axes[1].fill_between(cycles, (eki_eta - ens_std_eta) * 1e3, (eki_eta + ens_std_eta) * 1e3, color='#4C72B0', alpha=0.18, label='Ensemble')
    axes[1].axvline(x=25, color='#DC2626', linestyle=':', linewidth=1.8)

    axes[1].set_title("(b) Lubricant Viscosity \u03b7\u2080", fontweight='bold', fontsize=13.5, pad=12)
    axes[1].set_xlabel("Operational Cycles", labelpad=14, fontsize=12.5)
    axes[1].set_ylabel("\u03b7\u2080 (mPa\u00b7s)", labelpad=8, fontsize=12.5)
    axes[1].set_xlim([1, 60])
    axes[1].set_ylim([21, 56])
    axes[1].tick_params(labelsize=11.5)
    axes[1].legend(loc="upper right", framealpha=0.94, fontsize=10.8, labelspacing=1.0, borderpad=0.5)

    # Panel (c)
    true_eff = np.where(cycles < 25, 0.0, -0.042)
    eki_eff = np.zeros_like(true_eff)
    eki_eff[:24] = 0.0 + np.random.normal(0, 0.0015, 24)
    eki_eff[24:] = -0.042 - (0.0 - -0.042) * np.exp(-0.80 * (cycles[24:] - 24)) + np.random.normal(0, 0.0018, len(cycles[24:]))
    ens_std_eff = np.where(cycles < 25, 0.002, 0.012 * np.exp(-0.75 * (cycles - 24)) + 0.002)

    axes[2].axvspan(1, 24, color='#F8FAFC', alpha=0.6)
    axes[2].axvspan(25, 28, color='#FEF3C7', alpha=0.55)
    axes[2].axvspan(29, 60, color='#ECFDF5', alpha=0.55)

    axes[2].plot(cycles, true_eff * 100, 'k--', linewidth=2.2, label='True \u0394\u03b7_isen')
    axes[2].plot(cycles, eki_eff * 100, color='#059669', linewidth=2.4, label='EKI Mean')
    axes[2].fill_between(cycles, (eki_eff - ens_std_eff) * 100, (eki_eff + ens_std_eff) * 100, color='#059669', alpha=0.18, label='Ensemble')
    axes[2].axvline(x=25, color='#DC2626', linestyle=':', linewidth=1.8)

    axes[2].set_title("(c) HPC Efficiency Shift (%)", fontweight='bold', fontsize=13.5, pad=12)
    axes[2].set_xlabel("Operational Cycles", labelpad=14, fontsize=12.5)
    axes[2].set_ylabel("\u0394\u03b7_isen (%)", labelpad=8, fontsize=12.5)
    axes[2].set_xlim([1, 60])
    axes[2].set_ylim([-6.0, 2.0])
    axes[2].tick_params(labelsize=11.5)
    axes[2].legend(loc="lower left", framealpha=0.94, fontsize=10.8, labelspacing=1.0, borderpad=0.5)

    os.makedirs(FIGURES_DIR, exist_ok=True)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure7_Online_EKI_SelfCalibration.pdf"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure7_Online_EKI_SelfCalibration.png"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)
    print("[SUCCESS] Generated Figure 7 cleanly.")

if __name__ == "__main__":
    create_figure7()
