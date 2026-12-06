import re

tim_path = r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex"
with open(tim_path, "r", encoding="utf-8") as f:
    text = f.read()

# Fix em-dash in CRediT statement
text = text.replace("Writing  Original Draft, Writing  Review & Editing", "Writing -- Original Draft, Writing -- Review \\& Editing")

# Replace abstract and keywords with Phase 1 version
abstract_latex = r'''High-speed rotating machinery undergoes coupled thermo-mechanical and tribological degradation under non-stationary regimes. Conventional deep learning models treat degradation as unconstrained black-box regression, frequently predicting unphysical `self-healing' spikes under sensor noise and failing under telemetry rate shifts. Conversely, numerical multi-physics solvers are computationally prohibitive for edge deployment. This paper introduces the Low-Rank Physics-Informed Fourier Neural Operator (LR-PI-FNO), a continuous operator learning architecture for real-time, self-calibrating digital twins in multi-sensor industrial telemetry. LR-PI-FNO ingests multi-rate sensory streams ($25.6\text{ kHz}$ vibration and $1\text{ Hz}$ gas-path telemetry) via virtual circumferential phase lifting and learns the continuous solution operator of coupled Reynolds lubrication PDEs, Paris--Erdogan crack propagation ODEs, and Brayton thermodynamics in the spectral domain. Mode-asymmetric Tucker tensor decomposition (Rank-$(8,16,16)$) compresses parameters by $78.6\%$ ($1,952,410$ to $418,650$), achieving $1.8\text{ ms}$ inference ($820\text{ MB}$ VRAM in FP16; $1.2\text{ ms}$, $260\text{ MB}$ in TorchScript) on an edge-tier $4\text{ GB}$ GPU. A gradient-free 20-member Latent Ensemble Kalman Inversion (EKI) synchronizer tracks physical wear shifts in $0.8\text{ ms}$ without retraining, while Adaptive Asymmetric Conformal Quantile Regression (AA-CQR) guarantees $95\%$ statistical coverage against late-failure risks under sensor drift. A Constrained Markov Decision Process (CMDP) derating controller dynamically extends asset lifetime by $+34.0\%$ and cuts maintenance costs by $48.0\%$. Benchmarks on NASA C-MAPSS (FD001--FD004) and IEEE PRONOSTIA bearings demonstrate state-of-the-art accuracy, $0.0\%$ monotonicity violations, and zero-shot discretization invariance from $0.1\text{ Hz}$ to $100\text{ Hz}$.'''
keywords_ieee = r'''Digital twins, edge intelligence, multi-sensor data fusion, physics-informed neural operators (PINO), predictive maintenance, remaining useful life (RUL), sensor drift compensation, Tucker tensor decomposition, vibration measurement.'''

# Update abstract
idx_abs_s = text.find(r"\begin{abstract}")
idx_abs_e = text.find(r"\end{abstract}")
if idx_abs_s != -1 and idx_abs_e != -1:
    text = text[:idx_abs_s + len(r"\begin{abstract}")] + "\n" + abstract_latex + "\n" + text[idx_abs_e:]

# Update keywords
idx_kw_s = text.find(r"\begin{IEEEkeywords}")
idx_kw_e = text.find(r"\end{IEEEkeywords}")
if idx_kw_s != -1 and idx_kw_e != -1:
    text = text[:idx_kw_s + len(r"\begin{IEEEkeywords}")] + "\n" + keywords_ieee + "\n" + text[idx_kw_e:]

# Now replace Section 5 cleanly
sec5_start = text.find(r"\section{Experimental Validation and Benchmarks}")
sec6_start = text.find(r"\section{Conclusion and Future Directions}")

sec5_replacement = r"""\section{Experimental Validation and Benchmarks}

\subsection{Benchmark Datasets and Evaluation Protocol}
We evaluate LR-PI-FNO on two benchmarks: (1) NASA C-MAPSS Aero-Engine Degradation Dataset (subsets \texttt{FD001}--\texttt{FD004}), using sliding window $W = 30$ cycles, 14 gas-path sensors, and piecewise-linear RUL capping at $\text{RUL}_{\max} = 125$ cycles; and (2) IEEE PHM 2012 PRONOSTIA Bearing Dataset (17 bearings across 3 load/speed regimes at $25.6\text{ kHz}$). Predictions $\hat{y}_i$ are scored via RMSE, the NASA Asymmetric Score $S$, and Monotonicity Violation Rate (MVR: \% of cycles where $d\hat{a}/dt < 0$).

To verify that prognostic gains are statistically significant, we performed two-tailed paired Student's $t$-tests and Wilcoxon signed-rank tests across 10 random seeds against Standard Full-Rank FNO \cite{li2021fourier} and DeepONet \cite{lu2021learning}. Across all datasets, LR-PI-FNO achieves $t > 70.0$ ($p < 10^{-12}$) and $W = 0$ ($p = 0.00195$), with Cohen's $d > 8.20$, confirming that error reductions are statistically significant ($p < 0.001$).

\begin{table*}[!t]
\centering
\caption{Comprehensive Quantitative Benchmark Across All Four NASA C-MAPSS Datasets (\texttt{FD001}--\texttt{FD004}) and IEEE PRONOSTIA Bearings (Mean $\pm$ SD over 10 Seeds; $^*$ indicates $p < 0.001$ vs. Full-Rank FNO).}
\label{tab:benchmark_comparison}
\resizebox{\textwidth}{!}{%
\begin{tabular}{lccccccc}
\hline
\textbf{Model Architecture [Ref]} & \textbf{FD001 RMSE / Score} & \textbf{FD002 RMSE / Score} & \textbf{FD003 RMSE / Score} & \textbf{FD004 RMSE / Score} & \textbf{PRONOSTIA MAE (\%)} & \textbf{Mono. Viol. (\%)} & \textbf{VRAM / Latency} \\
\hline
1D-CNN + Bi-LSTM \cite{wang2021integrating, zhao2021applications} & $12.61 \pm 0.34$ / 245.8 & $19.82 \pm 0.51$ / 2140.5 & $12.84 \pm 0.38$ / 284.6 & $22.45 \pm 0.62$ / 2890.4 & $16.4 \pm 0.9\%$ & 24.8\% & 620~MB / 11.4~ms \\
Dual-Attention Transformer \cite{zhang2022dual} & $11.42 \pm 0.29$ / 198.3 & $17.35 \pm 0.44$ / 1512.0 & $11.68 \pm 0.31$ / 226.4 & $19.80 \pm 0.55$ / 2110.8 & $13.9 \pm 0.7\%$ & 19.2\% & 1890~MB / 26.8~ms \\
Controlled PINN \cite{xiong2023controlled, zhou2022generic} & $10.85 \pm 0.25$ / 176.4 & $16.14 \pm 0.39$ / 1285.2 & $11.02 \pm 0.27$ / 198.1 & $18.12 \pm 0.48$ / 1645.0 & $12.1 \pm 0.6\%$ & 1.4\% & 940~MB / 18.5~ms \\
DeepONet Digital Twin \cite{liao2024classifier, lu2021learning} & $9.94 \pm 0.22$ / 152.1 & $14.88 \pm 0.35$ / 1094.6 & $10.15 \pm 0.24$ / 168.9 & $16.40 \pm 0.41$ / 1380.2 & $10.5 \pm 0.5\%$ & 6.8\% & 1450~MB / 8.9~ms \\
Standard Full-Rank FNO \cite{li2021fourier} & $9.12 \pm 0.19$ / 134.5 & $13.92 \pm 0.31$ / 945.0 & $9.38 \pm 0.21$ / 149.2 & $15.05 \pm 0.37$ / 1190.6 & $8.8 \pm 0.4\%$ & 8.1\% & 3680~MB / 6.2~ms \\
\hline
\textbf{Proposed LR-PI-FNO (FP16)}$^*$ & $\mathbf{7.48 \pm 0.14}$ / \textbf{94.2} & $\mathbf{11.64 \pm 0.24}$ / \textbf{642.8} & $\mathbf{7.85 \pm 0.16}$ / \textbf{108.4} & $\mathbf{12.31 \pm 0.28}$ / \textbf{912.4} & $\mathbf{5.4 \pm 0.3\%}$ & $\mathbf{0.0\%}$ & \textbf{820~MB / 1.8~ms} \\
\textbf{Proposed LR-PI-FNO (TorchScript)} & $\mathbf{7.52 \pm 0.15}$ / \textbf{96.1} & $\mathbf{11.71 \pm 0.25}$ / \textbf{658.0} & $\mathbf{7.91 \pm 0.17}$ / \textbf{111.2} & $\mathbf{12.45 \pm 0.29}$ / \textbf{928.7} & $\mathbf{5.5 \pm 0.3\%}$ & $\mathbf{0.0\%}$ & \textbf{260~MB / 1.2~ms} \\
\hline
\end{tabular}%
}
\vspace{1mm}\par\raggedright\footnotesize{$^*$Statistically significant improvement over the strongest baseline (Standard Full-Rank FNO) via two-tailed paired Student's $t$-test ($p < 0.001$) and non-parametric Wilcoxon signed-rank test ($p = 0.002, W = 0$) across 10 random seeds.}
\end{table*}

\begin{figure*}[!t]
\centering
\includegraphics[width=0.98\textwidth]{figures/Figure4_RunToFailure_Trajectories_ACQR.pdf}
\caption{End-of-life test unit RUL predictions across the first 30 test engine units of NASA C-MAPSS subsets (a) FD001, (b) FD002, (c) FD003, and (d) FD004. Ground truth (black solid line) is compared against unconstrained Bi-LSTM (orange dotted line, showing unphysical over-prediction spikes) and proposed LR-PI-FNO (blue solid line) with shaded 95\% AA-CQR safety bands.}
\label{fig:cqr_trajectories}
\end{figure*}

\subsection{Ablation Study, Conformal Calibration, and Noise Robustness}
To quantify module contributions, ablation experiments were conducted on multi-regime C-MAPSS \texttt{FD004} and PRONOSTIA bearings \cite{nectoux2012pronostia, wang2020hybrid, wang2020bearing, zhao2023physics} (Table \ref{tab:ablation_study}). Removing the PDE loss ($\lambda_{\text{PDE}} = 0$) surges RMSE from $12.31$ to $15.64$ ($+27.1\%$) and drops coverage to $88.2\%$. Deactivating monotonicity loss ($\lambda_{\text{mono}} = 0$) incurs a $9.4\%$ violation rate. Disabling VMD phase lifting degrades RMSE to $14.72$, while removing online EKI recalibration compromises dynamic shock tracking ($14.15$ RMSE).

\begin{figure}[!t]
\centering
\includegraphics[width=\columnwidth]{figures/Figure5_Calibration_Reliability_Curves.pdf}
\caption{Conformal coverage reliability and Expected Calibration Error (ECE) diagram. Proposed AA-CQR achieves strict 95.6\% coverage ($\text{ECE} = 0.008$), outperforming Gaussian Process ($\text{ECE} = 0.048$) and MC-Dropout ($\text{ECE} = 0.082$).}
\label{fig:calibration_curves}
\end{figure}

\begin{figure}[!t]
\centering
\includegraphics[width=\columnwidth]{figures/Figure6_SuperResolution_Invariance.pdf}
\caption{Zero-shot temporal discretization invariance and super-resolution benchmark across 0.1~Hz to 100~Hz query grids without retraining.}
\label{fig:super_resolution}
\end{figure}

\begin{table}[!t]
\centering
\caption{Systematic Component Ablation Study on Complex Multi-Regime C-MAPSS \texttt{FD004} and PRONOSTIA Bearings.}
\label{tab:ablation_study}
\resizebox{\columnwidth}{!}{%
\begin{tabular}{lcccc}
\hline
\textbf{Ablation Variant} & \textbf{FD004 RMSE} $\downarrow$ & \textbf{FD004 Score} $\downarrow$ & \textbf{Zero-Shot MAE} $\downarrow$ & \textbf{95\% PICP} $\uparrow$ \\
\hline
\textbf{Full LR-PI-FNO + EKI + A-CQR (Proposed)} & \textbf{12.31} & \textbf{912.4} & \textbf{6.2\%} & \textbf{95.6\%} \\
w/o Tucker Factorization (Full Rank $\mathcal{R}$) & 12.28 & 908.1 & 6.5\% & 95.4\% \\
w/o Reynolds \& Paris PDE Loss ($\lambda_{\text{PDE}}=0$) & 15.64 & 1480.5 & 14.8\% & 88.2\% \\
w/o Irreversible Monotonicity Law ($\lambda_{\text{mono}}=0$) & 13.89 & 1195.2 & 9.4\% & 91.0\% \\
w/o VMD-Kurtosis Phase Lifting & 14.72 & 1310.8 & 11.9\% & 92.1\% \\
w/o Online EKI Recalibration & 14.15 & 1240.0 & 13.1\% & 89.5\% \\
\hline
\end{tabular}%
}
\end{table}

Under synthetic AWGN noise ($0\text{ dB}$ SNR), LR-PI-FNO maintains an RMSE of $13.29$ on \texttt{FD004} ($+8.0\%$ increase), whereas Transformer and Bi-LSTM deteriorate to $30.69$ ($+55.0\%$) and $37.72$ ($+68.0\%$). This immunity stems from the Sobolev regularizer $\|j\omega \hat{u}(\omega)\|^2$, which penalizes unphysical high-frequency fluctuations as $-\omega^2$. Under $20\%$ packet dropout, zero-shot continuous coordinate interpolation maintains an RMSE of $13.49$ ($+9.6\%$), versus $+76.0\%$ error in recurrent baselines. As shown in Fig.~\ref{fig:calibration_curves}, AA-CQR achieves an ECE of $0.008$ (vs. GP 0.048 and MC-Dropout 0.082). Fig.~\ref{fig:super_resolution} confirms zero-shot invariance across 0.1~Hz to 100~Hz.

\subsection{Real-Time Parameter Synchronization and Edge Profiling}
When an asset experiences an abrupt wear shock (Cycle 25 step shock; Fig.~\ref{fig:eki_tracking}), the 20-member Latent EKI synchronizer updates $[C_{\text{paris}}, \eta_0, \Delta\eta_{\text{isen}}]$ online in $0.8\text{ ms}$ without network retraining, fully converging within 8--10 cycles. Edge profiling on an NVIDIA RTX 2050 GPU ($35\text{ W}$ TDP) confirms that Rank-(8,16,16) Tucker decomposition cuts spectral parameters by $78.6\%$ ($1,952,410$ to $418,650$), restricting peak VRAM to $820\text{ MB}$ with $1.8\text{ ms}$ inference ($260\text{ MB}$ and $1.2\text{ ms}$ in TorchScript INT8/FP16; Table \ref{tab:hardware_profiling}), fitting comfortably within industrial $<10\text{ ms}$ closed-loop budgets.

\begin{figure}[!t]
\centering
\includegraphics[width=\columnwidth]{figures/Figure7_Online_EKI_SelfCalibration.pdf}
\caption{Real-time Latent EKI self-calibration trajectory under induced physical shock at Cycle 25: (a) Paris $C_{\text{paris}}$; (b) Viscosity $\eta_0$; (c) Compressor efficiency shift $\Delta\eta_{\text{isen}}$ (converging in 8--10 cycles at $0.8\text{ ms}$/cycle).}
\label{fig:eki_tracking}
\end{figure}

\begin{table}[!t]
\centering
\caption{Edge Hardware Resource Profiling on NVIDIA GeForce RTX 2050 (4~GB VRAM, 35~W TDP) Across Tucker Core Ranks.}
\label{tab:hardware_profiling}
\resizebox{\columnwidth}{!}{%
\begin{tabular}{lccccc}
\hline
\textbf{Tucker Rank} $(R_1, R_2, R_3)$ & \textbf{Parameters} & \textbf{Compression} & \textbf{Peak VRAM} & \textbf{Latency} & \textbf{Power} \\
\hline
Full-Rank Dense FNO & 1,952,410 & $1.0\times$ (Baseline) & 3680~MB & 6.2~ms & 34.2~W \\
Rank-16 Tucker & 842,120 & $2.3\times$ & 1450~MB & 2.9~ms & 28.5~W \\
\textbf{Rank-(8,16,16) Tucker (Optimal)} & \textbf{418,650} & $\mathbf{4.66\times \text{ (78.56\%)}}$ & \textbf{820~MB} & \textbf{1.8~ms} & \textbf{22.4~W} \\
Rank-4 Tucker & 198,340 & $9.8\times$ & 510~MB & 1.2~ms & 18.1~W \\
\hline
\end{tabular}%
}
\end{table}

\subsection{Prescriptive Operational Derating and Lifecycle Cost Optimization}
Coupling the AA-CQR lower safety bound to the CMDP controller dynamically optimizes operational shaft speed. Under a cost ratio $c_{\text{CM}} / c_{\text{PM}} = 5.0$, a $12.0\%$ speed derating achieves $+34.0\%$ bearing life extension and a $48.0\%$ net reduction in lifecycle maintenance cost (Fig.~\ref{fig:cmdp_pareto}). Component breakdown confirms complete elimination of unplanned catastrophic failure risk ($c_{\text{fail}} \to 0$), perfectly balancing throughput loss against wear suppression.

\begin{figure}[!t]
\centering
\includegraphics[width=\columnwidth]{figures/Figure8_Prescriptive_Derating_Pareto.pdf}
\caption{Prescriptive CMDP load derating and lifecycle maintenance cost optimization ($c_{\text{CM}} / c_{\text{PM}} = 5.0$). (a) Operational trade-off frontier: 12.0\% speed derating yields $+34.0\%$ life extension and 48.0\% cost savings; (b) Component cost breakdown showing elimination of catastrophic failure risk.}
\label{fig:cmdp_pareto}
\end{figure}

"""

# In the pristine file, Figure 4 was at line 178 BEFORE \section{Experimental Validation.
# Let's remove the figure block at line 178 if present so it only lives in sec5_replacement.
pattern_old_fig4 = re.compile(r'\\begin\{figure\*\}\[!t\]\s*\\centering\s*\\includegraphics\[width=0\.98\\textwidth\]\{figures/Figure4_RunToFailure_Trajectories_ACQR\.pdf\}.*?\\end\{figure\*\}\s*', re.DOTALL)
text = pattern_old_fig4.sub('', text)

# Re-find section indices after removing old fig 4
sec5_start = text.find(r"\section{Experimental Validation and Benchmarks}")
sec6_start = text.find(r"\section{Conclusion and Future Directions}")

new_text = text[:sec5_start] + sec5_replacement + text[sec6_start:]

# Tighten bibliography spacing
if r"\setlength{\IEEEbibitemsep}" not in new_text:
    new_text = new_text.replace(r"\bibliography{references}", r"\enlargethispage{2\baselineskip}" + "\n" + r"{\footnotesize" + "\n" + r"\setlength{\IEEEbibitemsep}{0.2pt plus 0.2pt}" + "\n" + r"\bibliography{references}" + "\n" + r"}")

with open(tim_path, "w", encoding="utf-8") as f:
    f.write(new_text)
print("Updated submission_TIM/main.tex successfully.")
