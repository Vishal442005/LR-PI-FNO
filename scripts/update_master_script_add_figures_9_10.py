"""
Update apply_master_dropin_replacements_omml.py to insert Figure 9 and Figure 10
and synchronize Figures 9 & 10 across directories.
"""
file_path = "research3/scripts/apply_master_dropin_replacements_omml.py"

with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
i = 0
while i < len(lines):
    line = lines[i]

    # 1. Look for Section 5.2.1 paragraph end
    if '5.2.1 Sensor Noise Robustness' in line:
        new_lines.append(line)
        i += 1
        # Read until paragraph ends
        while i < len(lines) and 'Table 2.' not in lines[i]:
            if 'lacking continuous operator formulations."' in lines[i]:
                new_lines.append(lines[i].replace(
                    'lacking continuous operator formulations."',
                    'lacking continuous operator formulations. Figure 9d displays the multi-channel sensor correlation and degradation sensitivity matrix."'
                ))
                new_lines.append("    )\n\n")
                new_lines.append("    # Insert Figure 9\n")
                new_lines.append("    add_figure_with_caption(\n")
                new_lines.append("        doc,\n")
                new_lines.append('        "Figure9_Sensor_Noise_Sobolev_Robustness.png",\n')
                new_lines.append('        "Figure 9. Prognostic sensor noise stress testing, telemetry loss tolerance, and Sobolev filtering physics: "\n')
                new_lines.append(r'        "(a) Additive White Gaussian Noise (AWGN) stress testing from $\text{SNR} = -5\text{ dB}$ to $+20\text{ dB}$ "\n')
                new_lines.append('        "demonstrating robust, graceful degradation of LR-PI-FNO compared to catastrophic baseline drift; "\n')
                new_lines.append('        "(b) Intermittent telemetry packet dropout tolerance across 0% to 20% missingness rates; "\n')
                new_lines.append(r'        "(c) Frequency-domain Sobolev low-pass attenuation power spectrum $|u(k)|^2$ penalizing unphysical high-frequency "\n')
                new_lines.append(r'        "noise modes via $-k^2$ spectral regularization; (d) Multi-channel gas-path sensor correlation and degradation sensitivity matrix.",' + "\n")
                new_lines.append("        width=Inches(5.8)\n")
                new_lines.append("    )\n")
                i += 1 # skip old closing parenthesis
            elif 'rates up to 20%.' in lines[i]:
                new_lines.append(lines[i].replace('rates up to 20%.', 'rates up to 20% (Figure 9).'))
            elif 'respectively.' in lines[i]:
                new_lines.append(lines[i].replace('respectively.', 'respectively (Figure 9a).'))
            elif 'without discarding critical transient defect harmonics.' in lines[i]:
                new_lines.append(lines[i].replace('without discarding critical transient defect harmonics.', 'without discarding critical transient defect harmonics (Figure 9c).'))
            elif 'Furthermore, under intermittent telemetry packet dropout,' in lines[i]:
                new_lines.append(lines[i].replace('Furthermore, under intermittent telemetry packet dropout,', 'Furthermore, under intermittent telemetry packet dropout (Figure 9b),'))
            else:
                new_lines.append(lines[i])
            i += 1
        continue

    if 'well within industrial 10 ms to 100 ms closed-loop intervals."' in line:
        new_lines.append(line)
        new_lines.append("    )\n\n")
        new_lines.append("    # Insert Figure 10\n")
        new_lines.append("    add_figure_with_caption(\n")
        new_lines.append("        doc,\n")
        new_lines.append('        "Figure10_Edge_Pipeline_Latency_Profiling.png",\n')
        new_lines.append('        "Figure 10. Deterministic edge sensor ingestion pipeline, execution latency breakdown, and hardware profiling: "\n')
        new_lines.append('        "(a) End-to-end multi-rate streaming ingestion and closed-loop prescriptive control pipeline featuring zero-copy DMA ring buffers, "\n')
        new_lines.append('        "phase lifting, low-rank Tucker FNO inference, latent EKI parameter calibration, and CMDP actuation; "\n')
        new_lines.append(r'        "(b) Real-time execution latency breakdown waterfall ($0.3 + 0.1 + 1.2 + 0.8 = 2.4\text{ ms}$) operating well within industrial "\n')
        new_lines.append(r'        "hard-real-time deadlines ($10.0\text{ ms}$ inner loop, $100.0\text{ ms}$ SCADA telemetry frame); "\n')
        new_lines.append('        "(c) Edge hardware resource profiling (VRAM footprint and inference latency) across Tucker compression ranks.",\n')
        new_lines.append("        width=Inches(5.8)\n")
        new_lines.append("    )\n")
        i += 2 # skip old closing parenthesis
        continue

    # 3. Update sync_figures_across_directories
    if '"Figure8_Prescriptive_Derating_Pareto.pdf"' in line:
        new_lines.append(line.replace(
            '"Figure8_Prescriptive_Derating_Pareto.pdf"',
            '"Figure8_Prescriptive_Derating_Pareto.pdf",\n'
            '        "Figure9_Sensor_Noise_Sobolev_Robustness.png",\n'
            '        "Figure9_Sensor_Noise_Sobolev_Robustness.pdf",\n'
            '        "Figure10_Edge_Pipeline_Latency_Profiling.png",\n'
            '        "Figure10_Edge_Pipeline_Latency_Profiling.pdf"'
        ))
        i += 1
        continue

    if 'Synchronizing verified Figures 1-8 across all directories...' in line:
        new_lines.append(line.replace('Figures 1-8', 'Figures 1-10'))
        i += 1
        continue

    if 'All 8 figures synchronized' in line:
        new_lines.append(line.replace('All 8 figures', 'All 10 figures'))
        i += 1
        continue

    new_lines.append(line)
    i += 1

with open(file_path, "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print("[SUCCESS] apply_master_dropin_replacements_omml.py successfully updated via line-by-line processor!")
