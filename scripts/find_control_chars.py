with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    code = f.read()

import ast

parsed = ast.parse(code)
for node in ast.walk(parsed):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        val = node.value
        # Check for control characters like \x07 (bell), \x08 (backspace), \x0c (formfeed)
        for i, ch in enumerate(val):
            if ord(ch) in [7, 8, 12]:
                print(f"Control char {ord(ch)} found in string: {repr(val[:60])}...")
