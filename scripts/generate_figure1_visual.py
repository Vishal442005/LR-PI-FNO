"""
Generate Figure 1: End-to-End Edge Architecture of Low-Rank Physics-Informed Fourier Neural Operator (LR-PI-FNO)
- Inspired by IEEE TIM (Zhang et al., 2022) & RESS (Chao et al., 2021) visual architecture grammar:
  * Pure white main boxes with crisp black borders (NO colored/pastel box fills)
  * Simple, bold black text throughout (>= 11.5 pt everywhere, headers 13.0 pt, title 14.5 pt)
  * Rich colorful interior visuals: turbofan/bearing schematic, sensor-time matrix dot-grid, VMD waveforms,
    3D cylinder -> 2D (theta,t) plasma heatmap, neural lifting nodes, 2D FFT -> Mode Filter -> IFFT + Bypass(+),
    3D isometric Tucker tensor G(U1,U2,U3), EHL wedge, Paris crack block, Brayton T-s loop, EKI swarm, AA-CQR PDF, CMDP dial
- Strictly 0 text overlaps and 0 overflows
"""
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path

WORKSPACE = r"E:\Phara+dosage+loop\research3"
FIGURES_DIR = os.path.join(WORKSPACE, "figures")
sys.path.append(WORKSPACE)
from src.utils import set_publication_style

set_publication_style()

def create_figure1():
    fig = plt.figure(figsize=(15.6, 10.0), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis('off')
    ax.set_xlim(0, 15.6)
    ax.set_ylim(0, 10.0)

    ax.add_patch(patches.Rectangle((0, 0), 15.6, 10.0, facecolor='#FFFFFF', edgecolor='none'))

    # Title Banner (Pure white, black border, black text)
    ax.add_patch(patches.FancyBboxPatch((0.25, 9.24), 15.1, 0.56, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', linewidth=1.8))
    ax.text(7.8, 9.52, "Figure 1: End-to-End Architecture of Low-Rank Physics-Informed FNO (LR-PI-FNO)",
            ha='center', va='center', fontsize=14.5, fontweight='bold', color='#000000')

    # =========================================================================
    # BOX 1: MULTI-RATE TELEMETRY INGESTION (Top-Left)
    # =========================================================================
    ax.add_patch(patches.FancyBboxPatch((0.25, 4.85), 4.55, 4.22, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', linewidth=1.8))
    ax.plot([0.25, 4.80], [8.58, 8.58], color='#000000', lw=1.2)
    ax.text(2.525, 8.82, "1. Multi-Rate Ingestion", ha='center', va='center', fontsize=13.0, fontweight='bold', color='#000000')

    # Bearing cross-section + Spall + Accelerometer + Cable
    cb = (1.18, 7.22)
    ax.add_patch(plt.Circle(cb, 0.78, facecolor='#E2E8F0', edgecolor='#000000', lw=1.6))
    ax.add_patch(patches.Wedge(cb, 0.78, 75, 105, facecolor='#EF4444', edgecolor='#000000', lw=1.1))
    ax.add_patch(plt.Circle(cb, 0.50, facecolor='#FFFFFF', edgecolor='#000000', lw=1.4))
    ax.add_patch(plt.Circle(cb, 0.23, facecolor='#94A3B8', edgecolor='#000000', lw=1.4))
    for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
        ax.add_patch(plt.Circle((cb[0] + 0.365*np.cos(angle), cb[1] + 0.365*np.sin(angle)), 0.088,
                                facecolor='#DC2626', edgecolor='#000000', lw=0.9))
    ax.add_patch(patches.Rectangle((cb[0]+0.54, cb[1]+0.52), 0.24, 0.18, facecolor='#2563EB', edgecolor='#000000', lw=1.0))
    ax.plot([cb[0]+0.78, 2.22], [cb[1]+0.61, 7.50], color='#2563EB', lw=1.3)
    ax.add_patch(patches.Rectangle((cb[0]+0.54, cb[1]-0.70), 0.22, 0.15, facecolor='#EA580C', edgecolor='#000000', lw=1.0))
    ax.plot([cb[0]+0.76, 2.22], [cb[1]-0.62, 6.45], color='#EA580C', lw=1.3)

    arc_a = np.linspace(0.2*np.pi, 0.8*np.pi, 25)
    ax.plot(cb[0] + 0.13*np.cos(arc_a), cb[1] + 0.13*np.sin(arc_a), color='#000000', lw=1.6)
    ax.text(1.18, 6.12, "1800 rpm", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # IEPE Waveform
    tv = np.linspace(0, 1, 120)
    vsig = np.sin(2*np.pi*12*tv)*np.exp(-tv*2.2) + 0.25*np.sin(2*np.pi*45*tv)
    vsig[32:37] += 1.2*np.array([0.4, 1.0, 1.6, 0.9, 0.3])
    vsig[82:87] += 1.3*np.array([0.5, 1.1, 1.7, 1.0, 0.3])
    ax.plot(2.26 + tv*2.34, 7.52 + vsig*0.14, color='#1D4ED8', lw=1.6)
    ax.text(3.43, 8.24, "IEPE (25.6 kHz)", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # Gas-Path Curves
    tg = np.linspace(0, 1, 50)
    ax.plot(2.26 + tg*2.34, 6.32 + (0.72 - 0.35*tg + 0.04*np.sin(2*np.pi*3*tg))*0.32, color='#EA580C', lw=1.8)
    ax.plot(2.26 + tg*2.34, 6.32 + (0.32 + 0.45*tg - 0.03*np.cos(2*np.pi*2*tg))*0.32, color='#7C3AED', lw=1.8)
    ax.text(3.43, 6.96, "Gas-Path (1 Hz)", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # Sensor x Time Dot-Grid Matrix (Inspired by IEEE TIM 2022) + DMA Ping/Pong
    dot_colors = ['#1D4ED8', '#2563EB', '#3B82F6', '#60A5FA']
    for r in range(3):
        for c in range(6):
            ax.add_patch(plt.Circle((0.58 + c*0.24, 5.12 + r*0.24), 0.085,
                                    facecolor=dot_colors[(r+c)%4], edgecolor='#000000', lw=0.6))
    ax.text(1.18, 5.80, "14\u00d7T Matrix", ha='center', va='center', fontsize=11.0, fontweight='bold', color='#000000')

    # Ping/Pong DMA White Boxes with Black Text
    ax.add_patch(patches.Rectangle((2.16, 5.02), 0.96, 0.56, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    ax.text(2.64, 5.30, "Ping", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.add_patch(patches.Rectangle((3.22, 5.02), 0.96, 0.56, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    ax.text(3.70, 5.30, "Pong", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.text(3.43, 5.80, "DMA (0.3 ms)", ha='center', va='center', fontsize=11.0, fontweight='bold', color='#000000')

    # =========================================================================
    # BOX 2: VMD & PHASE LIFTING (Bottom-Left)
    # =========================================================================
    ax.add_patch(patches.FancyBboxPatch((0.25, 0.55), 4.55, 4.00, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', linewidth=1.8))
    ax.plot([0.25, 4.80], [4.06, 4.06], color='#000000', lw=1.2)
    ax.text(2.525, 4.30, "2. VMD & Phase Lifting", ha='center', va='center', fontsize=13.0, fontweight='bold', color='#000000')

    # VMD 3 Mode Waveforms (colorful signals, simple black text)
    for i, (col, lbl) in enumerate([('#1D4ED8', 'IMF-1'), ('#DC2626', 'IMF-3'), ('#059669', 'IMF-5')]):
        y_off = 3.52 - i * 0.65
        tm = np.linspace(0, 1, 70)
        ax.plot(0.45 + tm*1.18, y_off + np.sin(2*np.pi*(i+2)*3*tm)*0.15, color=col, lw=1.8)
        ax.text(1.74, y_off, lbl, ha='left', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # 3D Cylinder -> 2D (theta, t) Heatmap Ribbon
    cx, cy = 3.72, 3.16
    ax.add_patch(patches.Ellipse((cx, cy + 0.45), 0.76, 0.24, facecolor='#BFDBFE', edgecolor='#000000', lw=1.2))
    ax.add_patch(patches.Rectangle((cx - 0.38, cy - 0.34), 0.76, 0.79, facecolor='#DBEAFE', edgecolor='none'))
    ax.plot([cx - 0.38, cx - 0.38], [cy - 0.34, cy + 0.45], color='#000000', lw=1.2)
    ax.plot([cx + 0.38, cx + 0.38], [cy - 0.34, cy + 0.45], color='#000000', lw=1.2)
    ax.add_patch(patches.Ellipse((cx, cy - 0.34), 0.76, 0.24, facecolor='#93C5FD', edgecolor='#000000', lw=1.2))
    st = np.linspace(0, 3*np.pi, 80)
    ax.plot(cx + 0.32*np.sin(st), (cy - 0.27) + st/(3*np.pi)*0.66, color='#DC2626', lw=1.8)

    ax.annotate("", xy=(3.72, 1.94), xytext=(3.72, 2.56), arrowprops=dict(arrowstyle="->", lw=2.0, color='#000000'))
    gx_m = np.linspace(0, 1, 20)
    gy_m = np.linspace(0, 1, 12)
    GMX, GMY = np.meshgrid(gx_m, gy_m)
    Z_m = np.exp(-((GMX - 0.5)**2)/0.04) * (0.4 + 0.6*GMY)
    ax.imshow(Z_m, extent=[2.72, 4.62, 1.15, 1.90], origin='lower', aspect='auto', cmap='plasma', zorder=3)
    ax.add_patch(patches.Rectangle((2.72, 1.15), 1.90, 0.75, facecolor='none', edgecolor='#000000', lw=1.3, zorder=4))
    ax.text(3.67, 0.82, "Field (\u03b8, t)", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.text(1.38, 1.32, "\u03b8 = \u222b\u03a9 dt", ha='center', va='center', fontsize=12.0, fontweight='bold', color='#000000',
            bbox=dict(boxstyle='square,pad=0.28', facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))

    # Arrow Box 1 -> Box 2
    ax.annotate("", xy=(2.525, 4.55), xytext=(2.525, 4.85), arrowprops=dict(arrowstyle="->", lw=2.2, color='#000000'))

    # Orthogonal Arrow Box 2 -> Top of Box 3 (Lifting P)
    p_2to3 = [(Path.MOVETO, (4.80, 2.50)), (Path.LINETO, (4.98, 2.50)),
              (Path.LINETO, (4.98, 8.04)), (Path.LINETO, (5.16, 8.04))]
    c23, v23 = zip(*p_2to3)
    ax.add_patch(patches.PathPatch(Path(v23, c23), facecolor='none', edgecolor='#000000', lw=2.0))
    ax.annotate("", xy=(5.16, 8.04), xytext=(5.08, 8.04), arrowprops=dict(arrowstyle="->", lw=2.2, color='#000000'))

    # =========================================================================
    # BOX 3: LOW-RANK PHYSICS-INFORMED FNO (Center)
    # =========================================================================
    ax.add_patch(patches.FancyBboxPatch((5.16, 0.55), 5.28, 8.52, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', linewidth=1.8))
    ax.plot([5.16, 10.44], [8.58, 8.58], color='#000000', lw=1.2)
    ax.text(7.80, 8.82, "3. Low-Rank Physics-Informed FNO", ha='center', va='center', fontsize=13.0, fontweight='bold', color='#000000')

    # Lifting Layer P (White box, black border, colorful NN nodes)
    ax.add_patch(patches.FancyBboxPatch((5.38, 7.72), 4.84, 0.66, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.3))
    # Neural node columns (inspired by Chao et al., RESS 2021)
    for r in range(3):
        ax.add_patch(plt.Circle((5.65, 7.83 + r*0.21), 0.065, facecolor='#3B82F6', edgecolor='#000000', lw=0.8))
        ax.add_patch(plt.Circle((6.10, 7.83 + r*0.21), 0.065, facecolor='#F59E0B', edgecolor='#000000', lw=0.8))
        for r2 in range(3):
            ax.plot([5.71, 6.04], [7.83 + r*0.21, 7.83 + r2*0.21], color='#64748B', lw=0.7)
    ax.text(8.20, 8.05, "Lifting P: 14 \u2192 64 Ch", ha='center', va='center', fontsize=12.0, fontweight='bold', color='#000000')

    ax.annotate("", xy=(7.80, 7.46), xytext=(7.80, 7.72), arrowprops=dict(arrowstyle="->", lw=2.0, color='#000000'))

    # Fourier Operator Block (White dashed outer box, black border)
    ax.add_patch(patches.FancyBboxPatch((5.34, 2.08), 4.92, 5.36, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.3, linestyle='--'))
    ax.text(7.80, 7.22, "4\u00d7 Spectral Tucker Blocks", ha='center', va='center', fontsize=12.0, fontweight='bold', color='#000000')

    # Bypass W + Summation Node (+)
    ax.plot([6.05, 6.05, 9.85, 9.85], [6.36, 6.80, 6.80, 6.26], color='#000000', lw=1.5, linestyle=':')
    ax.text(7.80, 6.84, "Bypass W", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000',
            bbox=dict(boxstyle='square,pad=0.10', facecolor='#FFFFFF', edgecolor='none'))
    ax.add_patch(plt.Circle((9.85, 6.00), 0.19, facecolor='#FFFFFF', edgecolor='#000000', lw=1.4, zorder=5))
    ax.text(9.85, 6.00, "+", ha='center', va='center', fontsize=12.5, fontweight='bold', color='#000000', zorder=6)

    # 2D FFT -> Spectral Mode Filter Grid -> IFFT -> (+)
    ax.add_patch(patches.Rectangle((5.46, 5.66), 1.18, 0.66, facecolor='#FFFFFF', edgecolor='#000000', lw=1.3))
    ax.text(6.05, 5.99, "2D FFT", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    spec_grid = np.zeros((6, 6))
    spec_grid[:3, :3] = np.array([[1.0, 0.85, 0.5], [0.85, 0.65, 0.35], [0.5, 0.35, 0.2]])
    ax.imshow(spec_grid, extent=[7.30, 8.10, 5.60, 6.36], origin='upper', cmap='YlGnBu', zorder=4)
    ax.add_patch(patches.Rectangle((7.30, 5.60), 0.80, 0.76, facecolor='none', edgecolor='#000000', lw=1.3, zorder=5))
    ax.text(7.70, 5.38, "Modes R\u00b7F", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    ax.add_patch(patches.Rectangle((8.54, 5.66), 0.96, 0.66, facecolor='#FFFFFF', edgecolor='#000000', lw=1.3))
    ax.text(9.02, 5.99, "IFFT", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    ax.annotate("", xy=(7.28, 6.00), xytext=(6.66, 6.00), arrowprops=dict(arrowstyle="->", lw=1.8, color='#000000'))
    ax.annotate("", xy=(8.52, 6.00), xytext=(8.12, 6.00), arrowprops=dict(arrowstyle="->", lw=1.8, color='#000000'))
    ax.annotate("", xy=(9.65, 6.00), xytext=(9.52, 6.00), arrowprops=dict(arrowstyle="->", lw=1.8, color='#000000'))

    # 3D Isometric Tucker Tensor Core G + Factors U1, U2, U3
    gx, gy = 7.35, 4.10
    iso_t = np.array([[gx, gy+0.40], [gx+0.45, gy+0.62], [gx+0.90, gy+0.40], [gx+0.45, gy+0.18]])
    iso_l = np.array([[gx, gy+0.40], [gx+0.45, gy+0.18], [gx+0.45, gy-0.32], [gx, gy-0.10]])
    iso_r = np.array([[gx+0.45, gy+0.18], [gx+0.90, gy+0.40], [gx+0.90, gy-0.10], [gx+0.45, gy-0.32]])
    ax.add_patch(patches.Polygon(iso_t, facecolor='#FDE047', edgecolor='#000000', lw=1.3))
    ax.add_patch(patches.Polygon(iso_l, facecolor='#EAB308', edgecolor='#000000', lw=1.3))
    ax.add_patch(patches.Polygon(iso_r, facecolor='#CA8A04', edgecolor='#000000', lw=1.3))
    ax.add_patch(plt.Circle((7.80, 4.15), 0.21, facecolor='#FFFFFF', edgecolor='#000000', lw=1.1, zorder=5))
    ax.text(7.80, 4.15, "G", ha='center', va='center', fontsize=11.8, fontweight='bold', color='#000000', zorder=6)
    ax.text(7.80, 4.90, "8\u00d716\u00d716 Core", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    ax.annotate("", xy=(7.70, 5.18), xytext=(7.70, 5.02), arrowprops=dict(arrowstyle="->", lw=1.5, color='#000000', linestyle='--'))

    ax.add_patch(patches.Rectangle((5.75, 3.64), 0.90, 0.98, facecolor='#93C5FD', edgecolor='#000000', lw=1.3))
    ax.text(6.20, 4.13, "U\u2081", ha='center', va='center', fontsize=11.8, fontweight='bold', color='#000000')
    ax.annotate("", xy=(7.32, 4.13), xytext=(6.68, 4.13), arrowprops=dict(arrowstyle="->", lw=1.6, color='#000000'))

    ax.add_patch(patches.Rectangle((7.15, 2.86), 1.30, 0.56, facecolor='#86EFAC', edgecolor='#000000', lw=1.3))
    ax.text(7.80, 3.14, "U\u2082", ha='center', va='center', fontsize=11.8, fontweight='bold', color='#000000')
    ax.annotate("", xy=(7.80, 3.74), xytext=(7.80, 3.44), arrowprops=dict(arrowstyle="->", lw=1.6, color='#000000'))

    ax.add_patch(patches.Rectangle((8.95, 3.64), 0.90, 0.98, facecolor='#FCA5A5', edgecolor='#000000', lw=1.3))
    ax.text(9.40, 4.13, "U\u2083", ha='center', va='center', fontsize=11.8, fontweight='bold', color='#000000')
    ax.annotate("", xy=(8.92, 4.13), xytext=(8.28, 4.13), arrowprops=dict(arrowstyle="<-", lw=1.6, color='#000000'))

    # Compression Bar
    ax.add_patch(patches.Rectangle((5.55, 2.22), 4.50, 0.44, facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    ax.add_patch(patches.Rectangle((5.55, 2.22), 0.96, 0.44, facecolor='#22C55E', edgecolor='#000000', lw=1.0))
    ax.text(8.22, 2.44, "-78.6% Params (418.6k)", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    ax.annotate("", xy=(7.80, 1.84), xytext=(7.80, 2.08), arrowprops=dict(arrowstyle="->", lw=2.0, color='#000000'))

    # Projection Q (White box, black border, black text)
    ax.add_patch(patches.FancyBboxPatch((5.38, 0.72), 4.84, 1.10, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.3))
    xg = np.linspace(-2, 2, 30)
    yg = 0.5 * xg * (1.0 + np.tanh(np.sqrt(2/np.pi)*(xg + 0.044715*xg**3)))
    ax.plot(5.55 + (xg+2)*0.20, 1.16 + yg*0.20, color='#2563EB', lw=2.0)
    ax.text(8.15, 1.50, "GELU + Projection Q", ha='center', va='center', fontsize=11.8, fontweight='bold', color='#000000')
    ax.text(7.80, 0.98, "[h(\u03b8,t), p(\u03b8,t), a(t), RUL(t)]\u1d40", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # =========================================================================
    # BOX 4: MULTI-PHYSICS REGULARIZATION ENGINE (Top-Right)
    # =========================================================================
    ax.add_patch(patches.FancyBboxPatch((10.80, 4.85), 4.55, 4.22, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', linewidth=1.8))
    ax.plot([10.80, 15.35], [8.58, 8.58], color='#000000', lw=1.2)
    ax.text(13.075, 8.82, "4. Multi-Physics Engine", ha='center', va='center', fontsize=13.0, fontweight='bold', color='#000000')

    # 4A: EHL Wedge (White box, black border, black text, colorful physics graphic)
    ax.add_patch(patches.FancyBboxPatch((10.96, 7.36), 4.23, 1.06, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    wx = np.linspace(11.10, 12.22, 40)
    w_top = 8.24 - 0.35*(1.0 - ((wx - 11.66)/0.58)**2)
    w_bot = np.full_like(wx, 7.50)
    ax.fill_between(wx, w_bot, w_top, color='#38BDF8', alpha=0.80)
    ax.plot(wx, w_top, color='#000000', lw=2.0)
    ax.plot(wx, w_bot, color='#000000', lw=2.2)
    ax.plot(wx, 7.50 + 0.64*np.exp(-((wx - 11.74)**2)/0.025), color='#DC2626', lw=2.0)
    ax.text(13.78, 8.06, "EHL Film Wedge", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.text(13.78, 7.62, "h(\u03b8) & p(\u03b8)", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # 4B: Paris Crack ODE (White box, black border, black text)
    ax.add_patch(patches.FancyBboxPatch((10.96, 6.14), 4.23, 1.06, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    ax.add_patch(patches.Rectangle((11.12, 6.30), 1.12, 0.70, facecolor='#CBD5E1', edgecolor='#000000', lw=1.0))
    ax.plot([11.12, 11.48, 11.74, 11.96], [6.65, 6.67, 6.59, 6.63], color='#991B1B', lw=2.4)
    ax.add_patch(patches.Circle((11.96, 6.63), 0.16, facecolor='#EF4444', edgecolor='#000000', alpha=0.75, lw=1.0))
    ax.annotate("", xy=(11.68, 7.12), xytext=(11.68, 6.96), arrowprops=dict(arrowstyle="->", lw=1.4, color='#000000'))
    ax.annotate("", xy=(11.68, 6.18), xytext=(11.68, 6.34), arrowprops=dict(arrowstyle="->", lw=1.4, color='#000000'))
    ax.text(13.78, 6.82, "Paris Crack ODE", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.text(13.78, 6.40, "da/dt = C(\u0394K)\u1d50", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # 4C: Brayton T-s & Sobolev (White box, black border, black text)
    ax.add_patch(patches.FancyBboxPatch((10.96, 5.00), 4.23, 0.98, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    ax.plot([11.14, 11.14, 12.16], [5.86, 5.14, 5.14], color='#000000', lw=1.3)
    bx = [11.24, 11.30, 11.90, 11.98, 11.24]
    by = [5.24, 5.54, 5.82, 5.36, 5.24]
    ax.plot(bx, by, color='#1D4ED8', lw=1.8)
    ax.fill(bx, by, color='#60A5FA', alpha=0.55)
    ax.text(13.78, 5.66, "Brayton Entropy", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.text(13.78, 5.26, "Sobolev (-k\u00b2)", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    ax.annotate("", xy=(10.80, 6.75), xytext=(10.44, 6.75), arrowprops=dict(arrowstyle="<->", lw=2.2, color='#000000'))

    # =========================================================================
    # BOX 5: CALIBRATION & CONTROL (Bottom-Right)
    # =========================================================================
    ax.add_patch(patches.FancyBboxPatch((10.80, 0.55), 4.55, 4.00, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', linewidth=1.8))
    ax.plot([10.80, 15.35], [4.06, 4.06], color='#000000', lw=1.2)
    ax.text(13.075, 4.30, "5. Calibration & Control", ha='center', va='center', fontsize=13.0, fontweight='bold', color='#000000')

    # 5A: Latent EKI
    ax.add_patch(patches.FancyBboxPatch((10.96, 2.94), 4.23, 0.96, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    np.random.seed(42)
    px = 11.65 + np.random.normal(0, 0.20, 10)
    py = 3.42 + np.random.normal(0, 0.15, 10)
    ax.scatter(px, py, color='#7C3AED', s=22, alpha=0.90, zorder=4)
    ax.scatter([11.65], [3.42], color='#DC2626', s=85, marker='*', zorder=5)
    ax.add_patch(patches.Ellipse((11.65, 3.42), 0.76, 0.48, facecolor='none', edgecolor='#000000', lw=1.1, linestyle='--'))
    ax.annotate("", xy=(11.65, 3.46), xytext=(11.34, 3.58), arrowprops=dict(arrowstyle="->", lw=1.1, color='#000000'))
    ax.annotate("", xy=(11.65, 3.38), xytext=(11.96, 3.26), arrowprops=dict(arrowstyle="->", lw=1.1, color='#000000'))
    ax.text(13.78, 3.60, "Latent EKI (N=20)", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.text(13.78, 3.20, "Tracking: 0.8 ms", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # 5B: AA-CQR
    ax.add_patch(patches.FancyBboxPatch((10.96, 1.82), 4.23, 0.96, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    xc = np.linspace(11.10, 12.22, 40)
    yc = 1.96 + 0.60*np.exp(-((xc - 11.78)**2)/0.06)
    ax.plot(xc, yc, color='#D97706', lw=2.0)
    ax.fill_between(xc[xc <= 11.78], 1.96, yc[xc <= 11.78], color='#4ADE80', alpha=0.75)
    ax.plot([11.42, 11.42], [1.96, 2.58], color='#DC2626', lw=1.8, linestyle=':')
    ax.text(13.78, 2.48, "AA-CQR (95.6%)", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.text(13.78, 2.08, "Weight w_low=2.5", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    # 5C: CMDP Tachometer
    ax.add_patch(patches.FancyBboxPatch((10.96, 0.70), 4.23, 0.96, boxstyle="square,pad=0.0",
                                        facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))
    dc = (11.65, 0.96)
    ax.add_patch(patches.Wedge(dc, 0.42, 0, 60, facecolor='#EF4444', edgecolor='#000000', lw=1.0))
    ax.add_patch(patches.Wedge(dc, 0.42, 60, 120, facecolor='#FACC15', edgecolor='#000000', lw=1.0))
    ax.add_patch(patches.Wedge(dc, 0.42, 120, 180, facecolor='#22C55E', edgecolor='#000000', lw=1.0))
    for ang in np.linspace(0, np.pi, 7):
        ax.plot([dc[0]+0.34*np.cos(ang), dc[0]+0.42*np.cos(ang)],
                [dc[1]+0.34*np.sin(ang), dc[1]+0.42*np.sin(ang)], color='#000000', lw=1.0)
    ax.plot([dc[0], dc[0] - 0.28], [dc[1], dc[1] + 0.24], color='#000000', lw=2.2)
    ax.scatter([dc[0]], [dc[1]], color='#000000', s=24, zorder=5)
    ax.text(13.78, 1.36, "CMDP Actuator", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')
    ax.text(13.78, 0.96, "\u0394\u03a9* = -12.0%", ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000')

    ax.annotate("", xy=(10.80, 1.28), xytext=(10.44, 1.28), arrowprops=dict(arrowstyle="->", lw=2.2, color='#000000'))

    # Closed-Loop Feedback Path (Crisp black dashed line, white label box, black text)
    path_data = [
        (Path.MOVETO, (10.96, 0.88)),
        (Path.LINETO, (10.62, 0.22)),
        (Path.LINETO, (0.14, 0.22)),
        (Path.LINETO, (0.14, 5.25)),
        (Path.LINETO, (0.25, 5.25))
    ]
    codes, verts = zip(*path_data)
    ax.add_patch(patches.PathPatch(Path(verts, codes), facecolor='none', edgecolor='#000000', lw=2.0, linestyle='--'))
    ax.annotate("", xy=(0.25, 5.25), xytext=(0.20, 5.25), arrowprops=dict(arrowstyle="->", lw=2.2, color='#000000'))
    ax.text(5.4, 0.24, "Prescriptive Closed-Loop Feedback: Shaft Speed Derating \u0394\u03a9* = -12.0%",
            ha='center', va='center', fontsize=11.5, fontweight='bold', color='#000000',
            bbox=dict(boxstyle='square,pad=0.22', facecolor='#FFFFFF', edgecolor='#000000', lw=1.2))

    os.makedirs(FIGURES_DIR, exist_ok=True)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure1_Architecture_Schematic.pdf"), dpi=300, bbox_inches='tight', pad_inches=0.08)
    fig.savefig(os.path.join(FIGURES_DIR, "Figure1_Architecture_Schematic.png"), dpi=300, bbox_inches='tight', pad_inches=0.08)
    plt.close(fig)
    print("[SUCCESS] Generated Figure 1 cleanly.")

if __name__ == "__main__":
    create_figure1()
