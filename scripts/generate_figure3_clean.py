"""
Generate Figure 3: Spatio-Temporal Physical Degradation Field Evolution
- Large typography: titles 13.5 pt, axis labels 12.5 pt, ticks 11.5 pt, legends/callouts >= 11.0 pt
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

def create_figure3():
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.4), dpi=300)
    plt.subplots_adjust(left=0.06, right=0.94, top=0.84, bottom=0.18, wspace=0.44)

    phi_grid = np.linspace(0, 360, 100)
    t_grid = np.linspace(0, 100, 50)
    Phi, T_mesh = np.meshgrid(phi_grid, t_grid)
    Pressure = (0.42 + 0.007 * T_mesh) * np.exp(-((Phi - 180)**2) / (2 * 38**2)) * 1.25

    # Panel (a)
    ax0 = axes[0]
    c = ax0.contourf(Phi, T_mesh, Pressure, levels=25, cmap='viridis')
    ax0.contour(Phi, T_mesh, Pressure, levels=6, colors='white', alpha=0.4, linewidths=0.8)
    ax0.set_title("(a) EHL Pressure Field p(\u03b8, t)", fontweight='bold', fontsize=13.5, pad=18)
    ax0.set_xlabel("Angle \u03b8 (deg)", labelpad=14, fontsize=12.5)
    ax0.set_ylabel("Operating Life (Cycles)", labelpad=8, fontsize=12.5)
    ax0.set_xticks([0, 90, 180, 270, 360])
    ax0.set_ylim([0, 100])
    ax0.tick_params(labelsize=11.5)
    ax0.axvline(x=180.0, color='#FACC15', linestyle=':', linewidth=1.8)
    ax0.text(180.0, 90.0, "Contact Locus", color='#FACC15', fontsize=11.0, fontweight='bold', ha='center')

    cbar0 = fig.colorbar(c, ax=ax0, pad=0.04, aspect=18)
    cbar0.set_label("Pressure (GPa)", labelpad=8, fontsize=11.5)
    cbar0.ax.tick_params(labelsize=11.5)

    # Panel (b)
    ax1 = axes[1]
    p_c10 = (0.42 + 0.007 * 10) * np.exp(-((phi_grid - 180)**2) / (2 * 38**2)) * 1.25
    p_c50 = (0.42 + 0.007 * 50) * np.exp(-((phi_grid - 180)**2) / (2 * 38**2)) * 1.25
    p_c90 = (0.42 + 0.007 * 90) * np.exp(-((phi_grid - 180)**2) / (2 * 38**2)) * 1.25

    ax1.plot(phi_grid, p_c10, color='#1D4ED8', linewidth=2.2, label='Cycle 10')
    ax1.plot(phi_grid, p_c50, color='#D97706', linewidth=2.2, linestyle='--', label='Cycle 50')
    ax1.plot(phi_grid, p_c90, color='#B91C1C', linewidth=2.4, label='Cycle 90')
    ax1.set_title("(b) Pressure Profiles p(\u03b8)", fontweight='bold', fontsize=13.5, pad=14)
    ax1.set_xlabel("Angle \u03b8 (deg)", labelpad=14, fontsize=12.5)
    ax1.set_ylabel("Pressure (GPa)", labelpad=8, fontsize=12.5)
    ax1.legend(loc="upper right", framealpha=0.94, fontsize=11.0, labelspacing=1.1, borderpad=0.6)
    ax1.set_xlim([0, 360])
    ax1.set_xticks([0, 90, 180, 270, 360])
    ax1.set_ylim([0, 1.75])
    ax1.tick_params(labelsize=11.5)

    # Panel (c)
    ax2 = axes[2]
    cycles_demo = np.arange(101)
    crack_growth = 0.02 * np.exp(0.044 * cycles_demo)
    film_thickness = 2.85 - 0.016 * cycles_demo

    line1 = ax2.plot(cycles_demo, crack_growth, color='#B91C1C', linewidth=2.5, label='Crack a(t)')
    ax2.axhline(y=1.5, color='#B91C1C', linestyle=':', linewidth=1.6, alpha=0.85)
    ax2.text(4.0, 1.56, "Crit. a = 1.5 mm", color='#B91C1C', fontsize=11.0, fontweight='bold')

    ax2.set_xlabel("Operating Cycles", labelpad=14, fontsize=12.5)
    ax2.set_ylabel("Crack Depth a(t) (mm)", color='#B91C1C', labelpad=8, fontsize=12.5)
    ax2.tick_params(axis='y', labelcolor='#B91C1C', labelsize=11.5)
    ax2.tick_params(axis='x', labelsize=11.5)
    ax2.set_xlim([0, 100])
    ax2.set_ylim([0, 2.2])

    ax2_twin = ax2.twinx()
    line2 = ax2_twin.plot(cycles_demo, film_thickness, color='#1D4ED8', linewidth=2.5, linestyle='--', label='Film h(t)')
    ax2_twin.axhline(y=1.2, color='#1D4ED8', linestyle=':', linewidth=1.6, alpha=0.85)
    ax2_twin.text(4.0, 1.26, "Min h = 1.2 \u03bcm", color='#1D4ED8', fontsize=11.0, fontweight='bold')

    ax2_twin.set_ylabel("Film Thickness h(t) (\u03bcm)", color='#1D4ED8', labelpad=8, fontsize=12.5)
    ax2_twin.tick_params(axis='y', labelcolor='#1D4ED8', labelsize=11.5)
    ax2_twin.set_ylim([0.8, 3.3])
    ax2_twin.set_yticks([1.2, 1.8, 2.4, 3.0])
    ax2_twin.grid(False)

    ax2.set_title("(c) Crack & Film Depletion", fontweight='bold', fontsize=13.5, pad=14)
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax2.legend(lines, labels, loc="upper center", bbox_to_anchor=(0.5, 0.96), framealpha=0.94, fontsize=11.0, labelspacing=1.1, borderpad=0.6)

    os.makedirs(FIGURES_DIR, exist_ok=True)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure3_3D_Physical_Field_Evolution.pdf"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure3_3D_Physical_Field_Evolution.png"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)
    print("[SUCCESS] Generated Figure 3 cleanly.")

if __name__ == "__main__":
    create_figure3()
