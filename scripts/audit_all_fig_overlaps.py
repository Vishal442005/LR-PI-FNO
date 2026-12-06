import fitz
import os

def check_all_figures():
    fig_dir = r"E:\Phara+dosage+loop\research3\figures"
    pdf_files = sorted([f for f in os.listdir(fig_dir) if f.endswith(".pdf")])
    print(f"Auditing {len(pdf_files)} PDF figures for text overlaps, overflows, and minimum font sizes...\n")

    all_passed = True
    for f in pdf_files:
        path = os.path.join(fig_dir, f)
        doc = fitz.open(path)
        page = doc[0]
        page_rect = page.rect
        blocks = page.get_text('blocks')
        
        # 1. Check overlaps
        overlaps = []
        for i in range(len(blocks)):
            b1 = fitz.Rect(blocks[i][:4])
            for j in range(i + 1, len(blocks)):
                b2 = fitz.Rect(blocks[j][:4])
                inter = b1 & b2
                if not inter.is_empty and inter.get_area() > 0.5:
                    t1 = blocks[i][4].strip().replace('\n', ' ')
                    t2 = blocks[j][4].strip().replace('\n', ' ')
                    overlaps.append((t1, t2, inter.get_area()))

        # 2. Check overflows outside page bounds
        overflows = []
        for i in range(len(blocks)):
            b1 = fitz.Rect(blocks[i][:4])
            if (b1.x0 < page_rect.x0 - 1.0 or b1.y0 < page_rect.y0 - 1.0 or
                b1.x1 > page_rect.x1 + 1.0 or b1.y1 > page_rect.y1 + 1.0):
                t1 = blocks[i][4].strip().replace('\n', ' ')
                overflows.append((t1, b1))

        # 3. Check minimum font size across all spans
        min_fs = 999.0
        min_text = ""
        text_dict = page.get_text("dict")
        for b in text_dict.get("blocks", []):
            for l in b.get("lines", []):
                for s in l.get("spans", []):
                    txt = s.get("text", "").strip()
                    if txt:
                        fs = s.get("size", 999.0)
                        if fs < min_fs:
                            min_fs = fs
                            min_text = txt

        failed = bool(overlaps or overflows)
        if failed:
            all_passed = False
        status = f"FAILED ({len(overlaps)} overlaps, {len(overflows)} overflows)" if failed else "PASSED (0 overlaps, 0 overflows)"
        print(f"[{status}] {f} | Blocks: {len(blocks)} | Min Font: {min_fs:.1f} pt ('{min_text[:20]}')")
        for t1, t2, a in overlaps[:5]:
            print(f"    - Overlap ({a:.1f} pt^2): '{t1[:35]}' <--> '{t2[:35]}'")
        for t1, b1 in overflows[:5]:
            print(f"    - Overflow: '{t1[:35]}' rect={b1} vs page={page_rect}")

    print("\nOverall Audit:", "ALL PASSED" if all_passed else "ISSUES DETECTED")

if __name__ == "__main__":
    check_all_figures()
