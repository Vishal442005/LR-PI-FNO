import re

paths = [
    r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex",
    r"E:\Phara+dosage+loop\research3\manuscript\main.tex"
]

for p in paths:
    with open(p, "r", encoding="utf-8") as f:
        t = f.read()

    # 1. Reynolds / Dowson-Higginson / Hamrock
    t = re.sub(
        r"1D circumferential Reynolds equation with Barus piezo-viscosity.*?:",
        r"1D circumferential Reynolds equation with Barus-Dowson-Higginson elastohydrodynamic lubrication relations \\cite{dowson1966numerical, hamrock1977isothermal}:",
        t
    )

    # 2. Paris
    t = re.sub(
        r"modified stochastic Paris--Erdogan law.*?:",
        r"modified stochastic Paris--Erdogan crack growth law \\cite{paris1963critical}:",
        t
    )

    # 3. Tucker
    t = re.sub(
        r"Tucker tensor decomposition.*?:",
        r"Tucker tensor decomposition \\cite{tucker1966mathematical, kolda2009tensor, de2000multilinear}:",
        t
    )

    # 4. EKI
    t = re.sub(
        r"Latent Ensemble Kalman Inversion \(EKI\) algorithm.*?:",
        r"Latent Ensemble Kalman Inversion (EKI) algorithm \\cite{iglesias2013ensemble, chada2020tikhonov}:",
        t
    )

    # 5. Conformal
    t = re.sub(
        r"Conformal Quantile Regression \(A-CQR\)\}\\n.*?we",
        r"Conformal Quantile Regression (A-CQR)}\nTo provide distribution-free, finite-sample statistical guarantees against hazardous late-failure over-predictions, we extend Conformal Quantile Regression (CQR) \\cite{romano2019conformalized, angelopoulos2021gentle, vovk2005algorithmic, barber2023conformal}. We",
        t
    )

    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
    print(f"Updated citations in {p}")
