fpath = "research3/scripts/apply_master_dropin_replacements_omml.py"
with open(fpath, "r", encoding="utf-8") as f:
    text = f.read()

target = 'os.path.join(RESEARCH3_DIR, "submission_latex", "figures")'
replacement = 'os.path.join(RESEARCH3_DIR, "submission_latex", "figures"),\n        os.path.join(RESEARCH3_DIR, "manuscript", "figures")'

if target in text:
    text = text.replace(target, replacement)
    with open(fpath, "w", encoding="utf-8") as f:
        f.write(text)
    print("SUCCESS: Added manuscript/figures to sync_figures_across_directories!")
else:
    print("Target not found!")
