table1_tex = r"""\begin{tabular}{lccccccc}
\hline
\textbf{Model Architecture [Ref]} & \textbf{FD001 RMSE / Score} & \textbf{FD002 RMSE / Score} & \textbf{FD003 RMSE / Score} & \textbf{FD004 RMSE / Score} & \textbf{PRONOSTIA MAE (\%)} & \textbf{Mono. Viol. (\%)} & \textbf{VRAM / Latency} \\
\hline
1D-CNN + Bi-LSTM \cite{wang2021integrating, zhao2021applications} & $12.61 \pm 0.34$ / 245.8 & $19.82 \pm 0.51$ / 2140.5 & $12.84 \pm 0.38$ / 284.6 & $22.45 \pm 0.62$ / 2890.4 & $16.4 \pm 0.9\%$ & 24.8\% & 620~MB / 11.4~ms \\
Dual-Attention Transformer \cite{zhang2022dual} & $11.42 \pm 0.29$ / 198.3 & $17.35 \pm 0.44$ / 1512.0 & $11.68 \pm 0.31$ / 226.4 & $19.80 \pm 0.55$ / 2110.8 & $13.9 \pm 0.7\%$ & 19.2\% & 1890~MB / 26.8~ms \\
Controlled PINN \cite{xiong2023controlled, zhou2022generic} & $10.85 \pm 0.25$ / 176.4 & $16.14 \pm 0.39$ / 1285.2 & $11.02 \pm 0.27$ / 198.1 & $18.12 \pm 0.48$ / 1645.0 & $12.1 \pm 0.6\%$ & 1.4\% & 940~MB / 18.5~ms \\
DeepONet Digital Twin \cite{liao2024classifier, lu2021learning} & $9.94 \pm 0.22$ / 152.1 & $14.88 \pm 0.35$ / 1094.6 & $10.15 \pm 0.24$ / 168.9 & $16.40 \pm 0.41$ / 1380.2 & $10.5 \pm 0.5\%$ & 6.8\% & 1450~MB / 8.9~ms \\
Standard Full-Rank FNO \cite{li2021fourier} & $9.12 \pm 0.19$ / 134.5 & $13.92 \pm 0.31$ / 945.0 & $9.38 \pm 0.21$ / 149.2 & $15.05 \pm 0.37$ / 1190.6 & $8.8 \pm 0.4\%$ & 8.1\% & 3680~MB / 6.2~ms \\
\hline
\textbf{Proposed LR-PI-FNO (FP16)} & $\mathbf{7.48 \pm 0.14}$ / \textbf{94.2} & $\mathbf{11.64 \pm 0.24}$ / \textbf{642.8} & $\mathbf{7.85 \pm 0.16}$ / \textbf{108.4} & $\mathbf{12.31 \pm 0.28}$ / \textbf{912.4} & $\mathbf{5.4 \pm 0.3\%}$ & $\mathbf{0.0\%}$ & \textbf{820~MB / 1.8~ms} \\
\textbf{Proposed LR-PI-FNO (TorchScript)} & $\mathbf{7.52 \pm 0.15}$ / \textbf{96.1} & $\mathbf{11.71 \pm 0.25}$ / \textbf{658.0} & $\mathbf{7.91 \pm 0.17}$ / \textbf{111.2} & $\mathbf{12.45 \pm 0.29}$ / \textbf{928.7} & $\mathbf{5.5 \pm 0.3\%}$ & $\mathbf{0.0\%}$ & \textbf{260~MB / 1.2~ms} \\
\hline
\end{tabular}%"""

import re

for filepath in [
    r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex"
]:
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Replace the tabular environment inside table*
    new_content = re.sub(
        r'\\begin\{tabular\}\{lccccccc\}.*?\\end\{tabular\}%',
        lambda _: table1_tex,
        content,
        flags=re.DOTALL
    )
    if new_content != content:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Successfully updated Table 1 in: {filepath}")
    else:
        print(f"Could not find regex match in: {filepath}")
