import os
import re

script_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py"

with open(script_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Total lines in original file: {len(lines)}")

# 1. Check Section 4.1 figure removal: lines 740 to 750 (0-indexed 740:750)
print("Line 741 to 750:")
for i in range(740, 750):
    print(f"{i+1}: {lines[i]}", end="")

# 2. Check Section 4.2 figure removal: lines 773 to 781
print("\nLine 774 to 781:")
for i in range(773, 781):
    print(f"{i+1}: {lines[i]}", end="")

# 3. Check Section 4.3 figure removal: lines 811 to 819
print("\nLine 812 to 819:")
for i in range(811, 819):
    print(f"{i+1}: {lines[i]}", end="")

# 4. Check Section 5.1 figure removals: lines 893 to 911
print("\nLine 894 to 911:")
for i in range(893, 911):
    print(f"{i+1}: {lines[i]}", end="")

# 5. Check Section 5.2 figure removal: lines 987 to 995
print("\nLine 988 to 995:")
for i in range(987, 995):
    print(f"{i+1}: {lines[i]}", end="")
