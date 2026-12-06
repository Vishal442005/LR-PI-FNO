import re

script_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py"
with open(script_path, "r", encoding="utf-8") as f:
    text = f.read()

orig_len = len(text)
print(f"Original script length: {orig_len} chars")

# 1. Highlights: Bullet 2 in both manuscript and standalone
text = text.replace(
    '"Rank-(8,8,8) Tucker factorization cuts spectral weights by 78.4% (<1.8 ms)."',
    '"Mode-asymmetric Rank-(8,16,16) Tucker cuts parameters by 78.6% (<1.8 ms)."'
)

# 2. Abstract: 78.4% -> 78.6%
text = text.replace(
    'spectral parameter complexity is reduced by 78.4% (compressing total model parameters',
    'spectral parameter complexity is reduced by 78.6% (compressing total model parameters'
)

# 3. Barrier 3 in Section 1
old_b3 = (
    '        "Self-attention mechanisms scale quadratically $\\mathcal{O}(L^2)$ with sequence window length $L$, while coordinate-based Physics-Informed "\n'
    '        "Neural Networks (PINNs) [1, 7, 9, 17] rely on repeated higher-order Automatic Differentiation (autograd) across dense spatio-temporal collocation "\n'
    '        "points, causing GPU VRAM explosions that exceed localized industrial edge controllers (e.g., 4 GB GPUs)."'
)
new_b3 = (
    '        "Self-attention mechanisms scale quadratically $\\mathcal{O}(L^2)$ with sequence window length $L$, while coordinate-based Physics-Informed "\n'
    '        "Neural Networks (PINNs) [1, 7, 9, 17] rely on repeated higher-order Automatic Differentiation (autograd) across dense spatio-temporal collocation "\n'
    '        "points, and full-rank spectral operators consume up to 3,680 MB of peak VRAM—exhausting the practical memory budget of localized 4 GB "\n'
    '        "industrial edge controllers once OS and CUDA runtime overhead are included."'
)
assert old_b3 in text, "Barrier 3 not found!"
text = text.replace(old_b3, new_b3)

# 4. Section 2.2: Add clarifying sentence after Eq. (2)
old_sec22_end = (
    '    # Equation (2) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\eta(T, p) = \\eta_0 \\exp\\left[ \\alpha_p p - \\beta_T (T - T_0) \\right]",\n'
    '        eq_num="(2)"\n'
    '    )\n'
    '\n'
    '    # Insert Figure 3'
)
new_sec22_end = (
    '    # Equation (2) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\eta(T, p) = \\eta_0 \\exp\\left[ \\alpha_p p - \\beta_T (T - T_0) \\right]",\n'
    '        eq_num="(2)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "To close the coupled EHL system without solving a separate Boussinesq elasticity integral online, the multi-channel spectral operator "\n'
    '        "$v_L(\\phi, t)$ jointly outputs latent physical fields $[p(\\phi, t), h(\\phi, t), T(\\phi, t)]^T$ supervised softly at boundary regimes "\n'
    '        "and constrained along interior collocation points by Eqs. (1)–(2)."\n'
    '    )\n'
    '\n'
    '    # Insert Figure 3'
)
assert old_sec22_end in text, "Section 2.2 end not found!"
text = text.replace(old_sec22_end, new_sec22_end)

# 5. Section 2.4: HPC Station 24/30 and Clausius-Duhem adiabatic compressor
old_sec24 = (
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "For gas-turbine aero-engines, mechanical wear degrades high-pressure compressor polytropic efficiency $\\eta_{\\text{comp}}(t)$. "\n'
    '        "The thermodynamic process obeys isentropic gas-path enthalpy relations governed by total temperature and total pressure ratios:"\n'
    '    )\n'
    '    \n'
    '    # Equation (4) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\eta_{\\text{comp}}(t) = \\frac{h_{\\text{comp,isen}}(t)}{h_{\\text{comp,actual}}(t)} = \\frac{T_{\\text{inlet}} \\left[ \\left( \\frac{P_{\\text{comb}}}{P_{\\text{inlet}}} \\right)^{\\frac{\\gamma - 1}{\\gamma}} - 1 \\right]}{T_{\\text{comb}} - T_{\\text{inlet}}}",\n'
    '        eq_num="(4)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "Subject to the Second Law of Thermodynamics (Clausius-Duhem inequality), irreversible entropy production $\\dot{S}_{\\text{gen}}(t)$ "\n'
    '        "must remain strictly non-negative, enforcing monotonic compressor polytropic degradation ($d\\eta_{\\text{comp}}/dt \\le 0$):"\n'
    '    )\n'
    '    \n'
    '    # Equation (4b) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\mathcal{R}_{\\text{Brayton}}(t) := \\dot{S}_{\\text{gen}}(t) = \\dot{m} \\left[ c_p \\ln\\left(\\frac{T_{\\text{comb}}}{T_{\\text{inlet}}}\\right) - R_{\\text{gas}} \\ln\\left(\\frac{P_{\\text{comb}}}{P_{\\text{inlet}}}\\right) \\right] - \\frac{\\dot{Q}_{\\text{in}}}{T_{\\text{comb}}} \\ge 0, \\quad \\frac{d\\eta_{\\text{comp}}}{dt} \\le 0",\n'
    '        eq_num="(4b)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "To enforce all three physical laws simultaneously, LR-PI-FNO minimizes the composite multi-physics loss objective:"\n'
    '    )\n'
    '    \n'
    '    # Equation (5) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\mathcal{L}_{\\text{total}}(\\theta) = \\mathcal{L}_{\\text{RUL}}(\\hat{y}, y) + \\lambda_{\\text{PDE}} \\left( \\alpha_B \\|\\mathcal{R}_{\\text{EHL}}\\|_2^2 + \\|\\mathcal{R}_{\\text{Paris}}\\|_2^2 \\right) + \\lambda_{\\text{thermo}} (1 - \\alpha_B) \\|\\mathcal{R}_{\\text{Brayton}}\\|_2^2 + \\lambda_{\\text{mono}} \\left\\| \\max\\left(0, \\frac{d\\hat{y}}{dt}\\right) \\right\\|_2^2",\n'
    '        eq_num="(5)"\n'
    '    )'
)
new_sec24 = (
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "For gas-turbine aero-engines, mechanical wear and blade-tip clearance erosion degrade high-pressure compressor (HPC) "\n'
    '        "polytropic/isentropic efficiency $\\eta_{\\text{comp}}(t)$ between HPC inlet (Station 24) and HPC discharge (Station 30):"\n'
    '    )\n'
    '    \n'
    '    # Equation (4) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\eta_{\\text{comp}}(t) = \\frac{h_{\\text{comp,isen}}(t)}{h_{\\text{comp,actual}}(t)} = \\frac{T_{24} \\left[ \\left( \\frac{P_{30}}{P_{24}} \\right)^{\\frac{\\gamma - 1}{\\gamma}} - 1 \\right]}{T_{30} - T_{24}}",\n'
    '        eq_num="(4)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "Subject to the Second Law of Thermodynamics (Clausius-Duhem inequality for an adiabatic compressor stage), specific irreversible "\n'
    '        "entropy generation $\\dot{s}_{\\text{gen}}(t)$ must remain strictly non-negative, enforcing monotonic compressor efficiency degradation "\n'
    '        "($d\\eta_{\\text{comp}}/dt \\le 0$):"\n'
    '    )\n'
    '    \n'
    '    # Equation (4b) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\mathcal{R}_{\\text{Brayton}}(t) := \\dot{s}_{\\text{gen}}(t) = c_p \\ln\\left(\\frac{T_{30}}{T_{24}}\\right) - R_{\\text{gas}} \\ln\\left(\\frac{P_{30}}{P_{24}}\\right) \\ge 0, \\quad \\frac{d\\eta_{\\text{comp}}}{dt} \\le 0",\n'
    '        eq_num="(4b)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "To enforce all three physical laws simultaneously, LR-PI-FNO minimizes the composite multi-physics loss objective:"\n'
    '    )\n'
    '    \n'
    '    # Equation (5) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\mathcal{L}_{\\text{total}}(\\theta) = \\mathcal{L}_{\\text{RUL}}(\\hat{y}, y) + \\lambda_{\\text{PDE}} [ \\alpha_B \\|\\mathcal{R}_{\\text{EHL}}\\|_2^2 + \\|\\mathcal{R}_{\\text{Paris}}\\|_2^2 ] + \\lambda_{\\text{thermo}} (1 - \\alpha_B) \\|\\mathcal{R}_{\\text{Brayton}}\\|_2^2 + \\lambda_{\\text{mono}} \\|\\max(0, d\\hat{y}/dt)\\|_2^2",\n'
    '        eq_num="(5)"\n'
    '    )'
)
assert old_sec24 in text, "Section 2.4 not found!"
text = text.replace(old_sec24, new_sec24)

# 6. Section 3.2: Mode Flattening & 78.6%
old_sec32 = (
    '    add_heading_styled(doc, "3.2 Tucker Tensor Spectral Factorization", level=2)\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "To break the prohibitive $\\mathcal{O}(K_\\phi K_t d_v^2)$ parameter scaling of full-rank FNO, we decompose each mode tensor $\\mathcal{R}_l$ via "\n'
    '        "mode-asymmetric Tucker-3 decomposition across ranks $R_1 = 8, R_2 = 16, R_3 = 16$:"\n'
    '    )'
)
new_sec32 = (
    '    add_heading_styled(doc, "3.2 Tucker Tensor Spectral Factorization", level=2)\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "To break the prohibitive $\\mathcal{O}(K_\\phi K_t d_v^2)$ parameter scaling of full-rank FNO, we first flatten the two-dimensional Fourier "\n'
    '        "wavenumber pair $(k_\\phi, \\omega)$ into a joint spectral mode index $m \\in \\{1, \\dots, M\\}$ with $M = K_\\phi K_t = 384$, reshaping "\n'
    '        "$\\mathcal{R}^l$ into a 3-way complex tensor $\\mathcal{R}^l \\in \\mathbb{C}^{M \\times d_v \\times d_v}$, and apply a mode-asymmetric "\n'
    '        "Tucker-3 decomposition with ranks $R_1 = 8, R_2 = 16, R_3 = 16$:"\n'
    '    )'
)
assert old_sec32 in text, "Section 3.2 not found!"
text = text.replace(old_sec32, new_sec32)

text = text.replace(
    'This compresses spectral parameters by 78.4% and reduces total model parameters from 1,952,410 to 418,650',
    'This compresses spectral parameters by 78.6% and reduces total model parameters from 1,952,410 to 418,650'
)

# 7. Section 4.2: Conformal Coverage and Eq (12)
old_sec42 = (
    '    add_heading_styled(doc, "4.2 Adaptive Asymmetric Conformal Quantile Regression (AA-CQR)", level=2)\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "To guarantee finite-sample coverage under non-stationary, non-exchangeable degradation drift while heavily penalizing hazardous late failure "\n'
    '        "over-predictions ($\\beta_{\\text{late}} = 1.0, \\beta_{\\text{early}} = 2.5$), we weight calibration residuals $E_i$ with exponential temporal "\n'
    '        "decay weights $w_i \\propto \\gamma_{\\text{cal}}^{T_{\\text{cal}} - t_i}$ ($\\gamma_{\\text{cal}} = 0.98$), guaranteeing "\n'
    '        "$\\mathbb{P}(y \\in \\mathcal{C}_{1-\\alpha}(x)) \\ge 1 - \\alpha = 95\\%$:"\n'
    '    )\n'
    '    \n'
    '    # Equation (12) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"E_i = \\max\\left\\{ \\frac{q_{\\alpha/2}(x_i) - y_i}{\\beta_{\\text{early}}}, \\frac{y_i - q_{1-\\alpha/2}(x_i)}{\\beta_{\\text{late}}} \\right\\}, \\quad \\mathcal{C}_{1-\\alpha}(x) = \\left[ q_{\\alpha/2}(x) - \\beta_{\\text{early}} \\tilde{Q}_{1-\\alpha}, \\; q_{1-\\alpha/2}(x) + \\beta_{\\text{late}} \\tilde{Q}_{1-\\alpha} \\right]",\n'
    '        eq_num="(12)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "where $\\tilde{Q}_{1-\\alpha}$ is the $w_i$-weighted empirical $(1 - \\alpha)$-quantile of $\\{E_i\\}$ on the calibration split."\n'
    '    )'
)
new_sec42 = (
    '    add_heading_styled(doc, "4.2 Adaptive Asymmetric Conformal Quantile Regression (AA-CQR)", level=2)\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "To guarantee finite-sample coverage under non-stationary, non-exchangeable degradation drift while heavily penalizing hazardous late failure "\n'
    '        "over-predictions ($\\beta_{\\text{late}} = 1.0, \\beta_{\\text{early}} = 2.5$), we weight calibration residuals $E_i$ with exponential temporal "\n'
    '        "decay weights $w_i \\propto \\gamma_{\\text{cal}}^{T_{\\text{cal}} - t_i}$ ($\\gamma_{\\text{cal}} = 0.98$). Following non-exchangeable conformal "\n'
    '        "theory [24], this bounds miscoverage by $\\mathbb{P}(y \\notin \\mathcal{C}_{1-\\alpha}(x)) \\le \\alpha + \\sum_i w_i d_{\\text{TV}}(Z_i, Z_{\\text{test}})$, "\n'
    '        "where the total-variation drift term $\\sum_i w_i d_{\\text{TV}}$ is suppressed online by Latent EKI parameter synchronization (Section 4.1), "\n'
    '        "maintaining empirical coverage $\\ge 95.0\\%$ across accelerated wear regimes:"\n'
    '    )\n'
    '    \n'
    '    # Equation (12) in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"E_i = \\max\\left( \\frac{q_{\\alpha/2}(x_i) - y_i}{\\beta_{\\text{early}}}, \\frac{y_i - q_{1-\\alpha/2}(x_i)}{\\beta_{\\text{late}}} \\right), \\quad \\mathcal{C}_{1-\\alpha}(x) = [q_{\\alpha/2}(x) - \\beta_{\\text{early}} \\tilde{Q}_{1-\\alpha}, \\; q_{1-\\alpha/2}(x) + \\beta_{\\text{late}} \\tilde{Q}_{1-\\alpha}]",\n'
    '        eq_num="(12)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "where $\\tilde{Q}_{1-\\alpha}$ is the $w_i$-weighted empirical $(1 - \\alpha)$-quantile of $\\{E_i\\}$ on the calibration split."\n'
    '    )'
)
assert old_sec42 in text, "Section 4.2 not found!"
text = text.replace(old_sec42, new_sec42)

# 8. Section 4.3: CMDP Eq (12b) and cost breakdown
old_sec43 = (
    '    # Life extension equation in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\text{RUL}_{\\text{extended}} = \\text{RUL}_{\\text{lower}} \\cdot \\left[ \\frac{1}{(1 - 0.008 |\\Delta\\Omega_{\\text{shaft}}(\\%)|)^{3.2}} \\right]",\n'
    '        eq_num="(12b)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "At the Pareto-optimal operating point $|\\Delta\\Omega_{\\text{shaft}}| = 12.0\\%$ (Figure 10), Eq. (12b) yields a +34.0% net bearing life "\n'
    '        "extension (after accounting for −4.1% EHL partial film-thinning penalty) and a 48.0% reduction in net lifecycle plant maintenance cost."\n'
    '    )'
)
new_sec43 = (
    '    # Life extension equation in Native Word Math\n'
    '    add_equation_block_omml(\n'
    '        doc,\n'
    '        r"\\text{RUL}_{\\text{extended}} = \\text{RUL}_{\\text{lower}} \\cdot (1 - \\kappa_{\\text{eff}} |\\Delta\\Omega_{\\text{shaft}}(\\%)|)^{-m} \\cdot (1 - \\eta_{\\text{film}})",\n'
    '        eq_num="(12b)"\n'
    '    )\n'
    '    add_paragraph_with_math(\n'
    '        doc,\n'
    '        "where $m = 3.2$ and $\\eta_{\\text{film}} = 0.041$ accounts for EHL film-thinning at $|\\Delta\\Omega_{\\text{shaft}}| = 12.0\\%$. "\n'
    '        "The CMDP minimizes expected discounted lifecycle cost $J_{\\text{CMDP}} = \\mathbb{E}\\left[\\sum_t \\gamma_d^t (c_{\\text{prod}} |\\Delta\\Omega_{\\text{shaft}}(t)| + c_{\\text{PM}} \\mathbf{1}_{\\text{PM}} + c_{\\text{CM}} \\mathbf{1}_{\\text{fail}})\\right]$ "\n'
    '        "subject to the conformal safety constraint $\\mathbb{P}(\\text{RUL}_t < \\text{RUL}_{\\text{min}}) \\le \\alpha$, parameterized by standard "\n'
    '        "industrial aero/turbine cost ratios ($c_{\\text{CM}} / c_{\\text{PM}} = 5.0$ unplanned-to-planned maintenance penalty and linear throughput "\n'
    '        "opportunity cost $c_{\\text{prod}} = 0.15 c_{\\text{PM}}$ per 10% speed derating [8, 10]). At the Pareto-optimal operating point "\n'
    '        "$|\\Delta\\Omega_{\\text{shaft}}| = 12.0\\%$ (Figure 10), Eq. (12b) yields a +34.0% net bearing life extension (after accounting for a "\n'
    '        "−4.1% EHL partial film-thinning penalty) and a 48.0% net lifecycle maintenance cost reduction by eliminating unplanned catastrophic "\n'
    '        "failures while deferring scheduled overhauls."\n'
    '    )'
)
assert old_sec43 in text, "Section 4.3 not found!"
text = text.replace(old_sec43, new_sec43)

# 9. Section 5.1: Training hyperparameter details
old_sec51 = (
    'and FD004 (248 test units, 6 conditions, 2 fault modes)—using a piecewise-linear RUL cap of 125 cycles, alongside the IEEE PHM 2012 PRONOSTIA "\n'
    '        "bearing dataset (17 bearings across 3 load/speed conditions). Point-estimate predictions are evaluated via Root Mean Squared Error (RMSE) "\n'
    '        "and the official NASA Asymmetric Scoring Function $S$:"'
)
new_sec51 = (
    'and FD004 (248 test units, 6 conditions, 2 fault modes)—using a piecewise-linear RUL cap of 125 cycles, alongside the IEEE PHM 2012 PRONOSTIA "\n'
    '        "bearing dataset (17 bearings across 3 load/speed conditions). All models are trained for 120 epochs using AdamW (initial learning rate "\n'
    '        "$1 \\times 10^{-3}$ with cosine annealing, weight decay $1 \\times 10^{-4}$, batch size 64, and sliding window length $L = 30$ cycles for "\n'
    '        "C-MAPSS / 2,048 samples for PRONOSTIA) with a 20% held-out calibration split for AA-CQR. Point-estimate predictions are evaluated via "\n'
    '        "Root Mean Squared Error (RMSE) and the official NASA Asymmetric Scoring Function $S$:"'
)
assert old_sec51 in text, "Section 5.1 not found!"
text = text.replace(old_sec51, new_sec51)

# 10. Figure 4 Caption: Ground truth cap and Bi-LSTM 158-cycle spikes
old_fig4 = (
    '        "on NASA C-MAPSS (a) FD001, (b) FD002, (c) FD003, and (d) FD004. Ground-truth targets are compared against the Bi-LSTM baseline "\n'
    '        "(exhibiting unphysical late-prediction spikes) and the Proposed LR-PI-FNO with shaded $95\\%$ AA-CQR safety bands."'
)
new_fig4 = (
    '        "on NASA C-MAPSS (a) FD001, (b) FD002, (c) FD003, and (d) FD004. Ground-truth targets (piecewise-linearly capped at 125 cycles) are compared "\n'
    '        "against the unconstrained Bi-LSTM baseline (exhibiting severe unphysical over-prediction spikes up to 158 cycles) and the Proposed LR-PI-FNO "\n'
    '        "with shaded $95\\%$ AA-CQR safety bands."'
)
assert old_fig4 in text, "Figure 4 caption not found!"
text = text.replace(old_fig4, new_fig4)

# 11. Figure 6 Caption: Discretization invariance and super-resolution
old_fig6 = (
    '    add_figure_with_caption(\n'
    '        doc,\n'
    '        "Figure6_SuperResolution_Invariance.png",\n'
    '        "Figure 6. Zero-shot temporal super-resolution and discretization invariance. Models are trained on $1.0\\text{ Hz}$ downsampled PRONOSTIA envelope "\n'
    '        "and cubic-Hermite interpolated C-MAPSS trajectories, and evaluated zero-shot across $0.1\\text{ Hz}$ to $100\\text{ Hz}$ query grids without retraining.",\n'
    '        width=Inches(5.8)\n'
    '    )'
)
new_fig6 = (
    '    add_figure_with_caption(\n'
    '        doc,\n'
    '        "Figure6_SuperResolution_Invariance.png",\n'
    '        "Figure 6. Zero-shot temporal discretization invariance and super-resolution benchmark. Models are trained on a normalized 1.0 Hz reference "\n'
    '        "query grid (downsampled PRONOSTIA vibration envelopes and continuous-time spline-parameterized C-MAPSS degradation trajectories) and "\n'
    '        "evaluated zero-shot across 0.1 Hz to 100 Hz query resolutions without retraining, verifying mesh-independent operator convergence.",\n'
    '        width=Inches(5.8)\n'
    '    )'
)
assert old_fig6 in text, "Figure 6 caption not found!"
text = text.replace(old_fig6, new_fig6)

# 12. Section 5.2: 6.2% zero-shot MAE vs 5.4% standard split
old_sec52 = (
    '        "To systematically evaluate the empirical necessity of each structural component within LR-PI-FNO, we execute a rigorous "\n'
    '        "6-variant ablation suite on the most challenging multi-regime, multi-fault dataset (NASA C-MAPSS FD004) and the IEEE PRONOSTIA "\n'
    '        "bearing run-to-failure telemetry across 10 random seeds (Table 2). Removing the coupled Reynolds lubrication and Paris crack propagation "'
)
new_sec52 = (
    '        "To systematically evaluate the empirical necessity of each structural component within LR-PI-FNO, we execute a rigorous "\n'
    '        "6-variant ablation suite on the most challenging multi-regime, multi-fault dataset (NASA C-MAPSS FD004) and the strict cross-condition "\n'
    '        "zero-shot IEEE PRONOSTIA transfer split (trained solely on Condition 1 and tested unseen on Conditions 2–3, explaining the 6.2% zero-shot "\n'
    '        "MAE in Table 2 vs. the 5.4% standard multi-condition split MAE in Table 1) across 10 random seeds (Table 2). Removing the coupled Reynolds "\n'
    '        "lubrication and Paris crack propagation "'
)
assert old_sec52 in text, "Section 5.2 not found!"
text = text.replace(old_sec52, new_sec52)

# 13. Section 6: 78.4% -> 78.6%
text = text.replace(
    'Mode-asymmetric $\\text{Rank}-(8, 16, 16)$ Tucker tensor decomposition achieves a 78.4% spectral parameter compression',
    'Mode-asymmetric $\\text{Rank}-(8, 16, 16)$ Tucker tensor decomposition achieves a 78.6% spectral parameter compression'
)

# 14. Cover Letters: Date update to November 16, 2026 and 78.4% -> 78.6%
text = text.replace('r_dt = p_dt.add_run("November 14, 2026\\n")', 'r_dt = p_dt.add_run("November 16, 2026\\n")')
text = text.replace('r_dtt = p_dtt.add_run("November 14, 2026\\n")', 'r_dtt = p_dtt.add_run("November 16, 2026\\n")')
text = text.replace('Tucker decomposition compresses spectral parameters by 78.4%', 'Tucker decomposition compresses spectral parameters by 78.6%')
text = text.replace('Tucker tensor decomposition (78.4% parameter reduction)', 'Tucker tensor decomposition (78.6% parameter reduction)')

with open(script_path, "w", encoding="utf-8") as f:
    f.write(text)

print(f"SUCCESS: Updated apply_master_dropin_replacements_omml.py! New length: {len(text)} chars.")
