import pdfplumber
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

PAPERS_DIR = r"E:\Phara+dosage+loop\research3\papers"

target_files = [
    ("MSSP_2024", "MSSP_2024_Classifier_guided_neural_blind_deconvolution_A_W4401046592.pdf"),
    ("MSSP_2023", "MSSP_2023_Controlled_physics_informed_data_generation_for_W4366190830.pdf"),
    ("MSSP_2025", "MSSP_2025_A_survey_on_graph_neural_networks_W4407960730.pdf"),
    ("RESS_2023_Maint", "RESS_2023_Dynamic_predictive_maintenance_for_multiple_components_W4321769020.pdf"),
    ("RESS_2023_Metric", "RESS_2023_A_metric_for_assessing_and_optimizing_W4387492920.pdf"),
    ("IEEE_TIM_2022", "IEEE_TIM_2022_Dual_Aspect_Self_Attention_Based_on_W3173407600.pdf"),
    ("MSSP_2023_UQ", "MSSP_2023_Uncertainty_quantification_in_machine_learning_for_W4387762676.pdf")
]

def analyze_paper(tag, filename):
    path = os.path.join(PAPERS_DIR, filename)
    print(f"\n=======================================================")
    print(f"Analyzing: [{tag}] {filename}")
    print(f"=======================================================")
    
    with pdfplumber.open(path) as pdf:
        num_pages = len(pdf.pages)
        print(f"Total pages: {num_pages}")
        
        full_text = ""
        for i in range(num_pages):
            t = pdf.pages[i].extract_text() or ""
            full_text += t + "\n"
            
        # Extract section headings
        headings = re.findall(r'\n([0-9]\.[\s\t]+[A-Z][A-Za-z0-9\s,\-–\(\)]{3,40})\n', full_text)
        print("Key Sections:")
        seen = set()
        for h in headings:
            cleaned = re.sub(r'\s+', ' ', h.strip())
            if cleaned not in seen and len(cleaned) < 50:
                seen.add(cleaned)
                print(f"  * {cleaned}")
                
        # Find figures
        fig_captions = re.findall(r'(?:Fig(?:ure)?\.?\s*[0-9]+[.:\s]+[^\n]+)', full_text)
        print(f"Total figure mentions: {len(fig_captions)}")
        print("Key Figures:")
        seen_figs = set()
        for fc in fig_captions:
            fc_clean = re.sub(r'\s+', ' ', fc.strip())
            m = re.match(r'(Fig(?:ure)?\.?\s*[0-9]+)', fc_clean)
            if m:
                fig_num = m.group(1)
                if fig_num not in seen_figs:
                    seen_figs.add(fig_num)
                    # print first 110 chars safe
                    print(f"  - {fc_clean[:110]}")
                    
        # Check datasets used
        datasets = []
        for ds in ["C-MAPSS", "PRONOSTIA", "FEMTO", "CWRU", "IMS", "PHM 2012", "XJTU-SY"]:
            if ds.lower() in full_text.lower():
                datasets.append(ds)
        print("Datasets detected:", datasets)
        
        # Check validation & mathematical components
        math_elements = []
        for me in ["Lyapunov", "Sobolev", "Lipschitz", "Kalman", "Conformal", "Markov", "Pareto", "Fourier", "Reynolds", "Paris", "Tucker"]:
            if me.lower() in full_text.lower():
                math_elements.append(me)
        print("Mathematical / Physical elements detected:", math_elements)

for tag, f in target_files:
    if os.path.exists(os.path.join(PAPERS_DIR, f)):
        analyze_paper(tag, f)
