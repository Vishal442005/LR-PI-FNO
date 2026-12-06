import os
import glob
import re
import json
import time
from pdfminer.high_level import extract_text

papers_dir = r"E:\Phara+dosage+loop\research3\papers"
output_json = r"E:\Phara+dosage+loop\research3\literature_paper_analysis.json"
output_md = r"E:\Phara+dosage+loop\research3\literature_paper_analysis.md"

pdf_files = sorted(glob.glob(os.path.join(papers_dir, "*.pdf")))
print(f"Starting analysis of {len(pdf_files)} papers in {papers_dir}...\n", flush=True)

results = []

for idx, p in enumerate(pdf_files, 1):
    fname = os.path.basename(p)
    t0 = time.time()
    
    paper_info = {
        "filename": fname,
        "title": "",
        "journal": "",
        "year": "",
        "figures": [],
        "tables": [],
        "abstract": "",
        "text_sample": ""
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
        
    try:
        # Extract full text
        full_text = extract_text(p)
        elapsed = time.time() - t0
        
        # Clean text
        lines = [l.strip() for l in full_text.split("\n") if l.strip()]
        
        # Find Title (usually within first 20 lines)
        title_candidates = []
        for l in lines[:25]:
            if len(l) > 15 and not any(kw in l.lower() for kw in ["ieee", "transactions", "elsevier", "journal", "received", "accepted", "volume", "issue", "doi", "issn", "copyright", "available online"]):
                title_candidates.append(l)
        paper_info["title"] = " ".join(title_candidates[:3]) if title_candidates else fname
        
        # Find Abstract
        m_abs = re.search(r"Abstract[—:\-\s](.*?)(?=Index Terms|Keywords|1\.\s+Introduction|I\.\s+INTRODUCTION|\n\n\n)", full_text, re.DOTALL | re.IGNORECASE)
        if m_abs:
            paper_info["abstract"] = " ".join(m_abs.group(1).split())[:600]
            
        # Extract Figure Captions
        # Look for lines starting with 'Fig. X.' or 'Figure X.'
        fig_matches = re.findall(r"((?:Fig\.|Figure)\s*\d+[\.:\s][^\n\r]+(?:\n[^\n\r]+)?)", full_text, re.IGNORECASE)
        seen_fig_nums = set()
        for fm in fig_matches:
            clean_fm = " ".join(fm.split())
            m_num = re.search(r"(?:Fig\.|Figure)\s*(\d+)", clean_fm, re.IGNORECASE)
            if m_num:
                num = int(m_num.group(1))
                if num not in seen_fig_nums and num < 30:
                    seen_fig_nums.add(num)
                    paper_info["figures"].append({"num": num, "caption": clean_fm[:250]})
        paper_info["figures"].sort(key=lambda x: x["num"])
        
        # Extract Table Captions
        tbl_matches = re.findall(r"(TABLE\s+[IVXLCDM\d]+[^\n\r]+(?:\n[^\n\r]+)?)", full_text, re.IGNORECASE)
        seen_tbl_nums = set()
        for tm in tbl_matches:
            clean_tm = " ".join(tm.split())
            m_num = re.search(r"TABLE\s+([IVXLCDM\d]+)", clean_tm, re.IGNORECASE)
            if m_num:
                t_id = m_num.group(1)
                if t_id not in seen_tbl_nums:
                    seen_tbl_nums.add(t_id)
                    paper_info["tables"].append({"id": t_id, "caption": clean_tm[:200]})
                    
        print(f"[{idx}/{len(pdf_files)}] {fname} ({elapsed:.1f}s): {len(paper_info['figures'])} figs, {len(paper_info['tables'])} tables", flush=True)
        
    except Exception as e:
        print(f"[{idx}/{len(pdf_files)}] Error on {fname}: {e}", flush=True)
        
    results.append(paper_info)

with open(output_json, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print(f"\nAll papers processed! Saved to {output_json}", flush=True)
