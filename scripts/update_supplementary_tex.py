"""
Update Supplementary_Information.tex with Section S6 (Figures S1 and S2)
and sync across manuscript, submission_latex, and submission_TIM.
"""
import os
import shutil

supp_path = "research3/manuscript/Supplementary_Information.tex"

with open(supp_path, "r", encoding="utf-8") as f:
    text = f.read()

# Update affiliation if needed
if "Department of Mechanical Engineering" in text:
    text = text.replace("Department of Mechanical Engineering", "Department of Electronics and Communication Engineering")

# Add Section S6 before \end{document}
sec_s6 = r'''
\newpage
\section{Section S6: Comprehensive Sensor Stress-Testing and Deterministic Edge Architecture}
\label{sec:S6}

\subsection{Sensor Noise Robustness and Frequency Attenuation Physics}
Figure~\ref{fig:supp_noise} details the prognostic performance of LR-PI-FNO and comparator baselines under severe sensory impairments. Panel~(a) benchmarks Additive White Gaussian Noise (AWGN) stress testing from $\text{SNR} = -5\,\text{dB}$ to $+20\,\text{dB}$. While baseline sequence architectures suffer runaway error amplification due to unconstrained recurrent error accumulation, LR-PI-FNO exhibits graceful degradation owing to its continuous Fourier representation. Panel~(b) demonstrates tolerance against intermittent wireless telemetry packet dropouts up to $20\%$. Panel~(c) plots the frequency-domain power spectral density $|u(k)|^2$ as a function of wavenumber $k$, confirming that the exact Sobolev regularizer $\|(j\omega)\hat{u}(\omega)\|^2$ functions as an intrinsic low-pass filter with $-k^2$ spectral attenuation. Panel~(d) depicts the cross-correlation matrix across all 14 gas-path sensor channels.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.95\textwidth]{../figures/Figure9_Sensor_Noise_Sobolev_Robustness.pdf}
\caption{Figure S1: Prognostic sensor noise stress testing, telemetry loss tolerance, and Sobolev filtering physics: (a) AWGN stress testing from $\text{SNR} = -5\,\text{dB}$ to $+20\,\text{dB}$; (b) Intermittent telemetry packet loss tolerance ($0\%$ to $20\%$); (c) Frequency-domain Sobolev low-pass attenuation power spectrum $|u(k)|^2$; (d) Multi-channel gas-path sensor correlation matrix.}
\label{fig:supp_noise}
\end{figure}

\subsection{Deterministic Edge Pipeline and Execution Latency Breakdown}
Figure~\ref{fig:supp_edge} presents the deterministic real-time hardware execution architecture. Panel~(a) outlines the five-stage edge streaming pipeline spanning DMA double buffering, VMD phase lifting, Tucker-compressed spectral convolution, Latent EKI parameter synchronization, and CMDP actuation. Panel~(b) provides the execution latency waterfall breakdown ($0.3 + 0.1 + 1.2 + 0.8 = 2.4\,\text{ms}$), well within industrial hard-real-time deadlines ($10.0\,\text{ms}$ inner control loop, $100.0\,\text{ms}$ SCADA telemetry frame). Panel~(c) benchmarks VRAM footprint and inference latency across Tucker core compression ranks.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.95\textwidth]{../figures/Figure10_Edge_Pipeline_Latency_Profiling.pdf}
\caption{Figure S2: Deterministic edge sensor ingestion pipeline, execution latency breakdown, and hardware profiling: (a) End-to-end multi-rate streaming ingestion and closed-loop prescriptive control pipeline; (b) Real-time execution latency breakdown waterfall ($2.4\,\text{ms}$ total); (c) Edge hardware resource profiling (VRAM footprint and inference latency) across Tucker compression ranks.}
\label{fig:supp_edge}
\end{figure}
'''

if "\\section{Section S6:" not in text:
    text = text.replace("\\end{document}", sec_s6 + "\n\\end{document}")

with open(supp_path, "w", encoding="utf-8") as f:
    f.write(text)

# Sync to submission_latex and submission_TIM
target_dirs = [
    "research3/submission_latex",
    "research3/submission_TIM"
]

for td in target_dirs:
    dest = os.path.join(td, "Supplementary_Information.tex")
    # In submission directories, figure path might be figures/...
    text_td = text.replace("../figures/", "figures/")
    with open(dest, "w", encoding="utf-8") as f:
        f.write(text_td)
    print(f"Synced Supplementary_Information.tex to {td}")

print("[SUCCESS] Supplementary_Information.tex updated with Section S6!")
