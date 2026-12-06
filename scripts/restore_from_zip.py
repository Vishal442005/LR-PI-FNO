import zipfile

with zipfile.ZipFile(r"E:\Phara+dosage+loop\research3\research3_submission_package.zip", "r") as z:
    # 1. Restore submission_TIM/main.tex
    tim_content = z.read("submission_TIM/main.tex")
    with open(r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex", "wb") as f:
        f.write(tim_content)
    print("Restored submission_TIM/main.tex from zip (bytes:", len(tim_content), ")")

    # 2. Restore manuscript/elsarticle/main_elsevier.tex
    els_content = z.read("manuscript/elsarticle/main_elsevier.tex")
    with open(r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex", "wb") as f:
        f.write(els_content)
    print("Restored manuscript/elsarticle/main_elsevier.tex from zip (bytes:", len(els_content), ")")

    # 3. Restore manuscript/main.tex
    man_content = z.read("manuscript/main.tex")
    with open(r"E:\Phara+dosage+loop\research3\manuscript\main.tex", "wb") as f:
        f.write(man_content)
    print("Restored manuscript/main.tex from zip (bytes:", len(man_content), ")")
