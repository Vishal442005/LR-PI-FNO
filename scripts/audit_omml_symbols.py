import os
import sys
import docx
from lxml import etree
import re

w_ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
m_ns = 'http://schemas.openxmlformats.org/officeDocument/2006/math'

doc_path = r'E:\Phara+dosage+loop\research3\submission_docx\Main_Manuscript_RESS.docx'
doc = docx.Document(doc_path)
xml_str = doc._element.xml
root = etree.fromstring(xml_str.encode('utf-8'))

omath_elements = root.xpath('//m:oMath', namespaces={'m': m_ns})
omath_para_elements = root.xpath('//m:oMathPara', namespaces={'m': m_ns})

print(f"Total <m:oMath> elements: {len(omath_elements)}")
print(f"Total <m:oMathPara> elements: {len(omath_para_elements)}")

# Check non-math text runs across paragraphs and tables
non_math_runs = []
for p in root.xpath('//w:p', namespaces={'w': w_ns}):
    # within this p, gather w:r/w:t that are NOT inside m:oMath
    for child in p:
        if child.tag == f'{{{w_ns}}}r':
            for t in child.xpath('.//w:t', namespaces={'w': w_ns}):
                if t.text:
                    non_math_runs.append(t.text)

full_non_math = " ".join(non_math_runs)

patterns = [
    (r'S_curl', 'S_curl'),
    (r'S_cal', 'S_cal'),
    (r'R_EHL', 'R_EHL'),
    (r'S_dot', 'S_dot'),
    (r'_curl', '_curl'),
    (r'_cal', '_cal'),
    (r'\\mathcal', r'\mathcal'),
    (r'\\dot', r'\dot'),
    (r'\\phi', r'\phi'),
    (r'\\alpha', r'\alpha'),
    (r'\\beta', r'\beta'),
    (r'\\gamma', r'\gamma'),
    (r'\\frac', r'\frac'),
    (r'\\sum', r'\sum'),
    (r'\\int', r'\int'),
    (r'\\mathbf', r'\mathbf'),
    (r'\$', '$ delimiter'),
    (r'd\u03b7_comp/dt', 'Greek dη_comp/dt (unicode raw text)'),
    (r'dη_comp/dt', 'Greek dη_comp/dt'),
    (r'dη', 'dη'),
    (r'd\u03b7', 'dη unicode'),
    (r'\bEHL\b', 'EHL'),
    (r'Paris', 'Paris'),
    (r'Degradation rate', 'Degradation rate'),
]

report = []
report.append("=== AUDIT OF NON-MATH RUNS FOR LINGERING RAW MATH / LATEX ===")
for pat, desc in patterns:
    matches = list(re.finditer(pat, full_non_math))
    if matches:
        report.append(f"[{desc}]: FOUND {len(matches)} occurrences")
        for m in matches[:3]:
            start = max(0, m.start() - 40)
            end = min(len(full_non_math), m.end() + 40)
            snippet = full_non_math[start:end].replace('\n', ' ')
            report.append(f"    Context: ...{snippet}...")
    else:
        report.append(f"[{desc}]: 0 occurrences (CLEAN)")

# Now inspect what's INSIDE the oMath elements
report.append("\n=== SAMPLE OF OMML ELEMENTS IN MANUSCRIPT ===")
for i, om in enumerate(omath_elements[:15]):
    # Extract text inside oMath
    texts = om.xpath('.//m:t/text()', namespaces={'m': m_ns})
    math_text = "".join(texts)
    report.append(f"oMath #{i+1}: '{math_text}'")

if len(omath_elements) > 15:
    report.append(f"... and {len(omath_elements) - 15} more oMath elements")

# Also check tables
table_cells_text = []
for tbl in doc.tables:
    for row in tbl.rows:
        for cell in row.cells:
            table_cells_text.append(cell.text)
full_tables_text = " ".join(table_cells_text)

report.append("\n=== AUDIT OF TABLES FOR LINGERING RAW MATH / LATEX ===")
for pat, desc in patterns:
    matches = list(re.finditer(pat, full_tables_text))
    if matches:
        report.append(f"[Table - {desc}]: FOUND {len(matches)} occurrences")
        for m in matches[:3]:
            start = max(0, m.start() - 40)
            end = min(len(full_tables_text), m.end() + 40)
            snippet = full_tables_text[start:end].replace('\n', ' ')
            report.append(f"    Context: ...{snippet}...")
    else:
        report.append(f"[Table - {desc}]: 0 occurrences (CLEAN)")

with open(r'E:\Phara+dosage+loop\research3\scripts\audit_omml_results.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(report))

print("Audit completed. Results saved to audit_omml_results.txt")
