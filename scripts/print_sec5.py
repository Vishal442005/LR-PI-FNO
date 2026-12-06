with open(r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex", "r", encoding="utf-8") as f:
    text = f.read()

pos5 = text.find(r"\section{Experimental Validation and Benchmarks}")
pos6 = text.find(r"\section{Conclusion and Future Directions}")
print(text[pos5:pos6])
