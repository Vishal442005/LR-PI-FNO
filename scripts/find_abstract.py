import os

with open(r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, l in enumerate(lines[:450]):
    if "abstract" in l.lower() or "keywords" in l.lower():
        print(f"{i+1}: {l.strip()[:100]}")
