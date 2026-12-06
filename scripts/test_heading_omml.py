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
h = doc.add_paragraph(style='Heading 2')
parts = "3.3 Exact Frequency-Domain Sobolev Gradients ($j\\omega$)".split("$")
for idx, part in enumerate(parts):
    if idx % 2 == 0:
        if part:
            r = h.add_run(part)
            r.font.name = "Times New Roman"
            r.font.size = Pt(12)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0x0C, 0x23, 0x40)
    else:
        if part:
            omml = latex_to_omml(part)
            h._p.append(omml)

doc.save(r"E:\Phara+dosage+loop\research3\scripts\test_heading_omml.docx")
print("Saved test_heading_omml.docx successfully!")
