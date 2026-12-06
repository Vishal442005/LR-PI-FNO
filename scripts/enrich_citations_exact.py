paths = [
    r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\main.tex"
]

for p in paths:
    with open(p, "r", encoding="utf-8") as f:
        t = f.read()

    # 1. Reynolds / Dowson-Higginson / Hamrock
    t = t.replace(
        r"Reynolds equation with Barus piezo-viscosity:",
        r"Reynolds equation with Barus-Dowson-Higginson elastohydrodynamic lubrication relations \cite{dowson1966numerical, hamrock1977isothermal}:"
    )

    # 2. Paris
    t = t.replace(
        r"modified stochastic Paris--Erdogan law:",
        r"modified stochastic Paris--Erdogan crack growth law \cite{paris1963critical}:"
    )

    # 3. Tucker
    t = t.replace(
        r"mode-asymmetric Tucker tensor decomposition:",
        r"mode-asymmetric Tucker tensor decomposition \cite{tucker1966mathematical, kolda2009tensor, de2000multilinear}:"
    )

    # 4. EKI
    t = t.replace(
        r"Latent Ensemble Kalman Inversion (EKI) filter:",
        r"Latent Ensemble Kalman Inversion (EKI) filter \cite{iglesias2013ensemble, chada2020tikhonov}:"
    )

    # 5. Conformal
    t = t.replace(
        r"we define the asymmetric non-conformity score on calibration set $\mathcal{D}_{\text{cal}}$:",
        r"we build upon Conformal Quantile Regression (CQR) \cite{romano2019conformalized, angelopoulos2021gentle, vovk2005algorithmic, barber2023conformal} and define the asymmetric non-conformity score on calibration set $\mathcal{D}_{\text{cal}}$:"
    )

    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
    print(f"Updated citations in {p}")
