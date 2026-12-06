from lxml import etree
import latex2mathml.converter

MML2OMML_XSL = r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL"
xslt_doc = etree.parse(MML2OMML_XSL)
transform = etree.XSLT(xslt_doc)

test_exprs = [
    # Eq 4
    r"\eta_{\text{comp}}(t) = \frac{h_{\text{comp,isen}}(t)}{h_{\text{comp,actual}}(t)} = \frac{T_{24} \left[ \left( \frac{P_{30}}{P_{24}} \right)^{\frac{\gamma - 1}{\gamma}} - 1 \right]}{T_{30} - T_{24}}",
    # Eq 4b
    r"\mathcal{R}_{\text{Brayton}}(t) := \dot{s}_{\text{gen}}(t) = c_p \ln\left(\frac{T_{30}}{T_{24}}\right) - R_{\text{gas}} \ln\left(\frac{P_{30}}{P_{24}}\right) \ge 0, \quad \frac{d\eta_{\text{comp}}}{dt} \le 0",
    # Eq 5
    r"\mathcal{L}_{\text{total}}(\theta) = \mathcal{L}_{\text{RUL}}(\hat{y}, y) + \lambda_{\text{PDE}} \left[ \alpha_B \|\mathcal{R}_{\text{EHL}}\|_2^2 + \|\mathcal{R}_{\text{Paris}}\|_2^2 \right] + \lambda_{\text{thermo}} (1 - \alpha_B) \|\mathcal{R}_{\text{Brayton}}\|_2^2 + \lambda_{\text{mono}} \left\| \max\left(0, \frac{d\hat{y}}{dt}\right) \right\|_2^2",
    # Eq 12
    r"E_i = \max\left( \frac{q_{\alpha/2}(x_i) - y_i}{\beta_{\text{early}}}, \frac{y_i - q_{1-\alpha/2}(x_i)}{\beta_{\text{late}}} \right), \quad \mathcal{C}_{1-\alpha}(x) = \left[ q_{\alpha/2}(x) - \beta_{\text{early}} \tilde{Q}_{1-\alpha}, \; q_{1-\alpha/2}(x) + \beta_{\text{late}} \tilde{Q}_{1-\alpha} \right]",
    # Eq 12b
    r"\text{RUL}_{\text{extended}} = \text{RUL}_{\text{lower}} \cdot (1 - \kappa_{\text{eff}} |\Delta\Omega_{\text{shaft}}(\%)|)^{-m} \cdot (1 - \eta_{\text{film}})",
    # Eq 13
    r"S = \sum_{i=1}^N s_i, \quad \text{where } s_i = \begin{cases} \exp(-d_i / 13) - 1, & d_i < 0 \\ \exp(d_i / 10) - 1, & d_i \ge 0 \end{cases}, \quad d_i = \hat{y}_i - y_i",
    # Drift bound
    r"\mathbb{P}(y \notin \mathcal{C}_{1-\alpha}(x)) \le \alpha + \sum_i w_i d_{\text{TV}}(Z_i, Z_{\text{test}})",
    # CMDP
    r"J_{\text{CMDP}} = \mathbb{E}\left[\sum_t \gamma_d^t (c_{\text{prod}} |\Delta\Omega_{\text{shaft}}(t)| + c_{\text{PM}} \mathbf{1}_{\text{PM}} + c_{\text{CM}} \mathbf{1}_{\text{fail}})\right]",
    r"\mathbb{P}(\text{RUL}_t < \text{RUL}_{\text{min}}) \le \alpha",
    # Tensor mode
    r"m \in \{1, \dots, M\}",
    r"M = K_\phi K_t = 384",
    r"\mathcal{R}^l \in \mathbb{C}^{M \times d_v \times d_v}",
    r"(k_\phi, \omega)",
    # Hyperparams
    r"1 \times 10^{-3}",
    r"1 \times 10^{-4}",
    r"L = 30",
    # EHL clarifying
    r"[p(\phi, t), h(\phi, t), T(\phi, t)]^T",
    r"v_L(\phi, t)"
]

all_passed = True
for expr in test_exprs:
    try:
        mathml = latex2mathml.converter.convert(expr)
        mathml_tree = etree.fromstring(mathml.encode('utf-8'))
        omml_tree = transform(mathml_tree)
        root = omml_tree.getroot()
        if 'oMath' in root.tag:
            pass
        else:
            print(f"FAILED (no oMath): {expr}")
            all_passed = False
    except Exception as e:
        print(f"ERROR: {expr} -> {e}")
        all_passed = False

if all_passed:
    print(f"ALL {len(test_exprs)} NEW OMML EXPRESSIONS CONVERTED PERFECTLY!")
