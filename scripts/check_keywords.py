import re

with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    text = f.read()

keywords = ['S_curl', 'S_cal', 'S_dot', 'R_EHL', 'Paris-Erdogan', '_curl', '_cal']

for kw in keywords:
    matches = [m.start() for m in re.finditer(re.escape(kw), text)]
    print(f"Keyword '{kw}': {len(matches)} occurrences")
    for pos in matches:
        start = max(0, pos - 40)
        end = min(len(text), pos + 40)
        snippet = text[start:end].replace('\n', ' ')
        print(f"    Context: ...{snippet}...")
