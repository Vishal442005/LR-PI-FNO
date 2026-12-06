with open(r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if "p_fn = doc.add_paragraph()" in l:
        idx_fn = i
        break

print(f"p_fn is at line {idx_fn+1}")
# The lines from idx_fn to idx_fn + 6 need exactly 4 spaces of indentation:
fn_lines = [
    "    p_fn = doc.add_paragraph()\n",
    "    p_fn.paragraph_format.space_before = Pt(2)\n",
    "    p_fn.paragraph_format.space_after = Pt(8)\n",
    "    r_fn = p_fn.add_run(\"* Statistically significant improvement over the strongest baseline (Standard Full-Rank FNO) via two-tailed paired Student's t-test (t > 70.0, p < 1e-12) and non-parametric Wilcoxon signed-rank test (W = 0, p = 0.002) across 10 random seeds.\")\n",
    "    r_fn.font.name = 'Times New Roman'\n",
    "    r_fn.font.size = Pt(8.0)\n",
    "    r_fn.font.italic = True\n",
    "    r_fn.font.color.rgb = RGBColor(0x55, 0x55, 0x55)\n"
]

lines = lines[:idx_fn] + fn_lines + lines[idx_fn+8:]

with open(r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py", "w", encoding="utf-8") as f:
    f.writelines(lines)
print("Fixed p_fn indentation in master script.")
