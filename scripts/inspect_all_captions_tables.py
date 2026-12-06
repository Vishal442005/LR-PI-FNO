import re

with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    text = f.read()

out = []
# 1. Figure captions
captions = re.findall(r'Figure \d+\.[^\"]+', text)
out.append("=== FIGURE CAPTIONS ===")
for c in captions:
    out.append(c)
    out.append("-" * 50)

# 2. Table definitions
out.append("\n=== TABLES DEFINITIONS ===")
tables = re.findall(r'tbl_data\s*=\s*\[.*?\]', text, re.DOTALL)
for t in tables:
    out.append(t)
    out.append("=" * 50)

# 3. Headings
out.append("\n=== HEADINGS ===")
headings = re.findall(r'add_heading_styled\(doc,\s*[\'\"].*?[\'\"]', text)
for h in headings:
    out.append(h)

with open(r'E:\Phara+dosage+loop\research3\scripts\captions_tables_out.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(out))

print("Saved to captions_tables_out.txt")
