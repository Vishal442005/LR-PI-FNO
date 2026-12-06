import re

with open(r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex", "r", encoding="utf-8") as f:
    text = f.read()

secs = re.findall(r'\\(section|subsection|subsubsection)\{([^}]+)\}', text)
print("Sections in main_elsevier.tex:")
for level, title in secs:
    print(f"  {level}: {title}")
