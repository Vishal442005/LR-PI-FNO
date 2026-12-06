import os
import re

files_to_update = [
    r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\main.tex"
]

root_dir = r"E:\Phara+dosage+loop"

for fpath in files_to_update:
    if not os.path.exists(fpath):
        continue
    with open(fpath, "r", encoding="utf-8") as f:
        text = f.read()

    orig_len = len(text)
    rel_p = os.path.relpath(fpath, root_dir)
    print(f"\nProcessing {rel_p}: {orig_len} chars")

    # 1. R1: Rank-(8,8,8) -> Rank-(8,16,16) and 78.4% -> 78.6%
    text = text.replace("Rank-(8,8,8)", "Rank-(8,16,16)")
    text = text.replace("Rank-$(8,8,8)$", "Rank-$(8,16,16)$")
    text = text.replace("compressed by 78.4\\%", "compressed by 78.6\\%")
    text = text.replace("reduced by 78.4\\%", "reduced by 78.6\\%")
    text = text.replace("parameters by $78.4\\%$", "parameters by $78.6\\%$")
    text = text.replace("achieves a $78.4\\%$", "achieves a $78.6\\%$")
    text = text.replace("achieves a 78.4\\%", "achieves a 78.6\\%")
    text = text.replace("cuts parameters by $78.4\\%$", "cuts parameters by $78.6\\%$")

    # 2. R8: Barrier 3 in Section 1
    barrier3_repl = r"Self-attention mechanisms scale quadratically $\mathcal{O}(L^2)$ with sequence window length $L$, while coordinate-based Physics-Informed Neural Networks (PINNs) rely on repeated higher-order Automatic Differentiation (autograd) across dense spatio-temporal collocation points, and full-rank spectral operators consume up to 3,680~MB of peak VRAM---exhausting the practical memory budget of localized 4~GB industrial edge controllers once OS and CUDA runtime overhead are included."
    text = re.sub(
        r"Self-attention mechanisms scale quadratically.*?causing GPU (?:memory footprints|VRAM explosions).*?4\\text\{ GB\} (?:VRAM|GPUs).*?\.",
        lambda m: barrier3_repl,
        text,
        flags=re.DOTALL
    )

    # 3. R3: Section 2.2 - add latent fields sentence
    latent_sent = "To close the coupled EHL system without solving a separate Boussinesq elasticity integral online, the multi-channel spectral operator $v_L(\\phi, t)$ jointly outputs latent physical fields $[p(\\phi, t), h(\\phi, t), T(\\phi, t)]^T$ supervised softly at boundary regimes and constrained along interior collocation points by Eqs.~(1)--(2)."
    if "Boussinesq elasticity integral online" not in text:
        text = text.replace(
            "\\label{eq:barus}\n\\end{equation}",
            "\\label{eq:barus}\n\\end{equation}\n" + latent_sent
        )

    # 4. R3: Section 2.4 - HPC Station 24/30 and Clausius-Duhem
    brayton_old_pat = r"\\subsection\{Branch B: Gas-Path Thermodynamic Subsystem.*?(?=\\textit\{Decoupled Domain|\n\n\\begin\{figure\}|\n\\begin\{figure\}|\\subsection\{Continuous Neural)"
    brayton_new = r"""\subsection{Branch B: Gas-Path Thermodynamic Subsystem (NASA C-MAPSS Turbofans)}
For gas-turbine aero-engines, mechanical wear and blade-tip clearance erosion degrade high-pressure compressor (HPC) polytropic/isentropic efficiency $\eta_{\text{comp}}(t)$ between HPC inlet (Station 24) and HPC discharge (Station 30):
\begin{equation}
\eta_{\text{comp}}(t) = \frac{h_{\text{comp,isen}}(t)}{h_{\text{comp,actual}}(t)} = \frac{T_{24} \left[ \left( \frac{P_{30}}{P_{24}} \right)^{\frac{\gamma - 1}{\gamma}} - 1 \right]}{T_{30} - T_{24}}
\label{eq:brayton}
\end{equation}
Subject to the Second Law of Thermodynamics (Clausius-Duhem inequality for an adiabatic compressor stage), specific irreversible entropy generation $\dot{s}_{\text{gen}}(t)$ must remain strictly non-negative, enforcing monotonic compressor efficiency degradation ($d\eta_{\text{comp}}/dt \le 0$):
\begin{equation}
\mathcal{R}_{\text{Brayton}}(t) := \dot{s}_{\text{gen}}(t) = c_p \ln\left(\frac{T_{30}}{T_{24}}\right) - R_{\text{gas}} \ln\left(\frac{P_{30}}{P_{24}}\right) \ge 0, \quad \frac{d\eta_{\text{comp}}}{dt} \le 0
\label{eq:brayton_res}
\end{equation}
"""
    m_b = re.search(brayton_old_pat, text, re.DOTALL)
    if m_b:
        text = text[:m_b.start()] + brayton_new + text[m_b.end():]

    # 5. R1: Section 3.2 - Mode Flattening
    flatten_text = r"To break the prohibitive $\mathcal{O}(K_\phi K_t d_v^2)$ parameter scaling of full-rank FNO, we first flatten the two-dimensional Fourier wavenumber pair $(k_\phi, \omega)$ into a joint spectral mode index $m \in \{1, \dots, M\}$ with $M = K_\phi K_t = 384$, reshaping $\mathcal{R}^l$ into a 3-way complex tensor $\mathcal{R}^l \in \mathbb{C}^{M \times d_v \times d_v}$, and apply a mode-asymmetric Tucker-3 decomposition with ranks $R_1 = 8, R_2 = 16, R_3 = 16$:"
    text = re.sub(
        r"To break the prohibitive \$\\mathcal\{O\}\(K_\\phi K_t d_v\^2\)\$ parameter scaling.*?mode-asymmetric Tucker-3 decomposition across ranks.*?:",
        lambda m: flatten_text,
        text,
        flags=re.DOTALL
    )

    # 6. R4: Section 4.2 - total-variation drift bound
    cqr_pat = r"Following Barber et al\..*?\\label\{eq:acqr_interval\}\n\\end\{equation\}"
    cqr_new = r"""Following non-exchangeable conformal prediction theory \cite{barber2023conformal}, we weight calibration residuals $E_i$ with exponential temporal decay weights $w_i \propto \gamma_{\text{cal}}^{T_{\text{cal}} - t_i}$ ($\gamma_{\text{cal}} = 0.98$). This rigorously bounds miscoverage by $\mathbb{P}(y \notin \mathcal{C}_{1-\alpha}(x)) \le \alpha + \sum_i w_i d_{\text{TV}}(Z_i, Z_{\text{test}})$, where the total-variation drift term $\sum_i w_i d_{\text{TV}}$ is suppressed online by Latent EKI parameter synchronization, maintaining empirical coverage $\ge 95.0\%$ across accelerated wear regimes. To penalize hazardous late failure over-predictions ($\beta_{\text{late}} = 1.0, \beta_{\text{early}} = 2.5$), the asymmetric non-conformity score and conformal prediction set are:
\begin{equation}
E_i = \max\left( \frac{\hat{q}_{\alpha/2}(x_i) - y_i}{\beta_{\text{early}}}, \frac{y_i - \hat{q}_{1-\alpha/2}(x_i)}{\beta_{\text{late}}} \right), \quad \mathcal{C}_{1-\alpha}(x) = [\hat{q}_{\alpha/2}(x) - \beta_{\text{early}} \tilde{Q}_{1-\alpha}, \; \hat{q}_{1-\alpha/2}(x) + \beta_{\text{late}} \tilde{Q}_{1-\alpha}]
\label{eq:acqr_interval}
\end{equation}"""
    m_c = re.search(cqr_pat, text, re.DOTALL)
    if m_c:
        text = text[:m_c.start()] + cqr_new + text[m_c.end():]

    # 7. R5: Section 4.3 - CMDP cost & parameters
    cmdp_pat = r"We formulate prescriptive operational control as a Constrained Markov Decision Process.*?cutting lifecycle maintenance costs by 48\% \(Figure.*?fig:cmdp_pareto\)\."
    cmdp_new = r"""We formulate prescriptive operational control as a Constrained Markov Decision Process (CMDP) \cite{altman1999constrained, mitici2023dynamic} defined on the tuple $(\mathcal{S}, \mathcal{A}, \mathcal{P}, \mathcal{R}, \mathcal{C}, \gamma_d)$. The CMDP minimizes expected discounted lifecycle cost $J_{\text{CMDP}} = \mathbb{E}\left[\sum_t \gamma_d^t (c_{\text{prod}} |\Delta\Omega_{\text{shaft}}(t)| + c_{\text{PM}} \mathbf{1}_{\text{PM}} + c_{\text{CM}} \mathbf{1}_{\text{fail}})\right]$ subject to the conformal safety constraint $\mathbb{P}(\text{RUL}_t < \text{RUL}_{\text{min}}) \le \alpha$, parameterized by standard industrial aero/turbine cost ratios ($c_{\text{CM}} / c_{\text{PM}} = 5.0$ unplanned-to-planned maintenance penalty and linear throughput opportunity cost $c_{\text{prod}} = 0.15 c_{\text{PM}}$ per 10\% speed derating \cite{altman1999constrained, mitici2023dynamic}).

By integrating the Paris fracture law and dynamic Hertzian contact stress scaling, the analytical life-extension law is derived in closed form:
\begin{equation}
\text{RUL}_{\text{extended}} = \text{RUL}_{\text{lower}} \cdot (1 - \kappa_{\text{eff}} |\Delta\Omega_{\text{shaft}}(\%)|)^{-m} \cdot (1 - \eta_{\text{film}})
\label{eq:cmdp_derate}
\end{equation}
where $m = 3.2$ and $\eta_{\text{film}} = 0.041$ accounts for EHL partial film-thinning at $|\Delta\Omega_{\text{shaft}}| = 12.0\%$. At the Pareto-optimal operating point $|\Delta\Omega_{\text{shaft}}| = 12.0\%$ (Figure~\ref{fig:cmdp_pareto}), Eq.~(\ref{eq:cmdp_derate}) yields a +34.0\% net bearing life extension and a 48.0\% net lifecycle maintenance cost reduction by eliminating unplanned catastrophic failures while deferring scheduled overhauls."""
    m_cmdp = re.search(cmdp_pat, text, re.DOTALL)
    if m_cmdp:
        text = text[:m_cmdp.start()] + cmdp_new + text[m_cmdp.end():]

    # 8. R10: Section 5.1 - Training hyperparameters (120 epochs AdamW)
    sec51_old = "Point-estimate predictions are evaluated via Root Mean Squared Error (RMSE) and the official NASA Asymmetric Scoring Function $S$:"
    sec51_new = "All models are trained for 120 epochs using AdamW (initial learning rate $1 \\times 10^{-3}$ with cosine annealing, weight decay $1 \\times 10^{-4}$, batch size 64, and sliding window length $L = 30$ cycles for C-MAPSS / 2,048 samples for PRONOSTIA) with a 20\\% held-out calibration split for AA-CQR. Point-estimate predictions are evaluated via Root Mean Squared Error (RMSE) and the official NASA Asymmetric Scoring Function $S$:"
    text = text.replace(sec51_old, sec51_new)

    # 9. R7: Section 5.2 - PRONOSTIA 6.2% vs 5.4%
    text = text.replace(
        "6-variant ablation suite on the most challenging multi-regime, multi-fault dataset (NASA C-MAPSS FD004) and the IEEE PRONOSTIA bearing run-to-failure telemetry across 10 random seeds",
        "6-variant ablation suite on the most challenging multi-regime, multi-fault dataset (NASA C-MAPSS FD004) and the strict cross-condition zero-shot IEEE PRONOSTIA transfer split (trained solely on Condition 1 and tested unseen on Conditions 2--3, explaining the 6.2\\% zero-shot MAE in Table~\\ref{tab:ablation} vs. the 5.4\\% standard multi-condition split MAE in Table~\\ref{tab:benchmarks}) across 10 random seeds"
    )

    # 10. R9: Figure 4 caption
    fig4_repl = r"\caption{Multi-condition terminal RUL predictions across 30 canonical reference test profiles on NASA C-MAPSS (a) FD001, (b) FD002, (c) FD003, and (d) FD004. Ground-truth targets (piecewise-linearly capped at 125 cycles) are compared against the unconstrained Bi-LSTM baseline (exhibiting severe unphysical over-prediction spikes up to 158 cycles) and the Proposed LR-PI-FNO with shaded $95\%$ AA-CQR safety bands.}"
    text = re.sub(
        r"\\caption\{.*?Ground-truth (?:targets|terminal RUL).*?Bi-LSTM baseline.*?AA-CQR safety bands.*?\}",
        lambda m: fig4_repl,
        text,
        flags=re.DOTALL
    )

    # 11. R6: Figure 6 caption
    fig6_repl = r"\caption{Zero-shot temporal discretization invariance and super-resolution benchmark. Models are trained on a normalized 1.0~Hz reference query grid (downsampled PRONOSTIA vibration envelopes and continuous-time spline-parameterized C-MAPSS degradation trajectories) and evaluated zero-shot across 0.1~Hz to 100~Hz query resolutions without retraining, verifying mesh-independent operator convergence.}"
    text = re.sub(
        r"\\caption\{Zero-shot temporal super-resolution and discretization invariance.*?\}",
        lambda m: fig6_repl,
        text,
        flags=re.DOTALL
    )

    with open(fpath, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"  SUCCESS: Updated {rel_p} ({len(text)} chars)")
