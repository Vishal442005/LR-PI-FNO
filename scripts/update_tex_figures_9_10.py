"""
Insert Figure 9 and Figure 10 into main_elsevier.tex and sync with main.tex.
"""
import os
import shutil

fpath = "research3/manuscript/elsarticle/main_elsevier.tex"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

# Figure 9 code
fig9_code = r'''
\begin{figure*}[!t]
\centering
\includegraphics[width=0.98\textwidth]{../figures/Figure9_Sensor_Noise_Sobolev_Robustness.pdf}
\caption{Prognostic sensor noise stress testing, telemetry loss tolerance, and Sobolev filtering physics: (a) Additive White Gaussian Noise (AWGN) stress testing from $\text{SNR} = -5\,\text{dB}$ to $+20\,\text{dB}$ demonstrating robust, graceful degradation of LR-PI-FNO; (b) Intermittent telemetry packet loss resilience under dropout rates from $0\%$ to $20\%$; (c) Frequency-domain Sobolev low-pass attenuation power spectrum $|u(k)|^2$ penalizing high-frequency sensor noise modes ($-k^2$ filtering); (d) Multi-channel gas-path sensor correlation and degradation sensitivity matrix.}
\label{fig:noise_robustness}
\end{figure*}
'''

# Figure 10 code
fig10_code = r'''
\begin{figure*}[!t]
\centering
\includegraphics[width=0.98\textwidth]{../figures/Figure10_Edge_Pipeline_Latency_Profiling.pdf}
\caption{Deterministic edge sensor ingestion pipeline, execution latency breakdown, and hardware profiling: (a) End-to-end multi-rate streaming ingestion and closed-loop prescriptive control pipeline featuring zero-copy DMA ring buffers, phase lifting, low-rank Tucker FNO inference, latent EKI parameter calibration, and CMDP actuation; (b) Real-time execution latency breakdown waterfall ($0.3 + 0.1 + 1.2 + 0.8 = 2.4\,\text{ms}$) operating well within industrial hard-real-time deadlines ($10.0\,\text{ms}$ inner loop, $100.0\,\text{ms}$ SCADA telemetry frame); (c) Edge hardware resource profiling (VRAM footprint and inference latency) across Tucker compression ranks.}
\label{fig:edge_pipeline}
\end{figure*}
'''

if "\\label{fig:noise_robustness}" not in text:
    anchor1 = r"\end{enumerate}"
    # find second or appropriate \end{enumerate} in Section 5
    pos1 = text.find("propagation across missing steps.\n\\end{enumerate}")
    if pos1 != -1:
        insert_pt1 = pos1 + len("propagation across missing steps.\n\\end{enumerate}")
        text = text[:insert_pt1] + "\n" + fig9_code + text[insert_pt1:]
        print("Inserted Figure 9")
    else:
        print("Anchor 1 not found!")

if "\\label{fig:edge_pipeline}" not in text:
    pos2 = text.find("closed-loop intervals.")
    if pos2 != -1:
        insert_pt2 = pos2 + len("closed-loop intervals.")
        text = text[:insert_pt2] + "\n" + fig10_code + text[insert_pt2:]
        print("Inserted Figure 10")
    else:
        print("Anchor 2 not found!")

# Also reference Figure 9 and 10 in the text
text = text.replace("rates up to $20\\%$.", "rates up to $20\\%$ (Fig.~\\ref{fig:noise_robustness}).")
text = text.replace("telemetry ingestion is structured across two channels:", "telemetry ingestion is structured across two channels (Fig.~\\ref{fig:edge_pipeline}):")

with open(fpath, "w", encoding="utf-8") as f:
    f.write(text)

# Sync to manuscript/main.tex
shutil.copy2(fpath, "research3/manuscript/main.tex")
print("Synced main_elsevier.tex to manuscript/main.tex")

# Sync to submission_latex/main.tex (with figures/ instead of ../figures/)
with open("research3/submission_latex/main.tex", "w", encoding="utf-8") as f:
    f.write(text.replace("../figures/", "figures/"))
print("Synced to submission_latex/main.tex")
