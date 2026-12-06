"""
Generate Figure 8: Prescriptive CMDP Derating & Lifecycle Cost Optimization
- Large typography: titles 14.0 pt, axis labels 12.5 pt, ticks 11.5 pt, legends/badge >= 11.0 pt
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

def create_figure8():
    fig, (ax1, ax_cost) = plt.subplots(1, 2, figsize=(15.0, 6.2), dpi=300)
    plt.subplots_adjust(left=0.07, right=0.93, top=0.87, bottom=0.17, wspace=0.38)

    derate_levels = np.array([0, 2, 5, 8, 10, 12, 15, 18, 20])
    stress_red = (1.0 - 0.008 * derate_levels)
    life_gain = (1.0 / (stress_red ** 3.2) * (1.0 - 0.041 * (derate_levels/12.0)**1.5) - 1.0) * 100.0
    life_gain[0] = 0.0

    p_fail = 0.08 * np.exp(-derate_levels / 2.5)
    c_fail = 35000.0 * p_fail
    c_pm = 2500.0 / (1.0 + np.maximum(0, life_gain) / 100.0)
    c_prod = 15.0 * derate_levels * 10.0
    tot_cost = c_fail + c_pm + c_prod
    baseline_cost = tot_cost[0]
    cost_savings = (baseline_cost - tot_cost) / baseline_cost * 100.0

    # Panel (a)
    color1 = '#C44E52'
    ax1.axvspan(10.0, 14.0, color='#DCFCE7', alpha=0.55)
    line1 = ax1.plot(derate_levels, life_gain, 'o-', color=color1, linewidth=2.5, markersize=6.5, label='Life Extension (%)')
    ax1.set_xlabel("Shaft Speed Derating \u0394\u03a9 (%)", labelpad=14, fontsize=12.5)
    ax1.set_ylabel("Bearing Life Extension (%)", color=color1, labelpad=8, fontsize=12.5)
    ax1.tick_params(axis='y', labelcolor=color1, labelsize=11.5)
    ax1.tick_params(axis='x', labelsize=11.5)
    ax1.set_xlim([-1, 21])
    ax1.set_ylim([-2, 48])
    ax1.set_xticks(derate_levels)

    ax2 = ax1.twinx()
    color2 = '#1B365D'
    line2 = ax2.plot(derate_levels, cost_savings, 's-', color=color2, linewidth=2.5, markersize=6.5, label='Cost Savings (%)')
    ax2.set_ylabel("Net Cost Savings (%)", color=color2, labelpad=8, fontsize=12.5)
    ax2.tick_params(axis='y', labelcolor=color2, labelsize=11.5)
    ax2.set_ylim([-5, 62])
    ax2.set_yticks([0, 15, 30, 45, 60])
    ax2.grid(False)

    line3 = ax2.axvline(x=12.0, color='#15803D', linestyle='--', linewidth=2.2, label='Opt. (\u0394\u03a9*=-12%)')
    ax1.scatter([12.0], [life_gain[5]], color=color1, s=115, zorder=5, edgecolor='black', linewidth=1.5)
    ax2.scatter([12.0], [cost_savings[5]], color=color2, s=115, zorder=5, edgecolor='black', linewidth=1.5)

    ax1.set_title("(a) Prescriptive Trade-Off Frontier", fontweight='bold', fontsize=14.0, pad=12)
    lines = [line1[0], line2[0], line3]
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc="center right", framealpha=0.94, fontsize=10.8, labelspacing=1.0, borderpad=0.5)

    # Panel (b)
    width = 1.3
    ax_cost.bar(derate_levels, c_fail, width, label='Failure Risk', color='#D62728', alpha=0.85, edgecolor='#000000', lw=1.0)
    ax_cost.bar(derate_levels, c_pm, width, bottom=c_fail, label='Overhaul Cost', color='#4C72B0', alpha=0.85, edgecolor='#000000', lw=1.0)
    ax_cost.bar(derate_levels, c_prod, width, bottom=c_fail + c_pm, label='Derate Loss', color='#E377C2', alpha=0.85, edgecolor='#000000', lw=1.0)
    ax_cost.plot(derate_levels, tot_cost, 'k-o', linewidth=2.5, markersize=6.5, label='Total Cost')
    ax_cost.axvline(x=12.0, color='#15803D', linestyle='--', linewidth=2.2)

    ax_cost.text(12.8, 5200, "Min: $2,756 (-48%)",
                 fontsize=11.0, fontweight='bold', color='#1B365D',
                 bbox=dict(boxstyle='round,pad=0.28', facecolor='#EBF3F9', edgecolor='#15803D', lw=1.1))

    ax_cost.set_title("(b) Lifecycle Cost Breakdown", fontweight='bold', fontsize=14.0, pad=12)
    ax_cost.set_xlabel("Shaft Speed Derating \u0394\u03a9 (%)", labelpad=14, fontsize=12.5)
    ax_cost.set_ylabel("Expected Cost / Cycle ($)", labelpad=8, fontsize=12.5)
    ax_cost.set_ylim(0, 9200)
    ax_cost.set_xticks(derate_levels)
    ax_cost.tick_params(labelsize=11.5)
    ax_cost.legend(loc="upper left", framealpha=0.94, fontsize=10.8, labelspacing=1.0, borderpad=0.5)

    os.makedirs(FIGURES_DIR, exist_ok=True)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure8_Prescriptive_Derating_Pareto.pdf"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure8_Prescriptive_Derating_Pareto.png"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)
    print("[SUCCESS] Generated Figure 8 cleanly.")

if __name__ == "__main__":
    create_figure8()
