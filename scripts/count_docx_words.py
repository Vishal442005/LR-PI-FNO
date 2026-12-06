import docx

doc = docx.Document(r"E:\Phara+dosage+loop\research3\submission_docx\Main_Manuscript_RESS_2.docx")
words = sum(len(p.text.split()) for p in doc.paragraphs)
print(f"Main_Manuscript_RESS_2.docx paragraph words: {words}")
tbl_words = sum(len(c.text.split()) for t in doc.tables for r in t.rows for c in r.cells)
print(f"Main_Manuscript_RESS_2.docx table words: {tbl_words}")
print(f"Total words: {words + tbl_words}")
