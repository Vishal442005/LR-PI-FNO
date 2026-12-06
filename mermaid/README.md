# Research 3: Mermaid Architecture & Operational Flowcharts

This directory contains pure, verified **Mermaid** code (`.mmd`) and high-resolution vector exports (`.svg`, `.png`) generated via `mermaid-py` for **Research 3** (Low-Rank Physics-Informed Fourier Neural Operators for Turbomachinery Digital Twins).

---

## 1. Diagram Inventory

| File | Type | Description |
| :--- | :--- | :--- |
| [`research3_master_architecture.mmd`](file:///e:/Phara+dosage+loop/research3/mermaid/research3_master_architecture.mmd) | Architecture | **Figure 1**: Master workflow of Low-Rank Physics-Informed Fourier Neural Operator (Multi-rate telemetry, VMD preprocessing, Tucker-factorized LR-PI-FNO, continuum EHL/Paris/Brayton physics, Latent EKI & A-CQR, prescriptive CMDP derating). |
| [`research3_operational_flowchart.mmd`](file:///e:/Phara+dosage+loop/research3/mermaid/research3_operational_flowchart.mmd) | Flowchart | **Figure 2**: Real-time latent EKI synchronization and conformal prescriptive derating flowchart (Algorithm 2: Ingestion → Forward ensemble → Latent EKI in &lt; 0.8 ms → A-CQR 95% safety floor → CMDP derating 5-15%). |
| [`generate_mermaid.py`](file:///e:/Phara+dosage+loop/research3/mermaid/generate_mermaid.py) | Python Script | Automated renderer using `mermaid-py` to generate SVG and PNG assets. |

---

## 2. Pre-Rendered Visual Outputs

- **Master Digital Twin Architecture**:
  - SVG: [`research3_master_architecture.svg`](file:///e:/Phara+dosage+loop/research3/mermaid/research3_master_architecture.svg)
  - PNG: [`research3_master_architecture.png`](file:///e:/Phara+dosage+loop/research3/mermaid/research3_master_architecture.png)

- **Real-Time Operational Derating Flowchart**:
  - SVG: [`research3_operational_flowchart.svg`](file:///e:/Phara+dosage+loop/research3/mermaid/research3_operational_flowchart.svg)
  - PNG: [`research3_operational_flowchart.png`](file:///e:/Phara+dosage+loop/research3/mermaid/research3_operational_flowchart.png)

---

## 3. How to Re-generate

Run the Python generation script directly:
```powershell
python research3/mermaid/generate_mermaid.py
```
