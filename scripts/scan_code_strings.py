import re

with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's inspect all strings passed into:
# add_paragraph_with_math(doc, "...")
# add_heading_styled(doc, "...")
# r_c = p_c.add_run("...")
# table rows

findings = []

# Regex for string literals in python
string_literals = re.findall(r'\"([^\"\\]*(?:\\.[^\"\\]*)*)\"', text)

for s in string_literals:
    if len(s) < 5 or s.startswith("http") or "Directory" in s or "path" in s.lower() or "color" in s.lower():
        continue
    # Let's split s by $
    parts = s.split('$')
    # Check parts outside $ (even indices)
    for idx in range(0, len(parts), 2):
        chunk = parts[idx]
        
        # Check for Greek characters
        greeks = re.findall(r'[\u0370-\u03ff\u1f00-\u1fff]', chunk)
        if greeks:
            findings.append(("GREEK_OUTSIDE_MATH", set(greeks), chunk))
            
        # Check for underscores (potential subscripts)
        subs = re.findall(r'\b[A-Za-z0-9\\]+_[A-Za-z0-9\\]+\b', chunk)
        # filter out python var names or urls or filenames
        subs = [w for w in subs if not (w.endswith('.png') or w.endswith('.docx') or w.endswith('.py') or w.startswith('http') or w in ['add_paragraph_with_math', 'add_heading_styled', 'tbl_data', 'r_idx', 'c_idx', 'cell_xml', 'cell_root', 'p_c', 'r_c', 'doc_path', 'f2_path', 'f3_path', 'f4_path', 'f5_path', 'f6_path', 'f7_path', 'f8_path', 'f9_path', 'f10_path', 'set_cell_background', 'set_cell_margins', 'add_equation_block_omml', 'eq_num', 'bold_prefix', 'border_xml', 'top_border', 'bottom_border', 'cell_pr', 'cell_p', 'run_t1_t', 'run_t2_t', 'run_t3_t', 'table1_data', 'table2_data', 'table3_data', 'shading_elm', 'tcPr', 'tcMar', 'omml_root', 'mathml_tree', 'omml_tree', 'p_c1', 'p_c2', 'p_c3', 'p_c4', 'p_c5', 'p_c6', 'p_c7', 'p_c8', 'p_c9', 'p_c10', 'r_c1', 'r_c2', 'r_c3', 'r_c4', 'r_c5', 'r_c6', 'r_c7', 'r_c8', 'r_c9', 'r_c10', 'p_t1_title', 'p_t2_title', 'p_t3_title'])]
        if subs:
            findings.append(("SUBSCRIPT_OUTSIDE_MATH", subs, chunk))

        # Check for pseudo math strings
        pseudos = re.findall(r'\b[A-Za-z]*(?:curl|cal|dot|hat|bar|tilde)[A-Za-z]*\b', chunk, re.IGNORECASE)
        # filter out normal English words like "calendar", "calculate", "calibrated", "calibration", "dot" (as in dot product), "barrier"
        suspicious_pseudos = [w for w in pseudos if w.lower() not in ['calibration', 'calibrated', 'calibrates', 'calculate', 'calculated', 'calculating', 'recalibration', 'recalibrating', 'recalibrate', 'decay', 'rescaling', 'local', 'focal', 'vocal', 'critical', 'typically', 'physical', 'empirically', 'identical', 'hierarchical', 'symmetrical', 'numerical', 'theoretical', 'dynamical', 'algebraic', 'domain', 'drain', 'dot']]
        if suspicious_pseudos:
            findings.append(("PSEUDO_WORD", suspicious_pseudos, chunk))

with open(r'E:\Phara+dosage+loop\research3\scripts\code_string_scan.txt', 'w', encoding='utf-8') as f:
    for cat, items, chunk in findings:
        f.write(f"[{cat}] {items} in: {chunk}\n")

print(f"Total findings: {len(findings)}")
