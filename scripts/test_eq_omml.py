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

equations = {
    "(1a)": r"a_{\text{bearing}}(\phi, t) = [ u_{\text{spall}}(\phi, t), A_{\text{BPFO}}(t), \Omega_{\text{shaft}}(t), F_{\text{radial}}(t) ]^T, \quad a_{\text{turbine}}(\phi, t) = (W_{\text{lift}} z_{\text{norm}}(t)) \otimes [1, \cos\phi, \sin\phi, \dots, \cos(K_\phi \phi), \sin(K_\phi \phi)]^T",
    "(1)": r"\mathcal{R}_{\text{EHL}}(\phi, t) := \frac{\partial}{\partial \phi} \left[ \frac{\rho h^3}{12 \eta(T, p)} \frac{\partial p}{\partial \phi} \right] - \frac{\Omega_{\text{shaft}}}{2} \frac{\partial(\rho h)}{\partial \phi} - \frac{\partial(\rho h)}{\partial t} = 0",
    "(2)": r"\eta(T, p) = \eta_0 \exp\left[ \alpha_p p - \beta_T (T - T_0) \right]",
    "(3)": r"\mathcal{R}_{\text{Paris}}(t) := \frac{da(t)}{dt} - f_{\text{load}} \cdot C_{\text{paris}} \left[ Y \cdot \Delta\sigma_{\text{Hertz}}(p, t) \sqrt{\pi a(t)} \right]^m = 0, \quad \frac{da(t)}{dt} \ge 0 \quad \forall t \ge 0",
    "(4)": r"\eta_{\text{comp}}(t) = \frac{(P_{30}(t)/P_{24}(t))^{(\gamma-1)/\gamma} - 1}{(T_{30}(t)/T_{24}(t)) - 1}, \quad \frac{d\eta_{\text{comp}}(t)}{dt} \le 0",
    "(4b)": r"\mathcal{L}_{\text{total}}(\theta) = \mathcal{L}_{\text{RUL}}(\hat{y}, y) + \lambda_{\text{PDE}} \left( \alpha_B \|\mathcal{R}_{\text{EHL}}\|_2^2 + \|\mathcal{R}_{\text{Paris}}\|_2^2 \right) + \lambda_{\text{thermo}} (1 - \alpha_B) \|\mathcal{R}_{\text{Brayton}}\|_2^2 + \lambda_{\text{mono}} \left\| \max\left(0, \frac{d\hat{y}}{dt}\right) \right\|_2^2",
    "(5)": r"v_{l+1}(\phi, t) = \sigma\left( W_l v_l(\phi, t) + \mathcal{F}^{-1} [ \mathcal{R}_l \cdot (\mathcal{F} v_l)(k_\phi, \omega) ](\phi, t) \right)",
    "(6)": r"\mathcal{R}_l(m, c_{\text{in}}, c_{\text{out}}) = \sum_{r_1=1}^{R_1} \sum_{r_2=1}^{R_2} \sum_{r_3=1}^{R_3} \mathcal{G}_{r_1, r_2, r_3}^{(l)} \cdot U_{m, r_1}^{(1,l)} \cdot U_{c_{\text{in}}, r_2}^{(2,l)} \cdot U_{c_{\text{out}}, r_3}^{(3,l)}",
    "(7–8)": r"\mathcal{F}\left( \frac{\partial^n v}{\partial t^n} \right)(k_\phi, \omega) = (j\omega)^n \cdot \mathcal{F}(v)(k_\phi, \omega), \quad \mathcal{F}\left( \frac{\partial^m v}{\partial \phi^m} \right)(k_\phi, \omega) = (j k_\phi)^m \cdot \mathcal{F}(v)(k_\phi, \omega)",
    "(9)": r"\theta_{t+1}^{(j)} = \theta_t^{(j)} + C_{\theta y}^t ( C_{yy}^t + \Sigma_{\text{sensor}} )^{-1} \left[ y_{t+1} + \epsilon_t^{(j)} - \mathcal{M}(\theta_t^{(j)}) \right]",
    "(10–11)": r"E_i = \max\left\{ \frac{q_{\alpha/2}(x_i) - y_i}{\beta_{\text{early}}}, \frac{y_i - q_{1-\alpha/2}(x_i)}{\beta_{\text{late}}} \right\}, \quad \mathcal{C}_{1-\alpha}(x) = \left[ q_{\alpha/2}(x) - \beta_{\text{early}} \tilde{Q}_{1-\alpha}, \; q_{1-\alpha/2}(x) + \beta_{\text{late}} \tilde{Q}_{1-\alpha} \right]",
    "(12)": r"\text{RUL}_{\text{extended}} = \text{RUL}_{\text{lower}} \cdot \left[ \frac{1}{(1 - 0.008 |\Delta\Omega_{\text{shaft}}(\%)|)^{3.2}} \right]",
    "(13)": r"S = \sum_{i=1}^N s_i, \quad \text{where } s_i = \begin{cases} \exp(-d_i / 13) - 1, & d_i < 0 \\ \exp(d_i / 10) - 1, & d_i \ge 0 \end{cases}, \quad d_i = \hat{y}_i - y_i"
}

for num, eq in equations.items():
    try:
        omml = latex_to_omml(eq)
        print(f"SUCCESS converting {num}: tag={omml.tag}")
    except Exception as e:
        print(f"FAILED converting {num}: {e}")
