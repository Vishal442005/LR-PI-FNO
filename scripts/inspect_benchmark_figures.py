import json
import sys

def p(s):
    sys.stdout.buffer.write((s + "\n").encode("utf-8", "replace"))

with open(r"E:\Phara+dosage+loop\research3\literature_paper_analysis.json", "r", encoding="utf-8") as f:
    data = json.load(f)

for item in data:
    if any(k in item["filename"] for k in ["RESS_2021_Fusing", "RESS_2023_Dynamic", "RESS_2023_A_metric", "IEEE_TIM_2022_Dual", "MSSP_2023_Uncertainty", "MSSP_2023_Controlled"]):
        p("="*75)
        p(f"{item['journal']} ({item['year']}) - {item['filename']}")
        p(f"Title: {item['title'][:100]}")
        p(f"Figures ({len(item['figures'])}):")
        for fig in item["figures"]:
            p(f"   Fig {fig['num']}: {fig['caption'][:130]}...")
        p(f"Tables ({len(item['tables'])}):")
        for tbl in item["tables"]:
            p(f"   Table {tbl['id']}: {tbl['caption'][:100]}...")

