import re

with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's find all string literals in the python file
# A simple way is to find doc.add_paragraph, add_paragraph_with_math, add_heading_styled, add_run, etc.
calls = re.findall(r'(add_paragraph_with_math|add_heading_styled|add_run|table\d+_data)\s*\(\s*(?:doc,\s*)?([^\)]+)\)', text, re.DOTALL)

# Let's inspect all strings inside add_paragraph_with_math
math_calls = re.findall(r'add_paragraph_with_math\(\s*doc,\s*(\".*?\"|\'.*?\')\s*\)', text, re.DOTALL)

print(f"Found {len(math_calls)} add_paragraph_with_math calls.")

# In each paragraph, check what is OUTSIDE of $...$
outside_math_issues = []
for idx, call in enumerate(math_calls):
    # strip quotes and line breaks
    p_content = call.strip('\'"').replace('"\n        "', '').replace("'\n        '", "")
    
    # split by $
    parts = p_content.split('$')
    # even parts (0, 2, 4...) are outside math!
    for p_idx in range(0, len(parts), 2):
        chunk = parts[p_idx]
        # Look for suspicious symbols:
        # e.g., Greek characters, standalone single-letter variables like " R ", " S ", " t ", " T ", " x ", " y "
        # or subscripts like S_
        if re.search(r'[\u0370-\u03ff\u1f00-\u1fff]', chunk):
            outside_math_issues.append((idx, "Greek outside math", chunk))
        if re.search(r'\b[A-Za-z]+_[A-Za-z0-9]+\b', chunk):
            # check if it's not a python identifier or URL
            outside_math_issues.append((idx, "Subscript outside math", chunk))
        if re.search(r'\b(curl|cal|dot|hat|tilde|vec)\b', chunk):
            outside_math_issues.append((idx, "Pseudo-math word outside math", chunk))

print(f"Total outside-math issues in body paragraphs: {len(outside_math_issues)}")
for issue in outside_math_issues:
    print(issue[0], issue[1], issue[2][:80])

with open(r'E:\Phara+dosage+loop\research3\scripts\outside_math_audit.txt', 'w', encoding='utf-8') as f:
    for issue in outside_math_issues:
        f.write(f"Para {issue[0]} | {issue[1]}: {issue[2]}\n")

