import docx
from lxml import etree
import re

doc_path = r'E:\Phara+dosage+loop\research3\submission_docx\Main_Manuscript_RESS.docx'
doc = docx.Document(doc_path)
xml_str = doc._element.xml
root = etree.fromstring(xml_str.encode('utf-8'))

w_ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
m_ns = 'http://schemas.openxmlformats.org/officeDocument/2006/math'

# Find all text in w:t that is NOT inside m:oMath
findings = []

greek_pattern = re.compile(r'[\u0370-\u03ff\u1f00-\u1fff]')
math_syms_pattern = re.compile(r'[±×÷≤≥≠≈∂∇∫∑√∝∞∈∉⊂⊃∪∩∧∨∼]')
subscript_pattern = re.compile(r'\b[A-Za-z]+_[A-Za-z0-9]+\b')
caret_pattern = re.compile(r'\b[A-Za-z0-9]+\^[A-Za-z0-9]+\b')
pseudo_words = re.compile(r'\b(curl|cal|hat|dot|bar|tilde|vec|lambda|theta|omega|sigma|tau|phi|eta|beta|alpha|gamma)\b', re.IGNORECASE)

# 1. Paragraphs
for p_idx, p in enumerate(root.xpath('//w:p', namespaces={'w': w_ns})):
    # check if p contains m:oMath
    omaths = p.xpath('.//m:oMath', namespaces={'m': m_ns})
    # collect non-math text in this paragraph
    non_math_runs = []
    for child in p:
        if child.tag == f'{{{w_ns}}}r':
            for t in child.xpath('.//w:t', namespaces={'w': w_ns}):
                if t.text:
                    non_math_runs.append(t.text)
    p_text = "".join(non_math_runs)
    
    # check for greek
    g_matches = greek_pattern.findall(p_text)
    if g_matches:
        findings.append(f"P#{p_idx} GREEK: {set(g_matches)} in: {p_text[:80]}...")
        
    # check for math symbols
    m_matches = math_syms_pattern.findall(p_text)
    # filter out +/- or degrees if standard, but let's see them
    if m_matches:
        findings.append(f"P#{p_idx} MATH_SYM: {set(m_matches)} in: {p_text[:80]}...")
        
    # check for subscript_pattern
    s_matches = subscript_pattern.findall(p_text)
    if s_matches:
        findings.append(f"P#{p_idx} SUBSCRIPT: {s_matches} in: {p_text[:80]}...")
        
    # check for caret_pattern
    c_matches = caret_pattern.findall(p_text)
    if c_matches:
        findings.append(f"P#{p_idx} CARET: {c_matches} in: {p_text[:80]}...")

# 2. Table cells
for t_idx, tbl in enumerate(doc.tables):
    for r_idx, row in enumerate(tbl.rows):
        for c_idx, cell in enumerate(row.cells):
            cell_xml = cell._element.xml
            cell_root = etree.fromstring(cell_xml.encode('utf-8'))
            cell_omaths = cell_root.xpath('.//m:oMath', namespaces={'m': m_ns})
            
            non_math_runs = []
            for child in cell_root.xpath('.//w:p', namespaces={'w': w_ns}):
                for r in child:
                    if r.tag == f'{{{w_ns}}}r':
                        for t in r.xpath('.//w:t', namespaces={'w': w_ns}):
                            if t.text:
                                non_math_runs.append(t.text)
            cell_text = "".join(non_math_runs)
            
            g_matches = greek_pattern.findall(cell_text)
            if g_matches:
                findings.append(f"T#{t_idx+1}[{r_idx},{c_idx}] GREEK: {set(g_matches)} in: {cell_text}")
            m_matches = math_syms_pattern.findall(cell_text)
            if m_matches:
                findings.append(f"T#{t_idx+1}[{r_idx},{c_idx}] MATH_SYM: {set(m_matches)} in: {cell_text}")
            s_matches = subscript_pattern.findall(cell_text)
            if s_matches:
                findings.append(f"T#{t_idx+1}[{r_idx},{c_idx}] SUBSCRIPT: {s_matches} in: {cell_text}")
            c_matches = caret_pattern.findall(cell_text)
            if c_matches:
                findings.append(f"T#{t_idx+1}[{r_idx},{c_idx}] CARET: {c_matches} in: {cell_text}")

with open(r'E:\Phara+dosage+loop\research3\scripts\exhaustive_symbol_scan.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(findings))

print(f"Scan completed. Total findings: {len(findings)}")
