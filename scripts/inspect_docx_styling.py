import docx

doc = docx.Document(r'E:\Phara+dosage+loop\research3\submission_docx\Main_Manuscript_RESS.docx')

lines = []
lines.append("=== CURRENT STYLES SUMMARY ===")
sample_types = {}
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if not text:
        continue
    style = p.style.name
    fonts = set()
    sizes = set()
    colors = set()
    for r in p.runs:
        if r.font.name: fonts.add(r.font.name)
        if r.font.size: sizes.add(r.font.size.pt)
        if r.font.color and r.font.color.rgb: colors.add(str(r.font.color.rgb))
    sample_types[f'P#{i} ({style})'] = (text[:40], fonts, sizes, colors, p.paragraph_format.line_spacing, p.paragraph_format.space_after.pt if p.paragraph_format.space_after else None)

for k, v in list(sample_types.items())[:25]:
    lines.append(f'{k}: text="{v[0]}..." | fonts={v[1]} | sizes={v[2]} | colors={v[3]} | l_spacing={v[4]} | space_after={v[5]}')

# Inspect tables
lines.append("\n=== TABLES SUMMARY ===")
for t_idx, tbl in enumerate(doc.tables):
    if len(tbl.rows) > 1 and len(tbl.columns) > 2:
        lines.append(f"Table #{t_idx+1}: {len(tbl.rows)} rows x {len(tbl.columns)} cols")
        for r_idx in range(min(2, len(tbl.rows))):
            row_runs = []
            for c_idx in range(len(tbl.columns)):
                cell = tbl.cell(r_idx, c_idx)
                for p in cell.paragraphs:
                    for r in p.runs:
                        row_runs.append((r.font.name, r.font.size.pt if r.font.size else None, str(r.font.color.rgb) if r.font.color and r.font.color.rgb else None))
            lines.append(f"  Row {r_idx}: {row_runs[:4]}...")

with open(r'E:\Phara+dosage+loop\research3\scripts\docx_styling_report.txt', 'w', encoding='utf-8') as f:
    f.write("\n".join(lines))

print("Report written to docx_styling_report.txt")
