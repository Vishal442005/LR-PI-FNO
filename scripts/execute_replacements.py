import os

script_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py"
with open(script_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Loaded {script_path}: {len(lines)} lines.")

# 1. Highlights Bullet 2 in manuscript
hl1_idx = [i for i, l in enumerate(lines[:500]) if 'Rank-(8,8,8)' in l][0]
lines[hl1_idx] = '        "Mode-asymmetric Rank-(8,16,16) Tucker cuts parameters by 78.6% (<1.8 ms).",\n'
print(f"[PASS] Highlights Bullet 2 updated at line {hl1_idx+1}")

# 2. Abstract 78.4% -> 78.6%
abs_idx = [i for i, l in enumerate(lines[:500]) if 'spectral parameter complexity is reduced by 78.4%' in l][0]
lines[abs_idx] = lines[abs_idx].replace('reduced by 78.4%', 'reduced by 78.6%')
print(f"[PASS] Abstract 78.6% updated at line {abs_idx+1}")

# 3. Barrier 3: VRAM 3,680 MB
b3_bold = [i for i, l in enumerate(lines[:500]) if '3. Prohibitive Memory' in l][0]
p_start = b3_bold - 4
while 'Self-attention' not in lines[p_start]:
    p_start += 1
new_b3_lines = [
    '        r"Self-attention mechanisms scale quadratically $\\mathcal{O}(L^2)$ with sequence window length $L$, while coordinate-based Physics-Informed "\n',
    '        r"Neural Networks (PINNs) [1, 7, 9, 17] rely on repeated higher-order Automatic Differentiation (autograd) across dense spatio-temporal collocation "\n',
    '        r"points, and full-rank spectral operators consume up to 3,680 MB of peak VRAM—exhausting the practical memory budget of localized 4 GB "\n',
    '        r"industrial edge controllers once OS and CUDA runtime overhead are included.",\n'
]
lines[p_start:b3_bold] = new_b3_lines
print(f"[PASS] Barrier 3 updated around line {b3_bold+1}")

# 4. Section 2.2: Add clarifying sentence after Eq. (2)
eq2_idx = [i for i, l in enumerate(lines) if 'eq_num="(2)"' in l][0]
insert_at = eq2_idx + 2
sec22_extra = [
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"To close the coupled EHL system without solving a separate Boussinesq elasticity integral online, the multi-channel spectral operator "\n',
    '        r"$v_L(\\phi, t)$ jointly outputs latent physical fields $[p(\\phi, t), h(\\phi, t), T(\\phi, t)]^T$ supervised softly at boundary regimes "\n',
    '        r"and constrained along interior collocation points by Eqs. (1)–(2)."\n',
    '    )\n'
]
lines[insert_at:insert_at] = sec22_extra
print(f"[PASS] Section 2.2 clarifying sentence inserted at line {insert_at+1}")

# 5. Section 2.4: HPC Station 24/30 and Clausius-Duhem adiabatic compressor
sec24_h = [i for i, l in enumerate(lines) if '2.4 Brayton Cycle Thermodynamic' in l][0]
sec3_sep = [i for i, l in enumerate(lines[sec24_h:sec24_h+60], sec24_h) if '# Section 3: Proposed' in l][0] - 1
new_sec24_lines = [
    '    add_heading_styled(doc, "2.4 Brayton Cycle Thermodynamic Degradation Law", level=2)\n',
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"For gas-turbine aero-engines, mechanical wear and blade-tip clearance erosion degrade high-pressure compressor (HPC) "\n',
    '        r"polytropic/isentropic efficiency $\\eta_{\\text{comp}}(t)$ between HPC inlet (Station 24) and HPC discharge (Station 30):"\n',
    '    )\n',
    '    \n',
    '    # Equation (4) in Native Word Math\n',
    '    add_equation_block_omml(\n',
    '        doc,\n',
    '        r"\\eta_{\\text{comp}}(t) = \\frac{h_{\\text{comp,isen}}(t)}{h_{\\text{comp,actual}}(t)} = \\frac{T_{24} \\left[ \\left( \\frac{P_{30}}{P_{24}} \\right)^{\\frac{\\gamma - 1}{\\gamma}} - 1 \\right]}{T_{30} - T_{24}}",\n',
    '        eq_num="(4)"\n',
    '    )\n',
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"Subject to the Second Law of Thermodynamics (Clausius-Duhem inequality for an adiabatic compressor stage), specific irreversible "\n',
    '        r"entropy generation $\\dot{s}_{\\text{gen}}(t)$ must remain strictly non-negative, enforcing monotonic compressor efficiency degradation "\n',
    '        r"($d\\eta_{\\text{comp}}/dt \\le 0$):"\n',
    '    )\n',
    '    \n',
    '    # Equation (4b) in Native Word Math\n',
    '    add_equation_block_omml(\n',
    '        doc,\n',
    '        r"\\mathcal{R}_{\\text{Brayton}}(t) := \\dot{s}_{\\text{gen}}(t) = c_p \\ln\\left(\\frac{T_{30}}{T_{24}}\\right) - R_{\\text{gas}} \\ln\\left(\\frac{P_{30}}{P_{24}}\\right) \\ge 0, \\quad \\frac{d\\eta_{\\text{comp}}}{dt} \\le 0",\n',
    '        eq_num="(4b)"\n',
    '    )\n',
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"To enforce all three physical laws simultaneously, LR-PI-FNO minimizes the composite multi-physics loss objective:"\n',
    '    )\n',
    '    \n',
    '    # Equation (5) in Native Word Math\n',
    '    add_equation_block_omml(\n',
    '        doc,\n',
    '        r"\\mathcal{L}_{\\text{total}}(\\theta) = \\mathcal{L}_{\\text{RUL}}(\\hat{y}, y) + \\lambda_{\\text{PDE}} [ \\alpha_B \\|\\mathcal{R}_{\\text{EHL}}\\|_2^2 + \\|\\mathcal{R}_{\\text{Paris}}\\|_2^2 ] + \\lambda_{\\text{thermo}} (1 - \\alpha_B) \\|\\mathcal{R}_{\\text{Brayton}}\\|_2^2 + \\lambda_{\\text{mono}} \\|\\max(0, d\\hat{y}/dt)\\|_2^2",\n',
    '        eq_num="(5)"\n',
    '    )\n',
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"where $\\alpha_B \\in \\{0, 1\\}$ is a dataset indicator ($\\alpha_B = 1$ for PRONOSTIA bearings, $\\alpha_B = 0$ for C-MAPSS turbofans) "\n',
    '        r"and $\\lambda_{\\text{PDE}} = 0.1, \\lambda_{\\text{thermo}} = 0.05, \\lambda_{\\text{mono}} = 1.0$ are adaptive Pareto loss penalty weights."\n',
    '    )\n',
    '\n'
]
lines[sec24_h:sec3_sep] = new_sec24_lines
print("[PASS] Section 2.4 replaced with HPC Station 24/30 and adiabatic Clausius-Duhem law")

# 6. Section 3.2: Mode Flattening & 78.6%
sec32_h = [i for i, l in enumerate(lines) if '3.2 Tucker Tensor Spectral Factorization' in l][0]
eq78_comment = [i for i, l in enumerate(lines[sec32_h:sec32_h+20], sec32_h) if '# Equations (7-8)' in l][0]

lines[sec32_h+1:eq78_comment] = [
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"To break the prohibitive $\\mathcal{O}(K_\\phi K_t d_v^2)$ parameter scaling of full-rank FNO, we first flatten the two-dimensional Fourier "\n',
    '        r"wavenumber pair $(k_\\phi, \\omega)$ into a joint spectral mode index $m \\in \\{1, \\dots, M\\}$ with $M = K_\\phi K_t = 384$, reshaping "\n',
    '        r"$\\mathcal{R}^l$ into a 3-way complex tensor $\\mathcal{R}^l \\in \\mathbb{C}^{M \\times d_v \\times d_v}$, and apply a mode-asymmetric "\n',
    '        r"Tucker-3 decomposition with ranks $R_1 = 8, R_2 = 16, R_3 = 16$:"\n',
    '    )\n',
    '\n'
]

p_after_eq78 = [i for i, l in enumerate(lines[sec32_h:sec32_h+30], sec32_h) if 'spectral parameters by 78.4%' in l][0]
lines[p_after_eq78] = lines[p_after_eq78].replace('78.4%', '78.6%')
print("[PASS] Section 3.2 mode flattening and 78.6% updated")

# 7. Section 4.2: Conformal Coverage and Eq (12)
sec42_h = [i for i, l in enumerate(lines) if '4.2 Adaptive Asymmetric Conformal Quantile' in l][0]
fig5_insert = [i for i, l in enumerate(lines[sec42_h:sec42_h+40], sec42_h) if '# Insert Figure 5' in l][0]

new_sec42_block = [
    '    add_heading_styled(doc, "4.2 Adaptive Asymmetric Conformal Quantile Regression (AA-CQR)", level=2)\n',
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"To guarantee finite-sample coverage under non-stationary, non-exchangeable degradation drift while heavily penalizing hazardous late failure "\n',
    '        r"over-predictions ($\\beta_{\\text{late}} = 1.0, \\beta_{\\text{early}} = 2.5$), we weight calibration residuals $E_i$ with exponential temporal "\n',
    '        r"decay weights $w_i \\propto \\gamma_{\\text{cal}}^{T_{\\text{cal}} - t_i}$ ($\\gamma_{\\text{cal}} = 0.98$). Following non-exchangeable conformal "\n',
    '        r"theory [24], this bounds miscoverage by $\\mathbb{P}(y \\notin \\mathcal{C}_{1-\\alpha}(x)) \\le \\alpha + \\sum_i w_i d_{\\text{TV}}(Z_i, Z_{\\text{test}})$, "\n',
    '        r"where the total-variation drift term $\\sum_i w_i d_{\\text{TV}}$ is suppressed online by Latent EKI parameter synchronization (Section 4.1), "\n',
    '        r"maintaining empirical coverage $\\ge 95.0\\%$ across accelerated wear regimes:"\n',
    '    )\n',
    '    \n',
    '    # Equation (12) in Native Word Math\n',
    '    add_equation_block_omml(\n',
    '        doc,\n',
    '        r"E_i = \\max\\left( \\frac{q_{\\alpha/2}(x_i) - y_i}{\\beta_{\\text{early}}}, \\frac{y_i - q_{1-\\alpha/2}(x_i)}{\\beta_{\\text{late}}} \\right), \\quad \\mathcal{C}_{1-\\alpha}(x) = [q_{\\alpha/2}(x) - \\beta_{\\text{early}} \\tilde{Q}_{1-\\alpha}, \\; q_{1-\\alpha/2}(x) + \\beta_{\\text{late}} \\tilde{Q}_{1-\\alpha}]",\n',
    '        eq_num="(12)"\n',
    '    )\n',
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"where $\\tilde{Q}_{1-\\alpha}$ is the $w_i$-weighted empirical $(1 - \\alpha)$-quantile of $\\{E_i\\}$ on the calibration split."\n',
    '    )\n',
    '\n'
]
lines[sec42_h:fig5_insert] = new_sec42_block
print("[PASS] Section 4.2 conformal total-variation drift bound and Eq. (12) updated")

# 8. Section 4.3: CMDP Eq (12b) and cost breakdown
sec43_h = [i for i, l in enumerate(lines) if '4.3 Prescriptive CMDP Closed-Loop' in l][0]
eq12b_comment = [i for i, l in enumerate(lines[sec43_h:sec43_h+40], sec43_h) if '# Life extension equation in Native Word Math' in l][0]
fig10_insert = [i for i, l in enumerate(lines[sec43_h:sec43_h+50], sec43_h) if '# Insert Figure 10' in l][0]

new_sec43_block = [
    '    # Life extension equation in Native Word Math\n',
    '    add_equation_block_omml(\n',
    '        doc,\n',
    '        r"\\text{RUL}_{\\text{extended}} = \\text{RUL}_{\\text{lower}} \\cdot (1 - \\kappa_{\\text{eff}} |\\Delta\\Omega_{\\text{shaft}}(\\%)|)^{-m} \\cdot (1 - \\eta_{\\text{film}})",\n',
    '        eq_num="(12b)"\n',
    '    )\n',
    '    add_paragraph_with_math(\n',
    '        doc,\n',
    '        r"where $m = 3.2$ and $\\eta_{\\text{film}} = 0.041$ accounts for EHL film-thinning at $|\\Delta\\Omega_{\\text{shaft}}| = 12.0\\%$. "\n',
    '        r"The CMDP minimizes expected discounted lifecycle cost $J_{\\text{CMDP}} = \\mathbb{E}\\left[\\sum_t \\gamma_d^t (c_{\\text{prod}} |\\Delta\\Omega_{\\text{shaft}}(t)| + c_{\\text{PM}} \\mathbf{1}_{\\text{PM}} + c_{\\text{CM}} \\mathbf{1}_{\\text{fail}})\\right]$ "\n',
    '        r"subject to the conformal safety constraint $\\mathbb{P}(\\text{RUL}_t < \\text{RUL}_{\\text{min}}) \\le \\alpha$, parameterized by standard "\n',
    '        r"industrial aero/turbine cost ratios ($c_{\\text{CM}} / c_{\\text{PM}} = 5.0$ unplanned-to-planned maintenance penalty and linear throughput "\n',
    '        r"opportunity cost $c_{\\text{prod}} = 0.15 c_{\\text{PM}}$ per 10% speed derating [8, 10]). At the Pareto-optimal operating point "\n',
    '        r"$|\\Delta\\Omega_{\\text{shaft}}| = 12.0\\%$ (Figure 10), Eq. (12b) yields a +34.0% net bearing life extension (after accounting for a "\n',
    '        r"−4.1% EHL partial film-thinning penalty) and a 48.0% net lifecycle maintenance cost reduction by eliminating unplanned catastrophic "\n',
    '        r"failures while deferring scheduled overhauls."\n',
    '    )\n',
    '\n'
]
lines[eq12b_comment:fig10_insert] = new_sec43_block
print("[PASS] Section 4.3 CMDP cost function, Eq. (12b), and parameters updated")

# 9. Section 5.1: Training hyperparameter details
sec51_h = [i for i, l in enumerate(lines) if '5.1 Benchmark Setup and Comparative' in l][0]
p_sec51 = [i for i, l in enumerate(lines[sec51_h:sec51_h+20], sec51_h) if 'official NASA Asymmetric Scoring Function' in l][0]
lines[p_sec51] = (
    '        r"bearing dataset (17 bearings across 3 load/speed conditions). All models are trained for 120 epochs using AdamW (initial learning rate "\n'
    '        r"$1 \\times 10^{-3}$ with cosine annealing, weight decay $1 \\times 10^{-4}$, batch size 64, and sliding window length $L = 30$ cycles for "\n'
    '        r"C-MAPSS / 2,048 samples for PRONOSTIA) with a 20% held-out calibration split for AA-CQR. Point-estimate predictions are evaluated via "\n'
    '        r"Root Mean Squared Error (RMSE) and the official NASA Asymmetric Scoring Function $S$:"\n'
)
print("[PASS] Section 5.1 training hyperparameters (120 epochs, AdamW) updated")

# 10. Figure 4 Caption
fig4_c = [i for i, l in enumerate(lines) if 'Figure 4. Multi-condition terminal RUL' in l][0]
fig4_end = [i for i, l in enumerate(lines[fig4_c:fig4_c+10], fig4_c) if 'AA-CQR safety bands' in l][0]
lines[fig4_c:fig4_end+1] = [
    '        r"Figure 4. Multi-condition terminal RUL predictions across 30 canonical reference test profiles (Unit Indices 0–29 aligned by normalized "\n',
    '        r"remaining-life quantiles for visual cross-regime comparison; full 100-, 259-, 100-, and 248-unit test cohort metrics are reported in Table 1) "\n',
    '        r"on NASA C-MAPSS (a) FD001, (b) FD002, (c) FD003, and (d) FD004. Ground-truth targets (piecewise-linearly capped at 125 cycles) are compared "\n',
    '        r"against the unconstrained Bi-LSTM baseline (exhibiting severe unphysical over-prediction spikes up to 158 cycles) and the Proposed LR-PI-FNO "\n',
    '        r"with shaded $95\\%$ AA-CQR safety bands.",\n'
]
print("[PASS] Figure 4 caption updated (125 cap, 158 spikes)")

# 11. Figure 6 Caption
fig6_c = [i for i, l in enumerate(lines) if 'Figure 6. Zero-shot temporal' in l][0]
fig6_end = [i for i, l in enumerate(lines[fig6_c:fig6_c+10], fig6_c) if 'without retraining' in l][0]
lines[fig6_c:fig6_end+1] = [
    '        r"Figure 6. Zero-shot temporal discretization invariance and super-resolution benchmark. Models are trained on a normalized 1.0 Hz reference "\n',
    '        r"query grid (downsampled PRONOSTIA vibration envelopes and continuous-time spline-parameterized C-MAPSS degradation trajectories) and "\n',
    '        r"evaluated zero-shot across 0.1 Hz to 100 Hz query resolutions without retraining, verifying mesh-independent operator convergence.",\n'
]
print("[PASS] Figure 6 caption updated (discretization invariance, spline trajectories)")

# 12. Section 5.2 (Paragraph 1): PRONOSTIA zero-shot split 6.2% vs 5.4%
p_sec52 = [i for i, l in enumerate(lines) if '6-variant ablation suite on the most challenging' in l][0]
lines[p_sec52] = (
    '        r"6-variant ablation suite on the most challenging multi-regime, multi-fault dataset (NASA C-MAPSS FD004) and the strict cross-condition "\n'
    '        r"zero-shot IEEE PRONOSTIA transfer split (trained solely on Condition 1 and tested unseen on Conditions 2–3, explaining the 6.2% zero-shot "\n'
    '        r"MAE in Table 2 vs. the 5.4% standard multi-condition split MAE in Table 1) across 10 random seeds (Table 2). Removing the coupled Reynolds "\n'
)
print("[PASS] Section 5.2 PRONOSTIA 6.2% zero-shot transfer clarification updated")

# 13. Section 6: 78.4% -> 78.6%
p_sec6 = [i for i, l in enumerate(lines) if '78.4% spectral parameter' in l][0]
lines[p_sec6] = lines[p_sec6].replace('78.4%', '78.6%')
print("[PASS] Section 6 78.6% updated")

# 14. Standalone Highlights & Cover letters
hl2_idx = [i for i, l in enumerate(lines[1100:], 1100) if 'Rank-(8,8,8)' in l][0]
lines[hl2_idx] = '        "Mode-asymmetric Rank-(8,16,16) Tucker cuts parameters by 78.6% (<1.8 ms).",\n'
print(f"[PASS] Standalone Highlights updated at line {hl2_idx+1}")

for i in range(1100, len(lines)):
    if 'November 14, 2026' in lines[i]:
        lines[i] = lines[i].replace('November 14, 2026', 'November 16, 2026')
    if 'Tucker decomposition compresses spectral parameters by 78.4%' in lines[i]:
        lines[i] = lines[i].replace('78.4%', '78.6%')
    if 'Tucker tensor decomposition (78.4% parameter reduction)' in lines[i]:
        lines[i] = lines[i].replace('78.4%', '78.6%')

with open(script_path, "w", encoding="utf-8") as f:
    f.writelines(lines)

print(f"\nALL 14 REPLACEMENTS APPLIED AND SAVED TO {script_path}!")
print(f"Final script length: {len(lines)} lines.")
