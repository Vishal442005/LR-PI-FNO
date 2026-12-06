import re

with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    text = f.read()

print("Headings in apply_master_dropin_replacements_omml.py:")
for m in re.finditer(r'add_heading_styled\(doc,\s*"([^"]+)",\s*level=(\d+)\)', text):
    print(f"Level {m.group(2)}: {m.group(1)}")
