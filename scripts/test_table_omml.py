import docx
from docx.shared import Pt, Inches, RGBColor
from lxml import etree
import latex2mathml.converter

MML2OMML_XSL = r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL"
xslt_doc = etree.parse(MML2OMML_XSL)
transform = etree.XSLT(xslt_doc)

def latex_to_omml(latex_expr):
    mathml = latex2mathml.converter.convert(latex_expr)
    mathml_tree = etree.fromstring(mathml.encode('utf-8'))
    omml_tree = transform(mathml_tree)
    omml_root = omml_tree.getroot()
    return omml_root

doc = docx.Document()
tbl = doc.add_table(rows=2, cols=2)

cell = tbl.cell(0, 0)
cell.text = "" # clear
p = cell.paragraphs[0]
r = p.add_run("Ablation: ")
omml = latex_to_omml(r"\lambda_{\text{PDE}} = 0")
p._p.append(omml)

doc.save(r"E:\Phara+dosage+loop\research3\scripts\test_tbl_omml.docx")
print("Saved test_tbl_omml.docx successfully!")
