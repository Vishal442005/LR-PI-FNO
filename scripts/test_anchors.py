with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines: {len(lines)}")

# Let's verify line 372 (0-indexed: 371)
print("371:", repr(lines[371]))
assert 'Rank-(8,8,8)' in lines[371]

# Line 400 (0-indexed: 399)
print("399:", repr(lines[399]))
assert '78.4%' in lines[399]

# Barrier 3: lines around 472
b3_idx = [i for i, l in enumerate(lines) if '3. Prohibitive Memory' in l][0]
print(f"Barrier 3 bold_prefix at line {b3_idx+1}:", repr(lines[b3_idx]))

# Eq (2) at line 569
eq2_idx = [i for i, l in enumerate(lines) if 'eq_num="(2)"' in l][0]
print(f"Eq 2 at line {eq2_idx+1}:", repr(lines[eq2_idx]))

# Section 2.4: line around 600
sec24_idx = [i for i, l in enumerate(lines) if '2.4 Brayton Cycle Thermodynamic' in l][0]
print(f"Sec 2.4 heading at line {sec24_idx+1}:", repr(lines[sec24_idx]))

# Section 3.2: line around 667
sec32_idx = [i for i, l in enumerate(lines) if '3.2 Tucker Tensor Spectral Factorization' in l][0]
print(f"Sec 3.2 heading at line {sec32_idx+1}:", repr(lines[sec32_idx]))

# Section 4.2: line around 742
sec42_idx = [i for i, l in enumerate(lines) if '4.2 Adaptive Asymmetric Conformal Quantile' in l][0]
print(f"Sec 4.2 heading at line {sec42_idx+1}:", repr(lines[sec42_idx]))

# Section 4.3: line around 771
sec43_idx = [i for i, l in enumerate(lines) if '4.3 Prescriptive CMDP Closed-Loop' in l][0]
print(f"Sec 4.3 heading at line {sec43_idx+1}:", repr(lines[sec43_idx]))

# Section 5.1: line around 808
sec51_idx = [i for i, l in enumerate(lines) if '5.1 Benchmark Setup and Comparative' in l][0]
print(f"Sec 5.1 heading at line {sec51_idx+1}:", repr(lines[sec51_idx]))

# Fig 4: around 864
fig4_idx = [i for i, l in enumerate(lines) if 'Figure4_RunToFailure' in l][0]
print(f"Fig 4 at line {fig4_idx+1}:", repr(lines[fig4_idx]))

# Fig 6: around 874
fig6_idx = [i for i, l in enumerate(lines) if 'Figure6_SuperResolution' in l][0]
print(f"Fig 6 at line {fig6_idx+1}:", repr(lines[fig6_idx]))

# Sec 5.2: around 891
sec52_idx = [i for i, l in enumerate(lines) if '5.2 Ablation Study and Performance' in l][0]
print(f"Sec 5.2 heading at line {sec52_idx+1}:", repr(lines[sec52_idx]))

# Sec 6: around 1021
sec6_idx = [i for i, l in enumerate(lines) if '6. Conclusion and Future Directions' in l][0]
print(f"Sec 6 heading at line {sec6_idx+1}:", repr(lines[sec6_idx]))

# Standalone Highlights: around 1122
hl_idx = [i for i, l in enumerate(lines[1100:], 1100) if 'Rank-(8,8,8)' in l][0]
print(f"Standalone highlights at line {hl_idx+1}:", repr(lines[hl_idx]))

print("\nAll anchors verified with 100% precision!")
