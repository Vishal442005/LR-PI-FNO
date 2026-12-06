import re

# 1. Fix submission_TIM/main.tex
tim_path = r"E:\Phara+dosage+loop\research3\submission_TIM\main.tex"
with open(tim_path, "r", encoding="utf-8") as f:
    text_tim = f.read()

# In TIM, remove the duplicate Figure 4 before Section 5
# Look for \begin{figure*} ... Figure4_RunToFailure ... \end{figure*} before \section{Experimental Validation
pattern_fig4 = re.compile(r'\\begin\{figure\*\}\[!t\].*?Figure4_RunToFailure.*?' + re.escape(r'\end{figure*}') + r'\s*', re.DOTALL)

# Find all matches
matches = list(pattern_fig4.finditer(text_tim))
print(f"TIM: Found {len(matches)} Figure 4 blocks.")
if len(matches) > 1:
    # Remove the first match (the one before Section 5)
    first_m = matches[0]
    text_tim = text_tim[:first_m.start()] + text_tim[first_m.end():]
    with open(tim_path, "w", encoding="utf-8") as f:
        f.write(text_tim)
    print("TIM: Removed duplicate Figure 4 block.")

# 2. Fix manuscript/elsarticle/main_elsevier.tex
els_path = r"E:\Phara+dosage+loop\research3\manuscript\elsarticle\main_elsevier.tex"
with open(els_path, "r", encoding="utf-8") as f:
    text_els = f.read()

# Fix all figure paths to ../figures/
text_els = re.sub(r'\{figures/(Figure\d+[^}]+)\}', r'{../figures/\1}', text_els)

# Check and remove duplicate Figure 4
pattern_fig4_els = re.compile(r'\\begin\{figure\*?\}\[!t\].*?Figure4_RunToFailure.*?' + re.escape(r'\end{figure*}') + r'\s*', re.DOTALL)
matches_els = list(pattern_fig4_els.finditer(text_els))
print(f"ELS: Found {len(matches_els)} Figure 4 blocks.")
if len(matches_els) > 1:
    first_m = matches_els[0]
    text_els = text_els[:first_m.start()] + text_els[first_m.end():]

with open(els_path, "w", encoding="utf-8") as f:
    f.write(text_els)
print("ELS: Fixed figure paths and removed duplicate Figure 4.")

# 3. Fix manuscript/main.tex
man_path = r"E:\Phara+dosage+loop\research3\manuscript\main.tex"
with open(man_path, "r", encoding="utf-8") as f:
    text_man = f.read()

# manuscript/main.tex is in research3/manuscript/, so figures are in figures/
pattern_fig4_man = re.compile(r'\\begin\{figure\*?\}\[!t\].*?Figure4_RunToFailure.*?' + re.escape(r'\end{figure*}') + r'\s*', re.DOTALL)
matches_man = list(pattern_fig4_man.finditer(text_man))
print(f"MAN: Found {len(matches_man)} Figure 4 blocks.")
if len(matches_man) > 1:
    first_m = matches_man[0]
    text_man = text_man[:first_m.start()] + text_man[first_m.end():]

with open(man_path, "w", encoding="utf-8") as f:
    f.write(text_man)
print("MAN: Removed duplicate Figure 4.")
