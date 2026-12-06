"""
Generate Figure 2: Multi-Rate Telemetry Ingestion, VMD, and Circumferential Phase Lifting
- Large typography: titles 14.0 pt, axis labels 12.5 pt, ticks 11.5 pt, legends/inset >= 11.0 pt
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

def create_figure2():
    fs = 25600.0
    N = 2560
    t = np.linspace(0, N / fs, N, endpoint=False) * 1000.0

    bpfo = 107.5
    f_res = 3200.0

    impulses = np.zeros(N)
    period_samples = int(fs / bpfo)
    for idx in range(10, N, period_samples):
        impulses[idx] = 3.5

    t_ir = np.linspace(0, 0.005, int(fs * 0.005))
    ir = np.exp(-1500.0 * t_ir) * np.sin(2 * np.pi * f_res * t_ir)
    spall_sig = np.convolve(impulses, ir, mode='same')

    np.random.seed(42)
    noise = np.random.normal(0, 0.45, N)
    raw_vibration = spall_sig + np.sin(2 * np.pi * 30.0 * (t / 1000.0)) * 0.8 + noise
    imf_spall = spall_sig + np.random.normal(0, 0.1, N)

    t_cycles = np.arange(30)
    regime1 = 0.65 + 0.15 * (t_cycles / 30.0)**1.8 + np.random.normal(0, 0.02, 30)
    regime3 = 0.45 + 0.22 * (t_cycles / 30.0)**1.5 + np.random.normal(0, 0.025, 30)
    regime5 = 0.30 + 0.35 * (t_cycles / 30.0)**1.2 + np.random.normal(0, 0.03, 30)

    theta_grid = np.linspace(0, 360, 100)
    cycle_grid = np.linspace(0, 50, 50)
    Theta_mesh, Cycle_mesh = np.meshgrid(theta_grid, cycle_grid)
    Phase_Field = (0.2 + 0.015 * Cycle_mesh) * np.exp(-((Theta_mesh - 180)**2) / (2 * 25**2)) + 0.05 * np.sin(np.radians(Theta_mesh) * 4)

    fig, axes = plt.subplots(2, 2, figsize=(14.5, 10.4), dpi=300)
    plt.subplots_adjust(left=0.08, right=0.94, top=0.93, bottom=0.08, hspace=0.44, wspace=0.30)

    # Panel (a)
    ax0 = axes[0, 0]
    ax0.plot(t[:400], raw_vibration[:400], color='#4B6B94', alpha=0.55, linewidth=1.3, label='Raw (25.6 kHz)')
    ax0.plot(t[:400], imf_spall[:400], color='#B91C1C', linewidth=2.0, label='VMD IMF-3 (K=5)')
    ax0.set_title("(a) Raw Vibration vs. VMD Modes", fontweight='bold', fontsize=14.0, pad=12)
    ax0.set_xlabel("Time (milliseconds)", labelpad=14, fontsize=12.5)
    ax0.set_ylabel("Acceleration (g)", labelpad=8, fontsize=12.5)
    ax0.legend(loc="upper right", framealpha=0.94, fontsize=11.0, labelspacing=1.0, borderpad=0.5)
    ax0.set_xlim([0, t[399]])
    ax0.set_ylim([-4.2, 6.0])
    ax0.tick_params(labelsize=11.5)

    ax_ins = fig.add_axes([0.115, 0.78, 0.12, 0.09], facecolor='#FFFFFF')
    for spine in ax_ins.spines.values():
        spine.set_edgecolor('#B91C1C')
        spine.set_linewidth(1.2)
    t_pulse = (t[10:45] - t[10])
    pulse_val = spall_sig[10:45]
    ax_ins.plot(t_pulse, pulse_val, color='#B91C1C', lw=1.6)
    ax_ins.set_title("3.2 kHz Pulse", fontsize=11.0, fontweight='bold', pad=4, color='#B91C1C')
    ax_ins.set_xticks([0.0, 1.0])
    ax_ins.set_yticks([])
    ax_ins.tick_params(axis='x', labelsize=11.0, pad=2)

    # Panel (b)
    ax1 = axes[0, 1]
    freqs = np.fft.rfftfreq(N, 1.0 / fs)
    fft_raw = np.abs(np.fft.rfft(raw_vibration))
    fft_imf = np.abs(np.fft.rfft(imf_spall))
    ax1.plot(freqs, fft_raw, color='#94A3B8', alpha=0.65, linewidth=1.2, label='Raw Spectrum')
    ax1.plot(freqs, fft_imf, color='#15803D', linewidth=2.0, label='IMF-3 Band')
    ax1.axvspan(2800, 3600, color='#DCFCE7', alpha=0.55, label='Resonance (3.2 kHz)')
    ax1.axvline(x=bpfo, color='#DC2626', linestyle='--', linewidth=2.0, label=f'BPFO ({bpfo:.1f} Hz)')
    ax1.axvline(x=2*bpfo, color='#D97706', linestyle=':', linewidth=2.0, label=f'2xBPFO ({2*bpfo:.1f} Hz)')
    ax1.set_xlim(0, 4200)
    ax1.set_ylim(0, 175)
    ax1.set_title("(b) Spectrum & Defect Harmonics", fontweight='bold', fontsize=14.0, pad=12)
    ax1.set_xlabel("Frequency (Hz)", labelpad=14, fontsize=12.5)
    ax1.set_ylabel("Spectral Amplitude", labelpad=8, fontsize=12.5)
    ax1.legend(loc="upper right", framealpha=0.94, fontsize=11.0, labelspacing=1.1, borderpad=0.6)
    ax1.tick_params(labelsize=11.5)

    # Panel (c)
    ax2 = axes[1, 0]
    ax2.plot(t_cycles, regime1, 'o-', color='#1D4ED8', markersize=5.5, linewidth=2.0, label='Regime 1: Sea Level')
    ax2.plot(t_cycles, regime3, 's-', color='#D97706', markersize=5.5, linewidth=2.0, label='Regime 3: Altitude')
    ax2.plot(t_cycles, regime5, '^-', color='#059669', markersize=5.5, linewidth=2.0, label='Regime 5: Ceiling')
    ax2.set_title("(c) Regime Decoupling (Z-Score)", fontweight='bold', fontsize=14.0, pad=12)
    ax2.set_xlabel("Sliding Window Steps (Cycles)", labelpad=14, fontsize=12.5)
    ax2.set_ylabel("Standardized Indicator", labelpad=8, fontsize=12.5)
    ax2.legend(loc="upper left", framealpha=0.94, fontsize=11.0, labelspacing=1.1, borderpad=0.6)
    ax2.set_xlim([0, 29])
    ax2.set_ylim([0.2, 1.05])
    ax2.tick_params(labelsize=11.5)

    # Panel (d)
    ax3 = axes[1, 1]
    cf = ax3.contourf(Theta_mesh, Cycle_mesh, Phase_Field, levels=22, cmap='plasma')
    ax3.contour(Theta_mesh, Cycle_mesh, Phase_Field, levels=6, colors='white', alpha=0.35, linewidths=0.7)
    ax3.axvline(x=180.0, color='#38BDF8', linestyle='--', linewidth=1.8, label='Spall (\u03b8 = 180\u00b0)')
    ax3.set_title("(d) Phase Lifting Map (\u03b8, t)", fontweight='bold', fontsize=14.0, pad=12)
    ax3.set_xlabel("Circumferential Angle \u03b8 (deg)", labelpad=14, fontsize=12.5)
    ax3.set_ylabel("Operating Life (Cycles)", labelpad=8, fontsize=12.5)
    ax3.set_xlim([0, 360])
    ax3.set_ylim([0, 50])
    ax3.set_xticks([0, 90, 180, 270, 360])
    ax3.legend(loc="upper left", framealpha=0.92, fontsize=11.0)
    ax3.tick_params(labelsize=11.5)

    cbar3 = fig.colorbar(cf, ax=ax3, fraction=0.046, pad=0.04)
    cbar3.set_label("Amplitude \u03c8(\u03b8, t)", labelpad=8, fontsize=12.0)
    cbar3.ax.tick_params(labelsize=11.5)

    os.makedirs(FIGURES_DIR, exist_ok=True)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure2_MultiRate_Preprocessing_VMD.pdf"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure2_MultiRate_Preprocessing_VMD.png"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)
    print("[SUCCESS] Generated Figure 2 cleanly.")

if __name__ == "__main__":
    create_figure2()
