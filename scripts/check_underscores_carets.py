import docx
import re

doc = docx.Document(r'E:\Phara+dosage+loop\research3\submission_docx\Main_Manuscript_RESS.docx')

output_lines = []

output_lines.append("--- TABLES INSPECTION ---")
for idx, tbl in enumerate(doc.tables):
    # Check if table has more than 1 column and more than 1 row
    num_rows = len(tbl.rows)
    num_cols = len(tbl.columns)
    output_lines.append(f"\n=== Table {idx+1} ({num_rows}x{num_cols}) ===")
    for row_idx, row in enumerate(tbl.rows):
        cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
        row_str = " | ".join(cells)
        # Check for underscores or carets
        if re.search(r'[_^\\\{\}\$]', row_str):
            output_lines.append(f"Row {row_idx}: {row_str}")

output_lines.append("\n--- PARAGRAPHS WITH RAW UNDERSCORES OR CARETS ---")
for p_idx, p in enumerate(doc.paragraphs):
    text = p.text
    # find words with underscores
    matches = re.findall(r'[A-Za-z0-9\\]+_[A-Za-z0-9\\]+', text)
    if matches:
        output_lines.append(f"P#{p_idx}: {matches} in: {text[:100]}...")

with open(r'E:\Phara+dosage+loop\research3\scripts\tables_and_paragraphs_check.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(output_lines))

print("Check finished.")
