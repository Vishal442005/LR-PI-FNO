"""
Generate Figure 10: Deterministic Edge Sensor Ingestion Pipeline and Real-Time Profiling
- Panel (a): Pure white container boxes with crisp black borders and simple black text (>= 11.0 pt),
  rich colorful interior visuals (waveforms, phase orbit, 2D heatmap strip, Tucker core, EKI swarm, tachometer dial)
- Panel (b): Real-time execution latency waterfall (2.4 ms vs 10.0 ms deadline)
- Panel (c): Edge hardware profiling across Tucker ranks (VRAM & Latency)
- Strictly 0 text overlaps and 0 overflows
"""
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

WORKSPACE = r"E:\Phara+dosage+loop\research3"
FIGURES_DIR = os.path.join(WORKSPACE, "figures")
sys.path.append(WORKSPACE)
from src.utils import set_publication_style

set_publication_style()

def create_figure10():
    fig = plt.figure(figsize=(15.6, 11.4), dpi=300)

    # Panel (a): Pure white boxes, black borders, simple black text, colorful interior visuals
    ax_a = fig.add_axes([0.04, 0.53, 0.92, 0.43])
    ax_a.set_xlim(0, 100)
    ax_a.set_ylim(0, 44)
    ax_a.axis('off')

    ax_a.text(0.0, 42.5, "(a) Deterministic Multi-Rate Edge Ingestion & Closed-Loop Prescriptive Pipeline",
              fontsize=14.0, fontweight='bold', color='#000000', ha='left', va='top')

    boxes = [
        {"x": 0.8, "w": 17.2, "title": "1. Multi-Rate DMA"},
        {"x": 20.8, "w": 17.2, "title": "2. Phase Lifting"},
        {"x": 40.8, "w": 18.4, "title": "3. Tucker LR-FNO"},
        {"x": 62.0, "w": 18.0, "title": "4. EKI & AA-CQR"},
        {"x": 82.8, "w": 16.4, "title": "5. CMDP Control"}
    ]

    for b in boxes:
        ax_a.add_patch(patches.FancyBboxPatch((b["x"], 3.5), b["w"], 34.5, boxstyle="square,pad=0.0",
                                              facecolor="#FFFFFF", edgecolor="#000000", linewidth=1.8, zorder=2))
        ax_a.plot([b["x"], b["x"] + b["w"]], [33.6, 33.6], color="#000000", lw=1.2, zorder=3)
        ax_a.text(b["x"] + b["w"]/2.0, 35.8, b["title"], fontsize=12.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)

    # Stage 1: Colorful waveforms + white Ping/Pong boxes with black text
    tw = np.linspace(0, 14, 50)
    ax_a.plot(1.6 + tw*(15.4/14.0), 25.0 + 3.0*np.sin(2.5*tw)*np.exp(-0.05*tw), color='#EA580C', lw=2.0, zorder=3)
    ax_a.text(9.4, 30.2, "25.6 kHz IEPE", fontsize=11.0, color='#000000', fontweight='bold', ha='center', zorder=4)

    ax_a.plot(1.6 + tw*(15.4/14.0), 15.0 + 1.8*np.sin(0.4*tw), color='#1D4ED8', lw=2.0, zorder=3)
    ax_a.text(9.4, 19.2, "1 Hz Gas-Path", fontsize=11.0, color='#000000', fontweight='bold', ha='center', zorder=4)

    ax_a.add_patch(patches.Rectangle((2.0, 5.2), 6.8, 4.6, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2, zorder=3))
    ax_a.add_patch(patches.Rectangle((10.0, 5.2), 6.8, 4.6, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2, zorder=3))
    ax_a.text(5.4, 7.5, "Ping", fontsize=11.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)
    ax_a.text(13.4, 7.5, "Pong", fontsize=11.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)

    # Stage 2: Colorful orbit + plasma heatmap strip + VMD white boxes
    ax_a.add_patch(patches.Circle((29.4, 24.5), 5.6, facecolor='#DBEAFE', edgecolor='#000000', lw=1.5, linestyle='--', zorder=3))
    ax_a.scatter([29.4 + 5.6*np.cos(np.pi/4)], [24.5 + 5.6*np.sin(np.pi/4)], color='#DC2626', s=70, zorder=4)
    ax_a.text(29.4, 24.5, "\u03b8 = \u222b\u03a9 dt", fontsize=11.5, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)

    ax_a.add_patch(patches.Rectangle((22.4, 11.2), 14.0, 3.8, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2, zorder=3))
    ax_a.add_patch(patches.Rectangle((22.4, 5.4), 14.0, 3.8, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2, zorder=3))
    ax_a.text(29.4, 13.1, "IMF-1 Mode", fontsize=11.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)
    ax_a.text(29.4, 7.3, "IMF-3 BPFO", fontsize=11.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)

    # Stage 3: Colorful Tucker Core & Factors with black text
    ax_a.add_patch(patches.Rectangle((46.5, 19.5), 7.4, 7.2, facecolor='#FDE047', edgecolor='#000000', lw=1.4, zorder=3))
    ax_a.text(50.2, 23.1, "Core G", fontsize=11.2, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)
    ax_a.add_patch(patches.Rectangle((42.2, 19.5), 3.0, 7.2, facecolor='#93C5FD', edgecolor='#000000', lw=1.2, zorder=3))
    ax_a.add_patch(patches.Rectangle((46.5, 13.6), 7.4, 4.0, facecolor='#86EFAC', edgecolor='#000000', lw=1.2, zorder=3))
    ax_a.text(43.7, 23.1, "U\u2081", fontsize=11.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)
    ax_a.text(50.2, 15.6, "U\u2082", fontsize=11.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)
    ax_a.text(50.0, 7.5, "1.2 ms (FP16)", fontsize=11.2, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)

    # Stage 4: Colorful EKI swarm + AA-CQR band with black text
    np.random.seed(99)
    px = np.random.uniform(64.5, 77.5, 14)
    py = np.random.uniform(21.0, 28.5, 14)
    ax_a.scatter(px, py, color='#2563EB', s=34, alpha=0.88, zorder=3)
    ax_a.scatter([np.mean(px)], [np.mean(py)], color='#DC2626', s=95, marker='*', zorder=4)
    ax_a.text(71.0, 30.6, "EKI (N=20)", fontsize=11.0, fontweight='bold', color='#000000', ha='center', zorder=4)

    ax_a.add_patch(patches.Rectangle((64.0, 10.5), 14.0, 4.8, facecolor='#86EFAC', edgecolor='#000000', lw=1.3, zorder=3))
    ax_a.plot([66.0, 76.0], [12.9, 12.9], 'k-', lw=1.8, zorder=4)
    ax_a.scatter([71.0], [12.9], color='#DC2626', s=55, zorder=5)
    ax_a.text(71.0, 6.8, "AA-CQR (0.8 ms)", fontsize=11.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)

    # Stage 5: Tri-color tachometer dial + ARINC-429 white box with black text
    ax_a.add_patch(patches.Wedge((91.0, 20.5), 5.6, 0, 60, facecolor='#EF4444', edgecolor='#000000', lw=1.1, zorder=3))
    ax_a.add_patch(patches.Wedge((91.0, 20.5), 5.6, 60, 120, facecolor='#FACC15', edgecolor='#000000', lw=1.1, zorder=3))
    ax_a.add_patch(patches.Wedge((91.0, 20.5), 5.6, 120, 180, facecolor='#22C55E', edgecolor='#000000', lw=1.1, zorder=3))
    ax_a.plot([91.0, 87.3], [20.5, 24.4], color='#000000', lw=2.5, zorder=4)
    ax_a.scatter([91.0], [20.5], color='#000000', s=40, zorder=5)
    ax_a.text(91.0, 15.6, "\u0394\u03a9* = -12%", fontsize=11.2, fontweight='bold', color='#000000', ha='center', zorder=4)

    ax_a.add_patch(patches.Rectangle((84.2, 5.2), 13.6, 4.8, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2, zorder=3))
    ax_a.text(91.0, 7.6, "ARINC-429", fontsize=11.0, fontweight='bold', color='#000000', ha='center', va='center', zorder=4)

    for x1, x2 in [(18.0, 20.8), (38.0, 40.8), (59.2, 62.0), (80.0, 82.8)]:
        ax_a.annotate('', xy=(x2, 21.0), xytext=(x1, 21.0),
                      arrowprops=dict(facecolor='#000000', edgecolor='#000000', width=2.0, headwidth=7, shrink=0.05), zorder=5)

    ax_a.annotate('', xy=(9.4, 2.8), xytext=(91.0, 2.8),
                  arrowprops=dict(facecolor='#000000', edgecolor='#000000', linestyle='--', width=1.8, headwidth=7, shrink=0.01), zorder=5)
    ax_a.text(50.0, 0.9, "Real-Time Closed-Loop Adaptation (T_cycle = 2.4 ms << 10.0 ms)",
              fontsize=11.5, fontweight='bold', color='#000000', ha='center', va='center', zorder=5)

    # Panel (b)
    ax_b = fig.add_axes([0.07, 0.08, 0.40, 0.36])
    stages = ['DMA', 'Phase', 'LR-FNO', 'EKI', 'Total']
    latencies = [0.3, 0.1, 1.2, 0.8, 2.4]
    bar_colors = ['#0284C7', '#4F46E5', '#D97706', '#16A34A', '#1B365D']

    bars = ax_b.bar(stages, latencies, color=bar_colors, width=0.55, edgecolor='#000000', linewidth=1.2)
    for bar in bars:
        h = bar.get_height()
        ax_b.text(bar.get_x() + bar.get_width()/2.0, h + 0.85, f"{h:.1f} ms",
                  ha='center', va='bottom', fontsize=11.0, fontweight='bold')

    ax_b.axhline(y=10.0, color='#DC2626', linestyle='--', linewidth=2.2, label='Deadline (10 ms)')
    ax_b.axhline(y=5.0, color='#F59E0B', linestyle=':', linewidth=2.0, label='Margin (5 ms)')
    ax_b.axhspan(2.4, 10.0, color='#ECFDF5', alpha=0.55, label='76% Buffer')

    ax_b.set_title("(b) Execution Latency Breakdown", fontweight='bold', fontsize=14.0, pad=12)
    ax_b.set_ylabel("Execution Time (ms)", labelpad=8, fontsize=12.5)
    ax_b.set_ylim(0, 16.0)
    ax_b.set_yticks([2, 4, 6, 8, 10, 12, 14])
    ax_b.tick_params(axis='both', labelsize=11.5, pad=6)
    ax_b.legend(loc="upper left", framealpha=0.94, fontsize=10.8, labelspacing=0.95, borderpad=0.5)

    # Panel (c)
    ax_c = fig.add_axes([0.56, 0.08, 0.39, 0.36])
    ranks = ['Dense', 'R=16', 'R=8', 'R=4']
    x_idx = np.arange(len(ranks)) * 1.40
    width = 0.45

    vram_mb = [42.8, 12.4, 6.8, 3.2]
    latency_ms = [8.4, 2.8, 1.2, 0.7]

    color_v = '#4C72B0'
    bars1 = ax_c.bar(x_idx - width/2 - 0.04, vram_mb, width, label='VRAM (MB)', color=color_v, edgecolor='#000000', lw=1.1)
    ax_c.set_ylabel("VRAM Footprint (MB)", color=color_v, labelpad=8, fontsize=12.5)
    ax_c.tick_params(axis='y', labelcolor=color_v, labelsize=11.5)
    ax_c.set_ylim(0, 62)

    for b in bars1:
        h = b.get_height()
        ax_c.text(b.get_x() + b.get_width()/2.0, h + 1.2, f"{h:.1f}", ha='center', va='bottom', fontsize=11.0, color=color_v, fontweight='bold')

    ax_c2 = ax_c.twinx()
    color_l = '#D95F02'
    bars2 = ax_c2.bar(x_idx + width/2 + 0.04, latency_ms, width, label='Latency (ms)', color=color_l, edgecolor='#000000', lw=1.1)
    ax_c2.set_ylabel("Latency (ms)", color=color_l, labelpad=8, fontsize=12.5)
    ax_c2.tick_params(axis='y', labelcolor=color_l, labelsize=11.5)
    ax_c2.set_ylim(0, 11.5)
    ax_c2.set_yticks([2, 4, 6, 8, 10])
    ax_c2.grid(False)

    for b in bars2:
        h = b.get_height()
        ax_c2.text(b.get_x() + b.get_width()/2.0, h + 1.2, f"{h:.1f}", ha='center', va='bottom', fontsize=11.0, color=color_l, fontweight='bold')

    ax_c.set_xticks(x_idx)
    ax_c.set_xticklabels(ranks, fontsize=11.5)
    ax_c.tick_params(axis='x', pad=6)
    ax_c.set_title("(c) Edge Resource Profiling", fontweight='bold', fontsize=14.0, pad=12)

    ax_c.text(2.8, 46.0, "R=8: -78.6% Params | 6.8 MB",
              fontsize=11.0, fontweight='bold', color='#000000', ha='center',
              bbox=dict(boxstyle='square,pad=0.28', facecolor='#FFFFFF', edgecolor='#000000', lw=1.1))

    os.makedirs(FIGURES_DIR, exist_ok=True)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure10_Edge_Pipeline_Latency_Profiling.pdf"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure10_Edge_Pipeline_Latency_Profiling.png"), dpi=300, bbox_inches='tight', pad_inches=0.1)
    plt.close(fig)
    print("[SUCCESS] Generated Figure 10 cleanly.")

if __name__ == "__main__":
    create_figure10()
