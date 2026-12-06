with open(r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py", "r", encoding="utf-8") as f:
    text = f.read()

text = text.replace(
    "\ndoc.add_paragraph().paragraph_format.space_after = Pt(10)\n",
    "\n    doc.add_paragraph().paragraph_format.space_after = Pt(10)\n"
)

with open(r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py", "w", encoding="utf-8") as f:
    f.write(text)
print("Indented line 850.")
