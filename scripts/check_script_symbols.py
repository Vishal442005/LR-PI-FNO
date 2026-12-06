with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'[A-Za-z]+_(?:curl|cal|dot|hat|bar|tilde|EHL|Paris|gen|mono|PDE|thermo|shaft|vib|spall|norm|lift|lower|upper|early|late|paris)[A-Za-z0-9]*', text)
print("Matches in script:", set(matches))
