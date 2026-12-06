with open(r'E:\Phara+dosage+loop\research3\manuscript\Supplementary_Information.tex', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix Table 1:
old_t1 = r"""\begin{table}[h]
\centering
\caption{Complete Training and Structural Hyperparameter Configuration.}
\label{tab:hyperparameters}
\begin{tabularx}{\textwidth}{llX}"""

new_t1 = r"""\begin{table}[t]
\centering
\small
\caption{Complete Training and Structural Hyperparameter Configuration.}
\label{tab:hyperparameters}
\begin{tabularx}{\textwidth}{lp{4.2cm}X}"""

text = text.replace(old_t1, new_t1)

# Fix Table 2:
old_t2 = r"""\begin{table}[h]
\centering
\caption{Comprehensive NASA C-MAPSS Sensor Telemetry Description and Channel Selection.}
\label{tab:cmapss_sensors}
\begin{tabularx}{\textwidth}{cclccX}"""

new_t2 = r"""\begin{table}[p]
\centering
\footnotesize
\caption{Comprehensive NASA C-MAPSS Sensor Telemetry Description and Channel Selection.}
\label{tab:cmapss_sensors}
\begin{tabularx}{\textwidth}{cclccX}"""

text = text.replace(old_t2, new_t2)

# Fix Table 3:
old_t3 = r"""\begin{table}[h]
\centering
\caption{Operational Regimes and Fault Injection Profile Across NASA C-MAPSS Datasets.}
\label{tab:cmapss_datasets}
\begin{tabularx}{\textwidth}{lccccX}
\toprule
\textbf{Dataset} & \textbf{Train Units} & \textbf{Test Units} & \textbf{Operating Conditions} & \textbf{Fault Modes} & \textbf{Benchmark Challenge} \\
\midrule
\texttt{FD001} & 100 & 100 & 1 (Sea level) & 1 (HPC degradation) & Baseline single-regime degradation \\
\texttt{FD002} & 260 & 259 & 6 (Alt: 0--42k ft, Mach: 0--0.84) & 1 (HPC degradation) & Severe multi-regime operating shifts \\
\texttt{FD003} & 100 & 100 & 1 (Sea level) & 2 (HPC + Fan degradation) & Multi-fault failure mode ambiguity \\
\texttt{FD004} & 249 & 248 & 6 (Full flight envelope) & 2 (HPC + Fan degradation) & Combined multi-regime multi-fault complexity \\
\bottomrule
\end{tabularx}
\end{table}"""

new_t3 = r"""\begin{table}[t]
\centering
\small
\caption{Operational Regimes and Fault Injection Profile Across NASA C-MAPSS Datasets.}
\label{tab:cmapss_datasets}
\begin{tabularx}{\textwidth}{lccp{3.2cm}p{2.8cm}X}
\toprule
\textbf{Dataset} & \textbf{Train} & \textbf{Test} & \textbf{Operating Conditions} & \textbf{Fault Modes} & \textbf{Benchmark Challenge} \\
\midrule
\texttt{FD001} & 100 & 100 & 1 (Sea level) & 1 (HPC degradation) & Baseline single-regime degradation \\
\texttt{FD002} & 260 & 259 & 6 (Alt: 0--42k ft, Mach: 0--0.84) & 1 (HPC degradation) & Severe multi-regime operating shifts \\
\texttt{FD003} & 100 & 100 & 1 (Sea level) & 2 (HPC + Fan degradation) & Multi-fault failure mode ambiguity \\
\texttt{FD004} & 249 & 248 & 6 (Full flight envelope) & 2 (HPC + Fan degradation) & Combined multi-regime complexity \\
\bottomrule
\end{tabularx}
\end{table}"""

text = text.replace(old_t3, new_t3)

# Fix Table 4:
old_t4 = r"""\begin{table}[h]
\centering
\caption{IEEE PHM 2012 PRONOSTIA Operating Regimes and Test Bearing Matrix.}
\label{tab:pronostia_profile}
\begin{tabularx}{\textwidth}{lcccl}
\toprule
\textbf{Regime} & \textbf{Radial Load ($F$)} & \textbf{Shaft Speed ($N$)} & \textbf{Bearings Included} & \textbf{Sensors \& Sampling} \\
\midrule
\textbf{Condition 1} & 4,000 N & 1,800 rpm & Bearings 1\_1 to 1\_7 (7 units) & DYTRAN 3035B Horiz. \& Vert. Accelerometers; \\
\textbf{Condition 2} & 4,200 N & 1,650 rpm & Bearings 2\_1 to 2\_7 (7 units) & Sampling: $25.6\text{ kHz}$ for $0.1\text{ s}$ every $10\text{ s}$; \\
\textbf{Condition 3} & 5,000 N & 1,500 rpm & Bearings 3\_1 to 3\_3 (3 units) & Temperature RTD sensor ($10\text{ Hz}$). \\
\bottomrule
\end{tabularx}
\end{table}"""

new_t4 = r"""\begin{table}[t]
\centering
\small
\caption{IEEE PHM 2012 PRONOSTIA Operating Regimes and Test Bearing Matrix.}
\label{tab:pronostia_profile}
\begin{tabularx}{\textwidth}{p{2.2cm}ccp{3.5cm}X}
\toprule
\textbf{Regime} & \textbf{Radial Load} & \textbf{Shaft Speed} & \textbf{Bearings Included} & \textbf{Sensors \& Telemetry} \\
\midrule
\textbf{Condition 1} & 4,000 N & 1,800 rpm & Bearings 1\_1 to 1\_7 (7 units) & \multirow{3}{=}{DYTRAN 3035B Horiz. \& Vert. Accelerometers ($25.6\text{ kHz}$ for $0.1\text{ s}$ every $10\text{ s}$); Temperature RTD sensor ($10\text{ Hz}$).} \\
\textbf{Condition 2} & 4,200 N & 1,650 rpm & Bearings 2\_1 to 2\_7 (7 units) & \\
\textbf{Condition 3} & 5,000 N & 1,500 rpm & Bearings 3\_1 to 3\_3 (3 units) & \\
\bottomrule
\end{tabularx}
\end{table}"""

text = text.replace(old_t4, new_t4)

with open(r'E:\Phara+dosage+loop\research3\manuscript\Supplementary_Information.tex', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated table definitions in Supplementary_Information.tex')
