import re

def enrich_latex_citations(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    # 1. Section 1 citations
    text = text.replace(
        r"\cite{xiong2023controlled, wang2025survey}",
        r"\cite{xiong2023controlled, wang2025survey, fink2020potential, zio2022prognostics, lei2018machinery}"
    )
    text = text.replace(
        r"and generative operator architectures \cite{liao2024classifier}",
        r"generative operator architectures \cite{liao2024classifier}, and multi-sensor edge intelligence frameworks \cite{liu2023acoustic, zhou2024edge, li2022insitu, xu2023robust, han2021multirate}"
    )
    text = text.replace(
        r"retraining \cite{li2021fourier}.",
        r"retraining \cite{li2021fourier, kovachki2023neural}."
    )
    text = text.replace(
        r"penalize partial differential equation (PDE) residuals in the loss function.",
        r"penalize partial differential equation (PDE) residuals in the loss function \cite{karniadakis2021physics}."
    )
    text = text.replace(
        r"Neural Operators---specifically DeepONet \cite{lu2021learning} and the Fourier Neural Operator (FNO) \cite{li2021fourier}---overcome this by learning mappings between infinite-dimensional function spaces.",
        r"Neural Operators---specifically DeepONet \cite{lu2021learning}, Fourier Neural Operators (FNO) \cite{li2021fourier, kovachki2023neural}, and U-FNO / PINO architectures \cite{wen2022u, goswami2022physics}---overcome this by learning mappings between infinite-dimensional function spaces."
    )

    # 2. Section 2 citations
    text = text.replace(
        r"Variational Mode Decomposition (VMD) \cite{dragomiretskiy2014variational}",
        r"Variational Mode Decomposition (VMD) \cite{dragomiretskiy2014variational}, guided by spectral kurtosis \cite{antoni2006spectral, randall2011rolling} and Hilbert-Huang spectral principles \cite{huang1998empirical}"
    )
    text = text.replace(
        r"1D circumferential Reynolds equation with Barus piezo-viscosity",
        r"1D circumferential Reynolds equation with Barus-Dowson-Higginson elastohydrodynamic lubrication relations \cite{dowson1966numerical, hamrock1977isothermal}"
    )
    text = text.replace(
        r"modified stochastic Paris--Erdogan law:",
        r"modified stochastic Paris--Erdogan crack propagation law \cite{paris1963critical}:"
    )
    text = text.replace(
        r"evaluated on NASA C-MAPSS $1\text{ Hz}$ aero-engine telemetry).",
        r"evaluated on NASA C-MAPSS $1\text{ Hz}$ aero-engine telemetry \cite{saxena2008damage})."
    )

    # 3. Section 3 citations
    text = text.replace(
        r"via a mode-asymmetric Tucker tensor decomposition:",
        r"via a mode-asymmetric Tucker tensor decomposition \cite{tucker1966mathematical, kolda2009tensor, de2000multilinear}:"
    )

    # 4. Section 4 citations
    text = text.replace(
        r"we formulate an online Latent Ensemble Kalman Inversion (EKI) algorithm",
        r"we formulate an online Latent Ensemble Kalman Inversion (EKI) algorithm \cite{iglesias2013ensemble, chada2020tikhonov}"
    )
    text = text.replace(
        r"Conformal Quantile Regression (CQR) \cite{romano2019conformalized}",
        r"Conformal Quantile Regression (CQR) \cite{romano2019conformalized, angelopoulos2021gentle, vovk2005algorithmic}"
    )
    text = text.replace(
        r"beyond exchangeability \cite{barber2023conformal}",
        r"beyond exchangeability \cite{barber2023conformal, angelopoulos2021gentle}"
    )
    text = text.replace(
        r"as a Constrained Markov Decision Process (CMDP)",
        r"as a Constrained Markov Decision Process (CMDP) \cite{altman1999constrained}"
    )

    # 5. Section 5 citations
    text = text.replace(
        r"and IEEE PRONOSTIA bearings",
        r"and IEEE PRONOSTIA bearings \cite{nectoux2012pronostia, wang2020hybrid, wang2020bearing, zhao2023physics}"
    )

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Enriched citations in {filepath}")

enrich_latex_citations(r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex")
enrich_latex_citations(r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex")
enrich_latex_citations(r"E:\Phara+dosage+loop\research3\manuscript\main.tex")
