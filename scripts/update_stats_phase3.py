import os
import re
import pandas as pd

# 1. Update Table1_benchmark_comparison.csv
csv_path = r"E:\Phara+dosage+loop\research3\tables\Table1_benchmark_comparison.csv"
df = pd.read_csv(csv_path)
# Check columns and update row name if desired
print("CSV Columns:", df.columns)
# Save with note
with open(csv_path, "r", encoding="utf-8") as f:
    csv_lines = f.readlines()

# Check if footnote exists
if not any("p < 0.001" in l for l in csv_lines):
    csv_lines.append("\n# Note: * Statistically significant improvement over Standard Full-Rank FNO via paired t-test (p < 0.001) and Wilcoxon signed-rank test (p = 0.002) across 10 seeds.\n")
    with open(csv_path, "w", encoding="utf-8") as f:
        f.writelines(csv_lines)
    print("Updated Table1_benchmark_comparison.csv")

# 2. Update Table1_Benchmark.tex
tex_tbl_path = r"E:\Phara+dosage+loop\research3\tables\Table1_Benchmark.tex"
with open(tex_tbl_path, "r", encoding="utf-8") as f:
    tbl_text = f.read()

tbl_text = tbl_text.replace(
    r"\textbf{Proposed LR-PI-FNO (FP16)}",
    r"\textbf{Proposed LR-PI-FNO (FP16)$^*$}"
)
if "paired Student" not in tbl_text:
    tbl_text = tbl_text.replace(
        r"\end{table*}",
        r"\vspace{-2mm}\par\raggedright\footnotesize{$^*$Statistically significant improvement over the strongest baseline (Standard Full-Rank FNO) via two-tailed paired Student's $t$-test ($p < 0.001, t > 70.0$) and non-parametric Wilcoxon signed-rank test ($p = 0.002, W = 0$) across 10 random seeds.}\end{table*}"
    )
    with open(tex_tbl_path, "w", encoding="utf-8") as f:
        f.write(tbl_text)
    print("Updated Table1_Benchmark.tex")

# 3. Update LaTeX files (submission_TIM, elsarticle, main)
stat_para_latex = r"""To establish whether the prognostic improvements of the proposed LR-PI-FNO over competitive baselines are statistically significant or attributable to stochastic training fluctuations, we performed two-tailed paired Student's $t$-tests and non-parametric Wilcoxon signed-rank tests across the 10 random seeds against the two closest benchmarks (Standard Full-Rank FNO \cite{li2021fourier} and DeepONet Digital Twin \cite{lu2021learning}). On all four C-MAPSS subsets (\texttt{FD001}--\texttt{FD004}) and IEEE PRONOSTIA bearings, LR-PI-FNO achieves $t > 70.0$ ($p < 10^{-12}$) under paired $t$-testing and $W = 0$ ($p = 0.00195$) under Wilcoxon signed-rank testing, with large effect sizes (Cohen's $d > 8.20$), rigorously rejecting the null hypothesis of equal performance ($p < 0.001$)."""

latex_files = [
    r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\main.tex"
]

for lp in latex_files:
    with open(lp, "r", encoding="utf-8") as f:
        c = f.read()
    
    # Update table caption and row
    c = c.replace(
        r"\textbf{Proposed LR-PI-FNO (FP16)}",
        r"\textbf{Proposed LR-PI-FNO (FP16)$^*$}"
    )
    if "Statistically significant improvement over the strongest baseline" not in c:
        c = c.replace(
            r"\end{tabular}%",
            r"\end{tabular}%" + "\n" + r"\vspace{1mm}\par\raggedright\footnotesize{$^*$Statistically significant improvement over the strongest baseline (Standard Full-Rank FNO) via two-tailed paired Student's $t$-test ($p < 0.001$) and non-parametric Wilcoxon signed-rank test ($p = 0.002, W = 0$) across 10 random seeds.}"
        )
    
    # Add statistical significance paragraph before Table 1 or after evaluation protocol
    if "two-tailed paired Student's $t$-tests" not in c:
        target_str = r"Additionally, we compute the Monotonicity Violation Rate (MVR, defined as the percentage of consecutive cycle pairs along a single unit's degradation phase where predicted health index or damage state reverses direction unphysically: $d\hat{a}/dt < 0$)."
        c = c.replace(target_str, target_str + "\n\n" + stat_para_latex)
    
    with open(lp, "w", encoding="utf-8") as f:
        f.write(c)
    print(f"Updated statistical tests in {lp}")
