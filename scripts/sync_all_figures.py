"""
Synchronize all 10 figures (PDF and PNG) from research3/figures to all other 6 target directories
using byte-identical copy (shutil.copyfile), guaranteeing 100% identical MD5 checksums.
"""
import os
import shutil
import hashlib

BASE_DIR = r"E:\Phara+dosage+loop\research3"
SRC_DIR = os.path.join(BASE_DIR, "figures")

TARGET_DIRS = [
    os.path.join(BASE_DIR, "submission_docx", "figures"),
    os.path.join(BASE_DIR, "submission_elseiver", "figures"),
    os.path.join(BASE_DIR, "submission_elsevier", "figures"),
    os.path.join(BASE_DIR, "submission_TIM", "figures"),
    os.path.join(BASE_DIR, "manuscript", "figures"),
    os.path.join(BASE_DIR, "submission_latex", "figures")
]

def sync_figures():
    files = [f for f in os.listdir(SRC_DIR) if f.endswith(".pdf") or f.endswith(".png")]
    print(f"Syncing {len(files)} files to {len(TARGET_DIRS)} target directories...")

    for f in sorted(files):
        src_path = os.path.join(SRC_DIR, f)
        for tdir in TARGET_DIRS:
            os.makedirs(tdir, exist_ok=True)
            dst_path = os.path.join(tdir, f)
            shutil.copyfile(src_path, dst_path)

    # Re-verify checksums
    print("\nVerifying MD5 checksum uniformity across all 7 directories:")
    all_dirs = [SRC_DIR] + TARGET_DIRS
    mismatches = 0
    for f in sorted(files):
        h_src = hashlib.md5(open(os.path.join(SRC_DIR, f), "rb").read()).hexdigest()
        for d in TARGET_DIRS:
            dst = os.path.join(d, f)
            h_dst = hashlib.md5(open(dst, "rb").read()).hexdigest()
            if h_dst != h_src:
                print(f"[FAIL] Checksum mismatch for {f} in {d}")
                mismatches += 1

    if mismatches == 0:
        print("[SUCCESS] All 10 figures (PDF & PNG) have 100% IDENTICAL MD5 checksums across all 7 directories!")
    else:
        print(f"[ERROR] Found {mismatches} mismatches!")

if __name__ == "__main__":
    sync_figures()
