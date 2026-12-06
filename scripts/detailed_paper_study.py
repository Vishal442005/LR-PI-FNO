import os
import re
from pdfminer.high_level import extract_text

papers = [
    ('RESS_2021_Fusing_physics_based_and_deep_learning_W3008011500.pdf', 'Chao et al. (RESS 2021) - Fusing Physics & Deep Learning'),
    ('RESS_2023_Dynamic_predictive_maintenance_for_multiple_components_W4321769020.pdf', 'Mitici et al. (RESS 2023) - Dynamic Maintenance & Turbofan RUL'),
    ('RESS_2023_A_metric_for_assessing_and_optimizing_W4387492920.pdf', 'Kamariotis et al. (RESS 2023) - Maintenance Optimization Metric'),
    ('IEEE_TIM_2022_Dual_Aspect_Self_Attention_Based_on_W3173407600.pdf', 'Zhang et al. (IEEE TIM 2022) - Dual-Aspect Attention RUL'),
    ('MSSP_2023_Controlled_physics_informed_data_generation_for_W4366190830.pdf', 'Xiong et al. (MSSP 2023) - Controlled Physics Data Generation'),
    ('MSSP_2023_Uncertainty_quantification_in_machine_learning_for_W4387762676.pdf', 'Nemani et al. (MSSP 2023) - Uncertainty Quantification Tutorial'),
    ('MSSP_2024_Classifier_guided_neural_blind_deconvolution_A_W4401046592.pdf', 'Liao et al. (MSSP 2024) - Classifier-Guided Denoising & Bearing Diagnosis'),
    ('IEEE_TIM_2020_Domain_Adversarial_Transfer_Network_for_Cross_W3031466690.pdf', 'Chen et al. (IEEE TIM 2020) - Domain Adversarial Rotary Machinery'),
    ('IEEE_TIM_2023_Deep_Transfer_Learning_for_Bearing_Fault_W4321016476.pdf', 'Chen et al. (IEEE TIM 2023) - Deep Transfer Learning for Bearing Fault')
]

papers_dir = r"E:\Phara+dosage+loop\research3\papers"
output_file = r"E:\Phara+dosage+loop\research3\literature_study_findings.md"

with open(output_file, "w", encoding="utf-8") as out:
    out.write("# Deep Comparative Literature Analysis: Representation, Figures, and Impact\n\n")
    out.write("This study analyzes the visual representations, structural workflows, figure designs, and presentation paradigms from benchmark papers published in **Reliability Engineering & System Safety (RESS)**, **IEEE Transactions on Instrumentation and Measurement (TIM)**, and **Mechanical Systems and Signal Processing (MSSP)**.\n\n")

    for p_name, display_title in papers:
        fpath = os.path.join(papers_dir, p_name)
        if not os.path.exists(fpath):
            continue
            
        print(f"Processing {display_title}...", flush=True)
        text = extract_text(fpath)
        
        out.write(f"## {display_title}\n")
        out.write(f"- **Filename**: `{p_name}`\n")
        
        # Abstract extraction
        m_abs = re.search(r"Abstract[—:\-\s](.*?)(?=Index Terms|Keywords|1\.\s+Introduction|I\.\s+INTRODUCTION|\n\n\n)", text, re.DOTALL | re.IGNORECASE)
        if m_abs:
            abs_text = " ".join(m_abs.group(1).split())
            out.write(f"- **Abstract Summary**: {abs_text[:400]}...\n\n")
            
        # Figures
        fig_caps = re.findall(r"((?:Fig\.|Figure)\s*\d+[\.:][^\n\r]+(?:\n[^\n\r]+){1,3})", text, re.IGNORECASE)
        seen_f = set()
        out.write("### Figures & Visual Presentation\n")
        for fc in fig_caps:
            fc_clean = " ".join(fc.split())
            m = re.search(r"(?:Fig\.|Figure)\s*(\d+)", fc_clean, re.IGNORECASE)
            if m:
                fnum = int(m.group(1))
                if fnum not in seen_f and fnum < 35:
                    seen_f.add(fnum)
                    out.write(f"- **Figure {fnum}**: {fc_clean}\n")
                    
        # Tables
        tbl_caps = re.findall(r"((?:Table|TABLE)\s+[IVXLCDM\d]+[\.:][^\n\r]+(?:\n[^\n\r]+)?)", text, re.IGNORECASE)
        seen_t = set()
        out.write("\n### Tables & Benchmark Structure\n")
        for tc in tbl_caps:
            tc_clean = " ".join(tc.split())
            m = re.search(r"(?:Table|TABLE)\s+([IVXLCDM\d]+)", tc_clean, re.IGNORECASE)
            if m:
                tid = m.group(1)
                if tid not in seen_t:
                    seen_t.add(tid)
                    out.write(f"- **Table {tid}**: {tc_clean}\n")
                    
        out.write("\n---\n\n")

print(f"All done! Written to {output_file}", flush=True)
