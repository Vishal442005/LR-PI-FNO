with open(r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

# Replace lines 810 to 816
# Let's inspect line indices around 810
for i in range(805, 820):
    if "Table 1." in lines[i]:
        idx_t1_line = i
        break

print(f"Table 1. is at line {idx_t1_line+1}")
# Fix lines around idx_t1_line
new_t1_block = [
    "    add_table_title(\n",
    "        doc,\n",
    '        "Table 1.",\n',
    '        "Quantitative Performance Benchmark Across All Four NASA C-MAPSS Subsets (FD001-FD004) and IEEE PRONOSTIA Bearings Under Edge Laptop GPU Constraints (NVIDIA RTX 2050, 4 GB VRAM, Mean \u00b1 SD over 10 Seeds; * indicates p < 0.001 vs. Full-Rank FNO)."\n',
    "    )\n"
]

# Find where table1_data starts
for j in range(idx_t1_line, idx_t1_line + 10):
    if "table1_data = [" in lines[j]:
        idx_t1_data = j
        break

print(f"table1_data is at line {idx_t1_data+1}")
# Replace from idx_t1_line - 2 (add_table_title) to idx_t1_data
lines = lines[:idx_t1_line - 2] + new_t1_block + ["\n"] + lines[idx_t1_data:]

with open(r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py", "w", encoding="utf-8") as f:
    f.writelines(lines)
print("Fixed Table 1 call in master script.")
