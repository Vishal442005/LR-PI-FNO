import os

script_path = r"E:\Phara+dosage+loop\research3\scripts\apply_master_dropin_replacements_omml.py"
with open(script_path, "r", encoding="utf-8") as f:
    text = f.read()

old_abstract_block = '''    # Abstract with Native Inline Math (10.5pt Justified)
    add_heading_styled(doc, "Abstract", level=2)
    add_paragraph_with_math(
        doc,
        "High-speed industrial rotating machinery'''

# Find start of abstract
idx_start = text.find('    # Abstract with Native Inline Math (10.5pt Justified)')
idx_kw_end = text.find('    # Section 1: Introduction', idx_start)

new_abstract_and_kw = '''    # Abstract with Native Inline Math (10.5pt Justified)
    add_heading_styled(doc, "Abstract", level=2)
    add_paragraph_with_math(
        doc,
        "High-speed rotating machinery undergoes coupled thermo-mechanical and tribological degradation under non-stationary regimes. "
        "Conventional deep learning models treat degradation as unconstrained black-box regression, frequently predicting unphysical 'self-healing' "
        "spikes under sensor noise and failing under telemetry rate shifts. Conversely, numerical multi-physics solvers are computationally prohibitive "
        "for edge deployment. This paper introduces the Low-Rank Physics-Informed Fourier Neural Operator (LR-PI-FNO), a continuous operator learning "
        "architecture for real-time, self-calibrating digital twins in multi-sensor industrial telemetry. LR-PI-FNO ingests multi-rate sensory streams "
        "(25.6 kHz vibration and 1 Hz gas-path telemetry) via virtual circumferential phase lifting and learns the continuous solution operator of "
        "coupled Reynolds lubrication PDEs, Paris-Erdogan crack propagation ODEs, and Brayton thermodynamics in the spectral domain. Mode-asymmetric "
        "Tucker tensor decomposition (ranks $R_1 = 8$, $R_2 = 16$, $R_3 = 16$) compresses parameters by 78.6% (1,952,410 to 418,650), achieving "
        "1.8 ms inference (820 MB VRAM in FP16; 1.2 ms, 260 MB in TorchScript) on an edge-tier 4 GB GPU (NVIDIA GeForce RTX 2050). A gradient-free "
        "20-member Latent Ensemble Kalman Inversion (EKI) synchronizer tracks physical wear shifts in 0.8 ms without retraining, while Adaptive "
        "Asymmetric Conformal Quantile Regression (AA-CQR) guarantees 95% statistical coverage against late-failure risks under sensor drift. "
        "A Constrained Markov Decision Process (CMDP) derating controller dynamically extends asset lifetime by +34.0% and cuts maintenance costs by "
        "48.0%. Benchmarks on NASA C-MAPSS (FD001-FD004) and IEEE PRONOSTIA bearings demonstrate state-of-the-art accuracy, 0.0% monotonicity violations, "
        "and zero-shot discretization invariance from 0.1 Hz to 100 Hz."
    )

    # Keywords Block (Elsevier / IEEE Sensor Format)
    p_kw = doc.add_paragraph()
    p_kw.paragraph_format.space_after = Pt(14)
    r_kw_lbl = p_kw.add_run("Keywords: ")
    r_kw_lbl.font.name = 'Times New Roman'
    r_kw_lbl.font.size = Pt(10)
    r_kw_lbl.font.bold = True
    r_kw_lbl.font.color.rgb = RGBColor(0x0C, 0x23, 0x40)
    r_kw = p_kw.add_run(
        "Digital twins; Multi-sensor data fusion; Physics-informed neural operators (PINO); "
        "Remaining useful life (RUL); Sensor drift compensation; Edge intelligence; Tucker tensor decomposition; Vibration measurement."
    )
    r_kw.font.name = 'Times New Roman'
    r_kw.font.size = Pt(10)

'''

if idx_start != -1 and idx_kw_end != -1:
    new_text = text[:idx_start] + new_abstract_and_kw + text[idx_kw_end:]
    with open(script_path, "w", encoding="utf-8") as f:
        f.write(new_text)
    print("SUCCESS: Updated abstract and keywords in apply_master_dropin_replacements_omml.py")
else:
    print(f"FAILED to find indices: idx_start={idx_start}, idx_kw_end={idx_kw_end}")
