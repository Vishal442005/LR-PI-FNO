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
        r"obey the 1D transient Reynolds PDE:",
        r"obey the 1D transient Reynolds PDE \cite{dowson1966numerical, hamrock1977isothermal}:"
    )

    # 2. Paris
    t = t.replace(
        r"according to Paris--Erdogan fracture mechanics:",
        r"according to Paris--Erdogan fracture mechanics \cite{paris1963critical}:"
    )

    # 3. Tucker
    t = t.replace(
        r"mode-coupled Tucker decomposition over the joint",
        r"mode-coupled Tucker decomposition \cite{tucker1966mathematical, kolda2009tensor, de2000multilinear} over the joint"
    )

    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
    print(f"Updated citations in {p}")
