import os
import sys
import numpy as np
import matplotlib.pyplot as plt

# Ensure src is importable
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.data_pipeline_vmd import (
    load_cmapss_subset,
    load_pronostia_benchmark,
    apply_adaptive_vmd,
    compute_kinematic_fcf,
    compute_spectral_kurtosis
)
from src.utils import set_publication_style, save_clean_figure

FIGURES_DIR = r"E:\Phara+dosage+loop\research3\figures"
os.makedirs(FIGURES_DIR, exist_ok=True)

def main():
    print("=" * 65)
    print("Executing Phase 1: Ingestion, VMD Processing & Figure 2 Generation")
    print("=" * 65)
    
    set_publication_style()

    # 1. Ingest C-MAPSS Subsets (FD001 - FD004)
    print("\n[Step 1/3] Loading & Caching NASA C-MAPSS Datasets...")
    subsets = ["FD001", "FD002", "FD003", "FD004"]
    cmapss_data = {}
    for sub in subsets:
        cmapss_data[sub] = load_cmapss_subset(sub, window_size=30)

    # 2. Ingest PRONOSTIA Bearing Datasets & Apply VMD
    print("\n[Step 2/3] Ingesting PRONOSTIA Bearings & Computing Adaptive VMD...")
    pronostia_data = load_pronostia_benchmark()
    cond1_vib = pronostia_data["Cond1"]  # (cycles, N_samples)
    
    # Pick a degraded snapshot towards end of test
    degraded_snapshot = cond1_vib[-10]  # near failure
    healthy_snapshot = cond1_vib[5]     # healthy baseline
    
    fs = 25600.0
    t = np.linspace(0, len(degraded_snapshot) / fs, len(degraded_snapshot), endpoint=False) * 1000.0 # ms
    
    print("[VMD] Decomposing degraded bearing vibration into 5 band-limited IMFs...")
    imfs = apply_adaptive_vmd(degraded_snapshot, alpha=2000, K=5)
    print(f"[VMD Complete] Decomposed shape: {imfs.shape}")

    # Compute FCF harmonics
    fcfs = compute_kinematic_fcf(f_r=1800.0 / 60.0, D=26.0, d=3.5, N_b=8)
    bpfo = fcfs["BPFO"]
    bpfi = fcfs["BPFI"]
    print(f"[FCF Kinematics] BPFO = {bpfo:.2f} Hz, BPFI = {bpfi:.2f} Hz")

    # 3. Generate Publication Figure 2 (Multi-Panel, Non-Overlapping)
    print("\n[Step 3/3] Generating Publication Figure 2 (300 DPI Vector PDF)...")
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 9), constrained_layout=True)
    
    # Panel A: Raw Noisy Acceleration vs. Filtered Signal
    axes[0, 0].plot(t[:500], degraded_snapshot[:500], color='#4C72B0', alpha=0.6, label='Raw Telemetry (25.6 kHz)')
    axes[0, 0].plot(t[:500], imfs[2, :500] + imfs[3, :500], color='#C44E52', linewidth=2.0, label='VMD Reconstructed Spall IMF')
    axes[0, 0].set_title("(a) Raw High-Frequency Vibration vs. VMD Filtered Modes", fontweight='bold', pad=10)
    axes[0, 0].set_xlabel("Time (milliseconds)", labelpad=6)
    axes[0, 0].set_ylabel("Acceleration (g)", labelpad=6)
    axes[0, 0].legend(loc="upper right", framealpha=0.9)

    # Panel B: VMD IMF Modal Frequency Spectra & Kinematic Harmonics
    n_pts = len(degraded_snapshot)
    freqs = np.fft.rfftfreq(n_pts, 1.0 / fs)
    fft_raw = np.abs(np.fft.rfft(degraded_snapshot))
    fft_imf2 = np.abs(np.fft.rfft(imfs[2]))
    
    axes[0, 1].plot(freqs, fft_raw, color='#8172B3', alpha=0.4, label='Raw Full Spectrum')
    axes[0, 1].plot(freqs, fft_imf2, color='#55A868', linewidth=2.0, label='IMF-3 (Resonance Band)')
    axes[0, 1].axvline(x=bpfo, color='#C44E52', linestyle='--', linewidth=2.0, label=f'BPFO Harmonic ({bpfo:.1f} Hz)')
    axes[0, 1].set_xlim(0, 4500)
    axes[0, 1].set_title("(b) Frequency Spectrum & Bearing Defect Kinematic Harmonics", fontweight='bold', pad=10)
    axes[0, 1].set_xlabel("Frequency (Hz)", labelpad=6)
    axes[0, 1].set_ylabel("Spectral Amplitude", labelpad=6)
    axes[0, 1].legend(loc="upper right", framealpha=0.9)

    # Panel C: C-MAPSS Operating Regime Decoupling (FD002/FD004)
    fd004_train = cmapss_data["FD004"]["X_train"]
    # Sample trajectories across regimes
    sensor_t = np.arange(30)
    axes[1, 0].plot(sensor_t, fd004_train[0, :, 1], color='#4C72B0', label='Regime 1 (Sea Level Climb)')
    axes[1, 0].plot(sensor_t, fd004_train[50, :, 1], color='#DD8452', label='Regime 3 (High-Altitude Cruise)')
    axes[1, 0].plot(sensor_t, fd004_train[120, :, 1], color='#55A868', label='Regime 5 (Ceiling Cruise)')
    axes[1, 0].set_title("(c) Operational Regime Decoupling & Z-Score Normalization", fontweight='bold', pad=10)
    axes[1, 0].set_xlabel("Sliding Window Time Steps (Cycles)", labelpad=6)
    axes[1, 0].set_ylabel("Standardized Degradation Indicator", labelpad=6)
    axes[1, 0].legend(loc="upper left", framealpha=0.9)

    # Panel D: Degradation Trajectory & Monotonicity Emergence
    fd001_y = cmapss_data["FD001"]["Y_train"]
    unit_samples = fd001_y[:150]
    axes[1, 1].plot(unit_samples, color='#C44E52', linewidth=2.2, label='Ground Truth RUL Target (Cycles)')
    axes[1, 1].axhline(y=125, color='#4C72B0', linestyle=':', label='Knee-Point Max RUL Threshold (125)')
    axes[1, 1].set_title("(d) Piecewise-Linear Degradation Ground Truth (FD001)", fontweight='bold', pad=10)
    axes[1, 1].set_xlabel("Engine Operating Cycle", labelpad=6)
    axes[1, 1].set_ylabel("Remaining Useful Life (Cycles)", labelpad=6)
    axes[1, 1].legend(loc="upper right", framealpha=0.9)

    fig_pdf = os.path.join(FIGURES_DIR, "Figure2_MultiRate_Preprocessing_VMD.pdf")
    fig_png = os.path.join(FIGURES_DIR, "Figure2_MultiRate_Preprocessing_VMD.png")
    
    save_clean_figure(fig, fig_pdf, dpi=300)
    save_clean_figure(fig, fig_png, dpi=300)
    plt.close(fig)

    print("\n[SUCCESS] Phase 1 Preprocessing and Figure 2 generation completed successfully!")
    print(f"Artifact output: {fig_pdf}")

if __name__ == "__main__":
    main()
