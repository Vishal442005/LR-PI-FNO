from lxml import etree
import latex2mathml.converter

MML2OMML_XSL = r"C:\Program Files\Microsoft Office\root\Office16\MML2OMML.XSL"
xslt_doc = etree.parse(MML2OMML_XSL)
transform = etree.XSLT(xslt_doc)

test_exprs = [
    # Table headers
    r"\downarrow",
    r"\uparrow",
    r"\%",
    r"R_1, R_2, R_3",
    r"[8, 16, 16]",
    r"1.0\times\text{ (Baseline)}",
    r"2.3\times",
    r"4.66\times\text{ (78.56\%)}",
    r"9.8\times",
    r"\mathcal{R}",
    r"\lambda_{\text{PDE}} = 0",
    r"\lambda_{\text{mono}} = 0",
    # Captions
    r"f_s = 25.6\text{ kHz}",
    r"\mathcal{D} = [0, 2\pi) \times [0, T]",
    r"\phi",
    r"\text{Rank}-(8, 16, 16)",
    r"j\omega",
    r"f_{\text{BPFO}}",
    r"25.6\text{ kHz}",
    r"p(\phi, t)",
    r"\phi \in [0, 2\pi)",
    r"a(t)",
    r"h(t)",
    r"C_{\text{paris}}",
    r"\eta_0",
    r"\Delta\eta_{\text{comp}}",
    r"\alpha\text{-}\lambda",
    r"\alpha = \pm 10\%",
    # Cover letters
    r"P_{30}/P_{24}",
    r"T_{30}/T_{24}",
    r"w_{\text{lower}} = 2.5",
    r"w_{\text{upper}} = 1.0"
]

all_passed = True
for expr in test_exprs:
    try:
        mathml = latex2mathml.converter.convert(expr)
        mathml_tree = etree.fromstring(mathml.encode('utf-8'))
        omml_tree = transform(mathml_tree)
        root = omml_tree.getroot()
        tag = root.tag
        if 'oMath' in tag:
            pass
        else:
            print(f"FAILED (no oMath): {expr} -> {tag}")
            all_passed = False
    except Exception as e:
        print(f"ERROR: {expr} -> {e}")
        all_passed = False

if all_passed:
    print(f"ALL {len(test_exprs)} EXPRESSIONS CONVERTED TO OMML PERFECTLY!")
