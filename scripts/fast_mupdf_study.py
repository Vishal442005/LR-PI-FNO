import os
import glob
import re
import json
import fitz # PyMuPDF

papers_dir = r"E:\Phara+dosage+loop\research3\papers"
output_json = r"E:\Phara+dosage+loop\research3\literature_paper_analysis.json"
output_md = r"E:\Phara+dosage+loop\research3\literature_paper_analysis.md"

pdf_files = sorted(glob.glob(os.path.join(papers_dir, "*.pdf")))
print(f"Fast analyzing {len(pdf_files)} papers in {papers_dir} with PyMuPDF...\n")

results = []

for idx, p in enumerate(pdf_files, 1):
    fname = os.path.basename(p)
    doc = fitz.open(p)
    
    paper_info = {
        "filename": fname,
        "title": "",
        "journal": "",
        "year": "",
        "pages": len(doc),
        "figures": [],
        "tables": [],
        "abstract": "",
        "key_themes": []
    }
    
    if fname.startswith("IEEE_TIM"):
        paper_info["journal"] = "IEEE Transactions on Instrumentation and Measurement (TIM)"
    elif fname.startswith("RESS"):
        paper_info["journal"] = "Reliability Engineering & System Safety (RESS - Elsevier)"
    elif fname.startswith("MSSP"):
        paper_info["journal"] = "Mechanical Systems and Signal Processing (MSSP - Elsevier)"
        
    m_yr = re.search(r"_(20\d\d)_", fname)
    if m_yr:
        paper_info["year"] = m_yr.group(1)
        
    # Extract text from all pages
    full_text = ""
    for page in doc:
        full_text += page.get_text() + "\n"
        
    # First page for title / abstract
    p0_text = doc[0].get_text()
    p0_lines = [l.strip() for l in p0_text.split("\n") if l.strip()]
    
    # Title extraction
    title_candidates = []
    for l in p0_lines[:25]:
        if len(l) > 15 and not any(kw in l.lower() for kw in ["ieee", "transactions", "elsevier", "journal", "received", "accepted", "volume", "issue", "doi", "issn", "copyright", "available online", "all rights reserved"]):
            title_candidates.append(l)
    paper_info["title"] = " ".join(title_candidates[:3]) if title_candidates else fname
    
    # Abstract
    m_abs = re.search(r"Abstract[—:\-\s](.*?)(?=Index Terms|Keywords|1\.\s+Introduction|I\.\s+INTRODUCTION|\n\n\n)", full_text, re.DOTALL | re.IGNORECASE)
    if m_abs:
        paper_info["abstract"] = " ".join(m_abs.group(1).split())[:600]
        
    # Figures
    # Look for lines with Fig. X or Figure X
    fig_matches = re.finditer(r"(?:(?:Fig\.|Figure)\s*(\d+)[\.:\s]\s*([^\n\r]+(?:\n[^\n\r]+){0,2}))", full_text, re.IGNORECASE)
    seen_figs = set()
    for fm in fig_matches:
        fnum = int(fm.group(1))
        cap_body = " ".join(fm.group(2).split())
        if fnum not in seen_figs and fnum < 35:
            seen_figs.add(fnum)
            full_cap = f"Fig. {fnum}: {cap_body}"
            paper_info["figures"].append({"num": fnum, "caption": full_cap[:300]})
    paper_info["figures"].sort(key=lambda x: x["num"])
    
    # Tables
    tbl_matches = re.finditer(r"(?:(?:Table|TABLE)\s+([IVXLCDM\d]+)[\.:\s]\s*([^\n\r]+(?:\n[^\n\r]+)?))", full_text, re.IGNORECASE)
    seen_tbls = set()
    for tm in tbl_matches:
        tid = tm.group(1)
        t_body = " ".join(tm.group(2).split())
        if tid not in seen_tbls:
            seen_tbls.add(tid)
            paper_info["tables"].append({"id": tid, "caption": f"Table {tid}: {t_body}"[:250]})
            
    print(f"[{idx}/{len(pdf_files)}] {fname}: {len(doc)} pages, {len(paper_info['figures'])} figures, {len(paper_info['tables'])} tables")
    results.append(paper_info)
    doc.close()

with open(output_json, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

# Write structured Markdown summary
with open(output_md, "w", encoding="utf-8") as md:
    md.write("# Literature Papers Analysis: Representation Styles, Figure Paradigms, and Best Practices\n\n")
    md.write("Comparative synthesis across **15 peer-reviewed benchmark papers** from **RESS**, **IEEE TIM**, and **MSSP**.\n\n")
    
    for item in results:
        md.write(f"## {item['filename']}\n")
        md.write(f"- **Venue**: {item['journal']} ({item['year']})\n")
        md.write(f"- **Pages**: {item['pages']}\n")
        md.write(f"- **Title**: {item['title']}\n")
        if item['abstract']:
            md.write(f"- **Abstract**: {item['abstract']}\n\n")
            
        md.write(f"### Visual Representations ({len(item['figures'])} Figures)\n")
        for fig in item['figures']:
            md.write(f"- **Fig {fig['num']}**: {fig['caption']}\n")
            
        md.write(f"\n### Tables ({len(item['tables'])} Tables)\n")
        for tbl in item['tables']:
            md.write(f"- **Table {tbl['id']}**: {tbl['caption']}\n")
            
        md.write("\n---\n\n")

print(f"\nCompleted! Saved JSON to {output_json} and Markdown to {output_md}")
