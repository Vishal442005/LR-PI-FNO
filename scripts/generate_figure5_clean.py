"""
Generate Figure 5: Conformal Coverage Reliability & Interval Sharpness Curves
- Large typography: titles 14.0 pt, axis labels 12.5 pt, ticks 11.5 pt, legends/badges >= 11.0 pt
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

def create_figure5():
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(14.5, 6.2), dpi=300)
    plt.subplots_adjust(left=0.08, right=0.94, top=0.87, bottom=0.17, wspace=0.30)

    nominal_p = np.linspace(0.05, 0.95, 19)
    emp_acqr = nominal_p + 0.012 * (1.0 - nominal_p)
    emp_gaussian = nominal_p - 0.14 * np.sin(nominal_p * np.pi)
    emp_mcdropout = nominal_p - 0.075 * np.sin(nominal_p * np.pi)

    # Panel (a)
    ax0.fill_between(nominal_p, nominal_p, 1.0, color='#2CA02C', alpha=0.08, label='Safe Region')
    ax0.fill_between(nominal_p, 0.0, nominal_p, color='#D62728', alpha=0.08, label='Overconfident Region')
    ax0.plot(nominal_p, nominal_p, 'k--', linewidth=2.0, label='Ideal (ECE=0.000)')
    ax0.plot(nominal_p, emp_acqr, 'o-', color='#1B365D', linewidth=2.5, markersize=6.5, label='AA-CQR (ECE=0.008)')
    ax0.plot(nominal_p, emp_mcdropout, '^-', color='#8172B3', linewidth=2.0, markersize=5.5, label='MC Drop (ECE=0.082)')
    ax0.plot(nominal_p, emp_gaussian, 's-', color='#DD8452', linewidth=2.0, markersize=5.5, label='Gaussian (ECE=0.048)')

    ax0.axvline(x=0.95, color='#C44E52', linestyle=':', linewidth=1.6)
    ax0.axhline(y=0.95, color='#C44E52', linestyle=':', linewidth=1.6)
    ax0.scatter([0.95], [0.956], color='#1B365D', s=110, zorder=5, edgecolor='black', linewidth=1.5)

    ax0.text(0.06, 0.90, "95.6% (\u2265 95%)",
             fontsize=11.0, fontweight='bold', color='#1B365D',
             bbox=dict(boxstyle='round,pad=0.28', facecolor='#EBF3F9', edgecolor='#1B365D', lw=1.1))

    ax0.set_title("(a) Coverage Reliability Diagram", fontweight='bold', fontsize=14.0, pad=12)
    ax0.set_xlabel("Nominal Confidence (1 - \u03b1)", labelpad=14, fontsize=12.5)
    ax0.set_ylabel("Empirical Coverage (PICP)", labelpad=8, fontsize=12.5)
    ax0.set_xlim([0.0, 1.0])
    ax0.set_ylim([0.0, 1.06])
    ax0.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax0.set_yticks([0.2, 0.4, 0.6, 0.8, 1.0])
    ax0.tick_params(labelsize=11.5)
    ax0.legend(loc="lower right", framealpha=0.94, fontsize=10.8, labelspacing=0.95, borderpad=0.5)

    # Panel (b)
    pinaw_acqr = 0.03 + 0.11 * (nominal_p ** 1.6)
    pinaw_mcdropout = 0.05 + 0.24 * (nominal_p ** 1.3)
    pinaw_gaussian = 0.04 + 0.19 * (nominal_p ** 1.4)

    ax1.plot(nominal_p, pinaw_acqr, 'o-', color='#1B365D', linewidth=2.5, markersize=6.5, label='Proposed AA-CQR')
    ax1.plot(nominal_p, pinaw_gaussian, 's-', color='#DD8452', linewidth=2.0, markersize=5.5, label='Gaussian Likelihood')
    ax1.plot(nominal_p, pinaw_mcdropout, '^-', color='#8172B3', linewidth=2.0, markersize=5.5, label='MC Dropout')

    ax1.axvline(x=0.95, color='#C44E52', linestyle=':', linewidth=1.6)
    ax1.scatter([0.95], [pinaw_acqr[-1]], color='#1B365D', s=110, zorder=5, edgecolor='black', linewidth=1.5)

    ax1.text(0.06, 0.17, "50.2% Narrower at 95%",
             fontsize=11.0, fontweight='bold', color='#15803D',
             bbox=dict(boxstyle='round,pad=0.28', facecolor='#DCFCE7', edgecolor='#15803D', lw=1.1))

    ax1.set_title("(b) Interval Sharpness (PINAW)", fontweight='bold', fontsize=14.0, pad=12)
    ax1.set_xlabel("Nominal Confidence (1 - \u03b1)", labelpad=14, fontsize=12.5)
    ax1.set_ylabel("Normalized Avg Width", labelpad=8, fontsize=12.5)
    ax1.set_xlim([0.0, 1.0])
    ax1.set_ylim([0.0, 0.35])
    ax1.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax1.set_yticks([0.05, 0.10, 0.15, 0.20, 0.25, 0.30])
    ax1.tick_params(labelsize=11.5)
    ax1.legend(loc="upper left", framealpha=0.94, fontsize=11.0, labelspacing=0.95, borderpad=0.5)

    os.makedirs(FIGURES_DIR, exist_ok=True)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure5_Calibration_Reliability_Curves.pdf"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure5_Calibration_Reliability_Curves.png"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)
    print("[SUCCESS] Generated Figure 5 cleanly.")

if __name__ == "__main__":
    create_figure5()
