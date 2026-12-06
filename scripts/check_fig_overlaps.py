import fitz

def check_pdf(path):
    print("=" * 60)
    print("Checking overlaps in:", path)
    doc = fitz.open(path)
    page = doc[0]
    blocks = page.get_text('blocks')
    overlaps = []
    for i in range(len(blocks)):
        b1 = fitz.Rect(blocks[i][:4])
        for j in range(i + 1, len(blocks)):
            b2 = fitz.Rect(blocks[j][:4])
            inter = b1 & b2
            if not inter.is_empty and inter.get_area() > 1.0:
                overlaps.append((blocks[i][4].strip(), blocks[j][4].strip(), inter.get_area()))

    print(f"Total blocks: {len(blocks)}, Overlaps: {len(overlaps)}")
    for t1, t2, a in overlaps:
        print(f"  Overlap ({a:.1f} pt^2): '{t1[:30]}' vs '{t2[:30]}'")
    return len(overlaps)

if __name__ == "__main__":
    check_pdf(r"E:\Phara+dosage+loop\research3\figures\Figure1_Architecture_Schematic.pdf")
