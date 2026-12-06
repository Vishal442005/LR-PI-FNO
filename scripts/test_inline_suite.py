from latex2mathml.converter import convert as latex2mathml
from lxml import etree

xslt_path = r'C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL'
xslt_doc = etree.parse(xslt_path)
transform = etree.XSLT(xslt_doc)

def latex_to_omml(latex_str):
    mml = latex2mathml(latex_str)
    mml_tree = etree.fromstring(mml)
    omml = transform(mml_tree)
    return omml.getroot()

inline_test_list = [
    r"\mathcal{S}",
    r"\mathcal{R}",
    r"\mathcal{R}_{\text{EHL}}",
    r"\mathcal{R}_{\text{Paris}}",
    r"\mathcal{R}_{\text{Brayton}}",
    r"\mathcal{G}_\theta : \mathcal{A} \to \mathcal{U}",
    r"\dot{S}_{\text{gen}} \ge 0",
    r"(\mathcal{S}, \mathcal{A}, \mathcal{P}, \mathcal{R}, \mathcal{C}, \gamma_d)",
    r"\mathcal{C}_{1-\alpha}(x)",
    r"\mathcal{O}(L^2)",
    r"\mathcal{D} = [0, 2\pi) \times [0, T]",
    r"\Omega_{\text{shaft}}",
    r"\phi \in [0, 2\pi)",
    r"p(\phi, t)",
    r"h(\phi, t)",
    r"T(\phi, t)",
    r"a(t)",
    r"\eta(T, p)",
    r"\eta_0",
    r"\alpha_p",
    r"\beta_T",
    r"T_0",
    r"C_{\text{paris}}",
    r"\Delta\sigma_{\text{Hertz}}(p, t)",
    r"\eta_{\text{comp}}(t)",
    r"\eta_{\text{isen}}(t)",
    r"\Delta\eta_{\text{comp}}(t)",
    r"P_{30}, P_{24}",
    r"T_{30}, T_{24}",
    r"\gamma = 1.4",
    r"\hat{u}(\phi, t) = [\hat{p}(\phi, t), \hat{h}(\phi, t), \hat{a}(t), \hat{\eta}_{\text{comp}}(t)]^T",
    r"\hat{y}(t)",
    r"\mathcal{L}_{\text{total}}(\theta)",
    r"\alpha_B \in \{0, 1\}",
    r"(\lambda_{\text{PDE}} = 0.15, \lambda_{\text{thermo}} = 0.10, \lambda_{\text{mono}} = 0.50)",
    r"v_{l+1}(\phi, t)",
    r"W_l v_l(\phi, t)",
    r"\mathcal{F}^{-1}",
    r"k_{\max, \phi} = 8",
    r"k_{\max, t} = 8",
    r"M = 64",
    r"d_v = 64",
    r"\mathcal{R}_l \in \mathbb{C}^{M \times d_v \times d_v}",
    r"\text{Rank}-(R_1, R_2, R_3) = (8, 16, 16)",
    r"\mathcal{G}^{(l)} \in \mathbb{C}^{8 \times 16 \times 16}",
    r"U^{(1,l)}, U^{(2,l)}, U^{(3,l)}",
    r"(j\omega)^n",
    r"(j k_\phi)^m",
    r"\theta_t = [C_{\text{paris}}(t), \eta_0(t), \Delta\eta_{\text{comp}}(t)]^T \in \mathbb{R}^3",
    r"\theta_{t+1}^{(j)}",
    r"\mathcal{M}(\theta_t^{(j)})",
    r"C_{\theta y}^t, C_{yy}^t",
    r"\Sigma_{\text{sensor}}",
    r"E_i",
    r"q_{\alpha/2}",
    r"q_{1-\alpha/2}",
    r"\beta_{\text{early}} = 2.5",
    r"\beta_{\text{late}} = 1.0",
    r"w_i \propto \gamma_{\text{cal}}^{T_{\text{cal}} - t_i}",
    r"\gamma_{\text{cal}} = 0.98",
    r"\mathbb{P}(y \in \mathcal{C}_{1-\alpha}(x)) \ge 1 - \alpha = 95\%",
    r"\tilde{Q}_{1-\alpha}",
    r"\text{RUL}_{\text{lower}}",
    r"\Delta\Omega_{\text{shaft}} \in [0\%, -15\%]",
    r"\text{RUL}_{\text{extended}}",
    r"\kappa_{\text{eff}} = 0.008\ (\%^{-1})",
    r"p_{\text{eff}} = 3.2",
    r"d_i = \hat{y}_i - y_i",
    r"d\hat{a}/dt < 0",
    r"\lambda_{\text{PDE}} = 0",
    r"\lambda_{\text{mono}} = 0",
    r"f_{\text{BPFO}}, f_{\text{BPFI}}",
    r"\alpha = \pm 10\%"
]

all_ok = True
for s in inline_test_list:
    try:
        omml = latex_to_omml(s)
    except Exception as e:
        print(f"FAILED on '{s}': {e}")
        all_ok = False

if all_ok:
    print(f"SUCCESS! All {len(inline_test_list)} inline mathematical expressions converted flawlessly to OMML!")
