import re

with open(r"E:\Phara+dosage+loop\research3\scripts\update_all_submission_docs.py", "r", encoding="utf-8") as f:
    text = f.read()

# Find headings in update_all_submission_docs.py
headings = re.findall(r'add_heading_styled\(doc,\s*"([^"]+)",\s*level=(\d+)\)', text)
print("Headings in update_all_submission_docs.py:")
for h, l in headings:
    print(f"  Level {l}: {h}")
