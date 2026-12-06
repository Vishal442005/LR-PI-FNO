import os
import shutil

script_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py"
backup_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py.bak"

with open(backup_path, "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()

new_lines = []

# 1. Lines 0 to 732 (indices 0 to 732): Section 1 to end of Eq (10-11)
new_lines.extend(lines[:732])

# 2. Section 4.1 paragraph with forward reference to Figure 7
new_sec41_para = '''    add_paragraph_with_math(
        doc,
        "where $\\\\mathcal{M}(\\\\theta_t^{(j)}) : \\\\mathbb{R}^3 \\\\to \\\\mathbb{R}^{d_{\\\\text{obs}}}$ is the forward observation operator formed by "
        "conditioning the projection head $\\\\mathcal{Q}$ on $\\\\theta_t^{(j)}$ via Feature-wise Linear Modulation (FiLM) to predict observable diagnostic "
        "features $y_{t+1} = [A_{\\\\text{BPFO}}(t+1), T_{\\\\text{bearing}}(t+1), P_{30}(t+1)/P_{24}(t+1), T_{30}(t+1)/T_{24}(t+1)]^T$, "
        "and $C_{\\\\theta y}^t, C_{yy}^t$ are empirical ensemble covariance matrices across $J = 20$ particles. "
        "The dynamic parameter tracking capability of Latent EKI under induced physical shocks is evaluated empirically in Section 5.3 (Figure 7)."
    )
'''
new_lines.append(new_sec41_para)

# 3. Section 4.2 heading and text with forward reference to Figure 5
new_sec42 = '''
    add_heading_styled(doc, "4.2 Adaptive Asymmetric Conformal Quantile Regression (AA-CQR)", level=2)
    add_paragraph_with_math(
        doc,
        r"To guarantee finite-sample coverage under non-stationary, non-exchangeable degradation drift while heavily penalizing hazardous late failure "
        r"over-predictions ($\\\\beta_{\\\\text{late}} = 1.0, \\\\beta_{\\\\text{early}} = 2.5$), we weight calibration residuals $E_i$ with exponential temporal "
        r"decay weights $w_i \\\\propto \\\\gamma_{\\\\text{cal}}^{T_{\\\\text{cal}} - t_i}$ ($\\\\gamma_{\\\\text{cal}} = 0.98$). Following non-exchangeable conformal "
        r"theory [24], this bounds miscoverage by $\\\\mathbb{P}(y \\\\notin \\\\mathcal{C}_{1-\\\\alpha}(x)) \\\\le \\\\alpha + \\\\sum_i w_i d_{\\\\text{TV}}(Z_i, Z_{\\\\text{test}})$, "
        r"where the total-variation drift term $\\\\sum_i w_i d_{\\\\text{TV}}$ is suppressed online by Latent EKI parameter synchronization (Section 4.1), "
        r"maintaining empirical coverage $\\\\ge 95.0\\\\%$ across accelerated wear regimes (evaluated empirically in Section 5.2, Figure 5):"
    )
    
    # Equation (12) in Native Word Math
    add_equation_block_omml(
        doc,
        r"E_i = \\\\max\\\\left( \\\\frac{q_{\\\\alpha/2}(x_i) - y_i}{\\\\beta_{\\\\text{early}}}, \\\\frac{y_i - q_{1-\\\\alpha/2}(x_i)}{\\\\beta_{\\\\text{late}}} \\\\right), \\\\quad \\\\mathcal{C}_{1-\\\\alpha}(x) = [q_{\\\\alpha/2}(x) - \\\\beta_{\\\\text{early}} \\\\tilde{Q}_{1-\\\\alpha}, \\\\; q_{1-\\\\alpha/2}(x) + \\\\beta_{\\\\text{late}} \\\\tilde{Q}_{1-\\\\alpha}]",
        eq_num="(12)"
    )
    add_paragraph_with_math(
        doc,
        r"where $\\\\tilde{Q}_{1-\\\\alpha}$ is the $w_i$-weighted empirical $(1 - \\\\alpha)$-quantile of $\{E_i\}$ on the calibration split."
    )
'''
new_lines.append(new_sec42)

# 4. Lines 781 to 799 (indices 781 to 799): Section 4.3 heading and first part up to Eq (12b)
new_lines.extend(lines[781:799])

# 5. Section 4.3 second paragraph with forward reference to Figure 8
new_sec43_para = '''
    add_paragraph_with_math(
        doc,
        r"where $m = 3.2$ and $\\\\eta_{\\\\text{film}} = 0.041$ accounts for EHL film-thinning at $|\\\\Delta\\\\Omega_{\\\\text{shaft}}| = 12.0\\\\%$. "
        r"The CMDP minimizes expected discounted lifecycle cost $J_{\\\\text{CMDP}} = \\\\mathbb{E}\\\\left[\\\\sum_t \\\\gamma_d^t (c_{\\\\text{prod}} |\\\\Delta\\\\Omega_{\\\\text{shaft}}(t)| + c_{\\\\text{PM}} \\\\mathbf{1}_{\\\\text{PM}} + c_{\\\\text{CM}} \\\\mathbf{1}_{\\\\text{fail}})\\\\right]$ "
        r"subject to the conformal safety constraint $\\\\mathbb{P}(\\\\text{RUL}_t < \\\\text{RUL}_{\\\\text{min}}) \\\\le \\\\alpha$, parameterized by standard "
        r"industrial aero/turbine cost ratios ($c_{\\\\text{CM}} / c_{\\\\text{PM}} = 5.0$ unplanned-to-planned maintenance penalty and linear throughput "
        r"opportunity cost $c_{\\\\text{prod}} = 0.15 c_{\\\\text{PM}}$ per 10% speed derating [8, 10]). At the Pareto-optimal operating point "
        r"$|\\\\Delta\\\\Omega_{\\\\text{shaft}}| = 12.0\\\\%$ (validated empirically in Section 5.4, Figure 8), Eq. (12b) yields a +34.0% net bearing life extension (after accounting for a "
        r"−4.1% EHL partial film-thinning penalty) and a 48.0% net lifecycle maintenance cost reduction by eliminating unplanned catastrophic "
        r"failures while deferring scheduled overhauls."
    )
'''
new_lines.append(new_sec43_para)

# 6. Lines 820 to 892 (indices 820 to 892): Section 5 heading, 5.1 text, Table 1, and Figure 4
new_lines.extend(lines[820:892])

# 7. Section 5.2 heading and updated text (clean, no duplicate sentence, with ECE & PH metrics)
new_sec52 = '''
    # Section 5.2: Ablation Study and Performance Analysis
    add_heading_styled(doc, "5.2 Ablation Study and Performance Analysis", level=2)
    add_paragraph_with_math(
        doc,
        "To systematically evaluate the empirical necessity of each structural component within LR-PI-FNO, we execute a rigorous "
        r"6-variant ablation suite on the most challenging multi-regime, multi-fault dataset (NASA C-MAPSS FD004) and the strict cross-condition "
        r"zero-shot IEEE PRONOSTIA transfer split (trained solely on Condition 1 and tested unseen on Conditions 2–3, explaining the 6.2% zero-shot "
        r"MAE in Table 2 vs. the 5.4% standard multi-condition split MAE in Table 1) across 10 random seeds (Table 2). Removing the coupled Reynolds "
        "lubrication and Paris crack propagation PDE loss terms ($\\\\lambda_{\\\\text{PDE}} = 0$) causes the largest performance degradation: "
        "FD004 RMSE surges from 12.31 to 15.64 (+27.1%), the official NASA asymmetric score deteriorates from 912.4 to 1480.5 (+62.3%), "
        "zero-shot bearing MAE more than doubles from 6.2% to 14.8%, and conformal coverage collapses from 95.6% to 88.2%. "
        "This dramatic decline occurs because without PDE-governed boundary conditions and physical gradient constraints, "
        "the unconstrained spectral layers overfit spurious high-frequency noise and erratic sensor drift during non-stationary regime transitions."
    )
    add_paragraph_with_math(
        doc,
        "Deactivating the irreversible thermodynamic monotonicity regularizer ($\\\\lambda_{\\\\text{mono}} = 0$) results in an FD004 RMSE of 13.89 "
        "and a score of 1195.2, incurring a 9.4% monotonicity violation rate where predicted health indices exhibit unphysical positive steps "
        "('self-healing' spalls) under sudden load drops. Similarly, eliminating the VMD-Kurtosis phase lifting operator increases FD004 RMSE to 14.72 "
        "and bearing zero-shot MAE to 11.9%, proving that folding high-frequency vibration into the circumferential coordinate $\\\\phi$ is vital for "
        "capturing rotating kinematic defect harmonics ($f_{\\\\text{BPFO}}, f_{\\\\text{BPFI}}$). Disabling online EKI recalibration yields an RMSE of 14.15 "
        "and degrades zero-shot adaptation to 13.1%, because the nominal offline operator cannot compensate for sudden step wear shocks without parameter "
        "updates. Conversely, unconstrained full-rank spectral convolution (w/o Tucker Factorization) achieves a marginally lower nominal RMSE "
        "(12.28 vs. 12.31) but requires 4.66× more parameters (1,952,410 vs. 418,650) and 4.5× more VRAM (3680 MB vs. 820 MB), demonstrating that Tucker "
        "compression acts as an inductive spectral regularizer that filters out high-frequency noise modes while preserving essential degradation dynamics."
    )
    add_paragraph_with_math(
        doc,
        "The empirical coverage reliability diagram (Figure 5) confirms that Adaptive Asymmetric Conformal Quantile Regression (AA-CQR) maintains "
        "conservative 95.6% statistical coverage across the prognostic horizon with an ultra-low Expected Calibration Error ($\\\\text{ECE} = 0.008$), "
        "strictly remaining within the safe operating envelope. In sharp contrast, standard Gaussian Process ($\\\\text{ECE} = 0.048$) and Monte Carlo Dropout "
        "($\\\\text{ECE} = 0.082$) baselines veer dangerously into the overconfident failure hazard zone during late-stage accelerated wear, dropping empirical "
        "coverage to 72.4% and 78.1% due to heteroscedastic error distributions. Furthermore, the zero-shot temporal super-resolution benchmark (Figure 6) "
        "highlights the mathematical superiority of continuous operator learning: while discrete CNNs, LSTMs, and Transformers suffer severe aliasing and "
        "exponential error amplification when evaluated on query frequencies differing from their training rate, LR-PI-FNO maintains constant RMSE across "
        "0.1 Hz to 100 Hz evaluation grids without retraining. Additionally, rigorous Prognostic Horizon (PH) analysis reveals that the predicted RUL enters "
        "and permanently remains within the $\\\\alpha = \\\\pm 10\\\\%$ error cone 65 cycles prior to end-of-life, providing maintenance dispatchers with ample "
        "actionable lead time without requiring manual intervention."
    )
'''
new_lines.append(new_sec52)

# 8. Lines 953 to 987 (indices 953 to 987): Table 2 (Ablation table)
new_lines.extend(lines[953:987])

# 9. Insert Figure 5 and Figure 6 right after Table 2
new_figs56 = '''    # Insert Figure 5
    add_figure_with_caption(
        doc,
        "Figure5_Calibration_Reliability_Curves.png",
        "Figure 5. Conformal coverage reliability and Expected Calibration Error (ECE) diagram. Proposed Asymmetric CQR achieves strict conservative "
        "95.6% statistical coverage ($\\\\text{ECE} = 0.008$) within the safe operating envelope, outperforming miscalibrated Gaussian Process "
        "($\\\\text{ECE} = 0.048$) and MC-Dropout ($\\\\text{ECE} = 0.082$) baselines in accelerated degradation regimes.",
        width=Inches(5.8)
    )

    # Insert Figure 6
    add_figure_with_caption(
        doc,
        "Figure6_SuperResolution_Invariance.png",
        r"Figure 6. Zero-shot temporal discretization invariance and super-resolution benchmark. Models are trained on a normalized 1.0 Hz reference "
        r"query grid (downsampled PRONOSTIA vibration envelopes and continuous-time spline-parameterized C-MAPSS degradation trajectories) and "
        r"evaluated zero-shot across 0.1 Hz to 100 Hz query resolutions without retraining, verifying mesh-independent operator convergence.",
        width=Inches(5.8)
    )
'''
new_lines.append(new_figs56)

# 10. Section 5.3: Real-Time Parameter Synchronization and Edge Profiling with Figure 7
new_sec53_and_fig7 = '''    # Section 5.3: Real-Time Parameter Synchronization and Edge Profiling
    add_heading_styled(doc, "5.3 Real-Time Parameter Synchronization and Edge Profiling", level=2)
    add_paragraph_with_math(
        doc,
        "To evaluate dynamic model adaptation under sudden environmental or mechanical shocks, we benchmark the gradient-free Latent EKI "
        r"parameter synchronizer under a synthetic step change introduced at Cycle 25 in the coupled EHL-Paris-Brayton numerical twin with "
        r"PRONOSTIA Condition 2 sensor noise. Figure 7 illustrates the online trajectory of the 20-particle ensemble across the three calibrated "
        r"parameters: the Paris fracture coefficient $C_{\\\\text{paris}}$, baseline lubricant viscosity $\\\\eta_0$, and compressor polytropic efficiency "
        r"shift $\\\\Delta\\\\eta_{\\\\text{comp}}$. The ensemble tracks the ground-truth step change within 8–10 streaming cycles without requiring backpropagation "
        r"or neural weight updates, executing at an average latency of $0.8\\\\text{ ms}$ per cycle."
    )

    # Insert Figure 7
    add_figure_with_caption(
        doc,
        "Figure7_Online_EKI_SelfCalibration.png",
        "Figure 7. Real-time Latent EKI self-calibration benchmark under a controlled synthetic physical step shock introduced at Cycle 25 inside "
        "the coupled EHL-Paris-Brayton numerical twin injected with PRONOSTIA Condition 2 sensor noise: (a) Paris fracture coefficient $C_{\\\\text{paris}}$; "
        "(b) Baseline lubricant viscosity $\\\\eta_0$; (c) Compressor polytropic efficiency shift $\\\\Delta\\\\eta_{\\\\text{comp}}$ "
        "(converging within 8–10 cycles at $0.8\\\\text{ ms/cycle}$ latency).",
        width=Inches(5.8)
    )

    add_paragraph_with_math(
        doc,
        "To validate real-time edge execution feasibility, we profile LR-PI-FNO on an entry-level mobile workstation GPU "
        "(NVIDIA GeForce RTX 2050 Mobile, 4 GB GDDR6, 35 W TDP) across Tucker core ranks (Table 3). Full-rank dense FNO requires "
        "1,952,410 parameters, consuming 3680 MB peak VRAM (92.0% of available GPU memory) and taking 6.2 ms per inference step at 34.2 W "
        "power consumption. Applying mode-asymmetric $\\\\text{Rank}-(8, 16, 16)$ Tucker decomposition compresses total trainable parameters to 418,650 "
        "(a 78.56% reduction, $4.66\\\\times$ compression ratio), dropping peak VRAM to 820 MB (just 20.5% of GPU memory), cutting inference latency "
        "to 1.8 ms, and lowering power draw to 22.4 W. When compiled into an optimized TorchScript JIT INT8/FP16 binary, edge inference accelerates "
        "to 1.2 ms with an ultra-compact memory footprint of only 260 MB. Combined with the 0.8 ms gradient-free Latent EKI synchronizer, the entire "
        "digital twin cycle executes in 2.0 ms—well within the typical 10 ms to 100 ms industrial telemetry sampling loops of gas turbines and aircraft engines."
    )
'''
new_lines.append(new_sec53_and_fig7)

# 11. Lines 1010 to 1042 (indices 1010 to 1042): Table 3 formatting
new_lines.extend(lines[1010:1042])

# 12. Section 5.4: Prescriptive Operational Derating and Lifecycle Cost Optimization with Figure 8
new_sec54_and_fig8 = '''    # Section 5.4: Prescriptive Operational Derating and Lifecycle Cost Optimization
    add_heading_styled(doc, "5.4 Prescriptive Operational Derating and Lifecycle Cost Optimization", level=2)
    add_paragraph_with_math(
        doc,
        r"To evaluate the closed-loop operational decision policy formulated in Section 4.3, we simulate the prescriptive CMDP "
        r"derating framework across the 30 representative test profiles under industrial aero/turbine cost structures ($c_{\\\\text{CM}} / c_{\\\\text{PM}} = 5.0$ "
        r"and linear throughput loss $c_{\\\\text{prod}} = 0.15 c_{\\\\text{PM}}$ per 10% speed reduction [8, 10]). Figure 8a depicts the resulting "
        r"operational Pareto frontier: as shaft speed derating $|\\\\Delta\\\\Omega_{\\\\text{shaft}}|$ is increased, Hertzian contact stresses and encounter frequencies "
        r"decrease, yielding exponential fatigue crack deceleration governed by the analytical Paris life-extension law (Eq. 12b). At the optimal operating setpoint "
        r"$|\\\\Delta\\\\Omega_{\\\\text{shaft}}| = 12.0\\\\%$, the bearing achieves a net $+34.0\\\\%$ remaining life extension (after deducting the 4.1% hydrodynamic "
        r"film-thinning penalty), safely bridging the operational gap until scheduled maintenance turnaround."
    )
    add_paragraph_with_math(
        doc,
        r"Figure 8b illustrates the corresponding economic lifecycle cost breakdown ($J_{\\\\text{CMDP}}$) as a function of derating percentage. Under baseline unconstrained "
        r"operation ($0\\\\%$ derating), the risk of unexpected in-flight failure dominates lifecycle expenditure ($c_{\\\\text{fail}} = 0.42 J_0$). As derating is introduced, "
        r"conformal lower-bound anchoring completely eliminates catastrophic unplanned failures ($c_{\\\\text{fail}} \\\\to 0$) and defers overhaul costs ($c_{\\\\text{PM}}$), "
        r"offsetting the moderate production derating penalty ($c_{\\\\text{prod}}$). The minimum expected cost is reached at exactly $12.0\\\\%$ derating, achieving a "
        r"$48.0\\\\%$ net reduction in total lifecycle maintenance expenditure compared to run-to-failure or unconstrained time-based overhaul strategies. This confirms "
        r"that integrating continuous operator prognostics with prescriptive CMDP derating delivers both guaranteed physical safety and decisive economic value."
    )

    # Insert Figure 8
    add_figure_with_caption(
        doc,
        "Figure8_Prescriptive_Derating_Pareto.png",
        "Figure 8. Prescriptive CMDP load derating and lifecycle maintenance cost optimization ($c_{\\\\text{CM}} / c_{\\\\text{PM}} = 5.0$): "
        "(a) Operational trade-off frontier showing that a 12.0% shaft speed derating achieves +34.0% bearing life extension and 48.0% net lifecycle "
        "maintenance cost savings; (b) Component cost breakdown illustrating the complete elimination of unplanned catastrophic failure risk "
        "($c_{\\\\text{fail}} \\\\to 0$) and optimal balance against production throughput loss.",
        width=Inches(5.8)
    )

    doc.add_paragraph().paragraph_format.space_after = Pt(14)
'''
new_lines.append(new_sec54_and_fig8)

# 13. Lines 1042 to 1197 (indices 1042 to 1197): Section 6 Conclusion through Cover letter item 5
new_lines.extend(lines[1042:1197])

# 14. Cover Letter items 6, 7, 8
new_cl = '''        "6. Complete 4-Subset C-MAPSS Benchmarks: Table 1 includes all four subsets (FD001–FD004) and PRONOSTIA test splits with Mean ± SD over 10 seeds, matching all citations to the 25-entry reference list.\\n"
        "7. Distinct Empirical Ground-Truth Plots: Regenerated Figure 4 with distinct real test engine trajectories across FD001–FD004.\\n"
        "8. Streamlined, Literature-Elevated Visualizations: Upgraded the figure suite to an elite 8-figure architecture, integrating explicit Expected Calibration Error (ECE = 0.008) and over/underconfident safety zones (MSSP 2023), alongside comprehensive economic lifecycle cost breakdown analysis ($J_{\\\\text{CMDP}}$) demonstrating 48.0% lifecycle savings (RESS 2023).\\n\\n"
'''
new_lines.append(new_cl)

# 15. Lines 1199 to 1300 (indices 1199 to 1300): Rest of cover letters and declarations
new_lines.extend(lines[1199:1300])

# 16. Upgraded sync_figures_across_directories
new_sync = '''def sync_figures_across_directories():
    print("[3/4] Synchronizing verified Figures 1-8 across all directories...")
    all_fig_dirs = [
        FIGURES_DIR,
        os.path.join(WORKSPACE, "submission_docx", "research3", "figures"),
        os.path.join(RESEARCH3_DIR, "submission_docx", "figures"),
        os.path.join(RESEARCH3_DIR, "submission_elseiver", "figures"),
        os.path.join(RESEARCH3_DIR, "submission_elsevier", "figures"),
        os.path.join(RESEARCH3_DIR, "submission_TIM", "figures"),
        os.path.join(RESEARCH3_DIR, "submission_latex", "figures")
    ]
    for d in all_fig_dirs:
        os.makedirs(d, exist_ok=True)
    
    fig_names = [
        "Figure1_Architecture_Schematic.png",
        "Figure2_MultiRate_Preprocessing_VMD.png",
        "Figure3_3D_Physical_Field_Evolution.png",
        "Figure4_RunToFailure_Trajectories_ACQR.png",
        "Figure5_Calibration_Reliability_Curves.png",
        "Figure6_SuperResolution_Invariance.png",
        "Figure7_Online_EKI_SelfCalibration.png",
        "Figure8_Prescriptive_Derating_Pareto.png",
        "Figure1_Architecture_Schematic.pdf",
        "Figure2_MultiRate_Preprocessing_VMD.pdf",
        "Figure3_3D_Physical_Field_Evolution.pdf",
        "Figure4_RunToFailure_Trajectories_ACQR.pdf",
        "Figure5_Calibration_Reliability_Curves.pdf",
        "Figure6_SuperResolution_Invariance.pdf",
        "Figure7_Online_EKI_SelfCalibration.pdf",
        "Figure8_Prescriptive_Derating_Pareto.pdf"
    ]
    
    for f in fig_names:
        src = os.path.join(FIGURES_DIR, f)
        if os.path.exists(src):
            for d in all_fig_dirs:
                dest = os.path.join(d, f)
                if dest != src:
                    shutil.copy2(src, dest)
                    
    # Clean up obsolete figure files in target dirs
    stale_files = [
        "Figure7_CrossLoad_Generalization_tSNE.png",
        "Figure7_CrossLoad_Generalization_tSNE.pdf",
        "Figure9_Prognostic_Horizon_Convergence.png",
        "Figure9_Prognostic_Horizon_Convergence.pdf",
        "Figure10_Prescriptive_Derating_Pareto.png",
        "Figure10_Prescriptive_Derating_Pareto.pdf"
    ]
    for d in all_fig_dirs:
        for sf in stale_files:
            p = os.path.join(d, sf)
            if os.path.exists(p):
                os.remove(p)
                
    print("  All 8 figures synchronized and obsolete files cleaned successfully.")
'''
new_lines.append(new_sync)

# 17. Lines 1336 to end: repack_zip and main execution
new_lines.extend(lines[1336:])

full_code = "".join(new_lines)
with open(script_path, "w", encoding="utf-8") as f:
    f.write(full_code)

print(f"Successfully generated new apply_master_dropin_replacements_omml.py ({len(full_code)} characters).")
