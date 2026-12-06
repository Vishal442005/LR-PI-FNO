with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    code = f.read()

import ast

parsed = ast.parse(code)
found = False
for node in ast.walk(parsed):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        val = node.value
        for i, ch in enumerate(val):
            if ord(ch) < 32 and ch not in ['\n', '\t', '\r']:
                print(f"Control char {ord(ch)} found in string: {repr(val[max(0, i-20):min(len(val), i+20)])}")
                found = True

if not found:
    print("NO OTHER CONTROL CHARS FOUND!")
