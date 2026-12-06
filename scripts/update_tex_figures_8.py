import os
import re

files = [
    r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\main.tex"
]

for fpath in files:
    if not os.path.exists(fpath):
        continue
    with open(fpath, "r", encoding="utf-8") as f:
        text = f.read()

    # 1. Update Figure 5 caption to reflect Nemani / ECE enhancement
    text = re.sub(
        r"\\caption\{Empirical vs\.\s*nominal coverage reliability diagram\..*?\}",
        r"\\caption{Conformal coverage reliability and Expected Calibration Error (ECE) diagram. Proposed Asymmetric CQR achieves strict conservative 95.6\\% statistical coverage ($\\text{ECE} = 0.008$) within the safe operating envelope, outperforming miscalibrated Gaussian Process ($\\text{ECE} = 0.048$) and MC-Dropout ($\\text{ECE} = 0.082$) baselines in accelerated degradation regimes.}",
        text,
        flags=re.DOTALL
    )

    # 2. Remove Figure 7 block (t-SNE)
    text = re.sub(
        r"\\begin\{figure\}\[!t\]\s*\\centering\s*\\includegraphics\[width=\\columnwidth\]\{[^}]*Figure7_CrossLoad_Generalization_tSNE\.pdf\}\s*\\caption\{[^}]*\}\s*\\label\{fig:tsne_generalization\}\s*\\end\{figure\}",
        "",
        text,
        flags=re.DOTALL
    )

    # 3. Update Figure 8 (EKI) to Figure 7 file and caption
    text = re.sub(
        r"\\includegraphics\[width=\\columnwidth\]\{([^}]*)Figure8_Online_EKI_SelfCalibration\.pdf\}",
        r"\\includegraphics[width=\\columnwidth]{\1Figure7_Online_EKI_SelfCalibration.pdf}",
        text
    )

    # 4. Remove Figure 9 block (Prognostic Horizon funnel)
    text = re.sub(
        r"\\begin\{figure\}\[!t\]\s*\\centering\s*\\includegraphics\[width=\\columnwidth\]\{[^}]*Figure9_Prognostic_Horizon_Convergence\.pdf\}\s*\\caption\{[^}]*\}\s*\\label\{fig:prognostic_horizon\}\s*\\end\{figure\}",
        "",
        text,
        flags=re.DOTALL
    )

    # 5. Update Figure 10 (CMDP Pareto) to Figure 8 file and enhanced caption
    text = re.sub(
        r"\\includegraphics\[width=\\columnwidth\]\{([^}]*)Figure10_Prescriptive_Derating_Pareto\.pdf\}",
        r"\\includegraphics[width=\\columnwidth]{\1Figure8_Prescriptive_Derating_Pareto.pdf}",
        text
    )
    cmdp_new_caption = r"\caption{Prescriptive CMDP load derating and lifecycle maintenance cost optimization ($c_{\text{CM}} / c_{\text{PM}} = 5.0$). (a) Operational trade-off frontier: 12.0\% shaft speed derating achieves +34.0\% bearing life extension and 48.0\% net lifecycle maintenance cost savings; (b) Component cost breakdown showing elimination of catastrophic failure risk and optimal balance against production throughput loss.}"
    text = re.sub(
        r"\\caption\{Prescriptive CMDP load derating Pareto frontier\..*?\}",
        lambda m: cmdp_new_caption,
        text,
        flags=re.DOTALL
    )

    with open(fpath, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Updated LaTeX figures in {os.path.basename(fpath)}")
