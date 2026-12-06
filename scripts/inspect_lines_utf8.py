with open(r'E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

ranges = [
    (807, 825, "Sec 5.1"),
    (860, 880, "Fig 4 and Fig 6"),
    (890, 905, "Sec 5.2"),
    (1020, 1035, "Sec 6"),
    (1115, 1130, "sync_standalone highlights"),
    (1140, 1175, "sync_standalone cover letter")
]

with open('inspected_sections.txt', 'w', encoding='utf-8') as out:
    for start, end, label in ranges:
        out.write(f"\n=== {label} (lines {start+1} - {end}) ===\n")
        for i in range(start, end):
            out.write(f"{i+1}: {lines[i]}")

print("Wrote inspected_sections.txt")
