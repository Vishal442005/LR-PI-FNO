"""
generate_mermaid.py - Research 3
Generates and renders Mermaid architecture and operational flowchart diagrams for Research 3
using mermaid-py with robust retry logic.
"""

import time
from pathlib import Path
from mermaid.graph import Graph
from mermaid import Mermaid

CURRENT_DIR = Path(__file__).resolve().parent

DIAGRAMS = [
    {
        "name": "research3_master_architecture",
        "title": "Research 3: Master Workflow of Low-Rank Physics-Informed Fourier Neural Operator (LR-PI-FNO)",
        "file": CURRENT_DIR / "research3_master_architecture.mmd",
        "svg": CURRENT_DIR / "research3_master_architecture.svg",
        "png": CURRENT_DIR / "research3_master_architecture.png",
    },
    {
        "name": "research3_operational_flowchart",
        "title": "Research 3: Real-Time Latent EKI Synchronization & Conformal Prescriptive Derating Flowchart",
        "file": CURRENT_DIR / "research3_operational_flowchart.mmd",
        "svg": CURRENT_DIR / "research3_operational_flowchart.svg",
        "png": CURRENT_DIR / "research3_operational_flowchart.png",
    }
]

def render_with_retry(graph, max_retries=3, delay=1.5):
    for attempt in range(1, max_retries + 1):
        try:
            m = Mermaid(graph)
            return m
        except Exception as e:
            if attempt == max_retries:
                raise e
            print(f"    [Warning] Remote request attempt {attempt} failed ({e}). Retrying in {delay}s...")
            time.sleep(delay)

def build_diagrams():
    print("=" * 70)
    print("Generating Mermaid Diagrams for Research 3 (Turbomachinery Digital Twin CPS)")
    print("=" * 70)

    for item in DIAGRAMS:
        print(f"\nProcessing: {item['title']}")
        if not item["file"].exists():
            print(f"Error: {item['file']} does not exist!")
            continue

        with open(item["file"], "r", encoding="utf-8") as f:
            script_code = f.read()

        graph = Graph(title=item["name"], script=script_code)
        m = render_with_retry(graph)

        # Render SVG
        print(f"  -> Rendering SVG: {item['svg'].name}")
        m.to_svg(str(item["svg"]))

        # Render PNG
        print(f"  -> Rendering PNG: {item['png'].name}")
        m.to_png(str(item["png"]))

        print(f"  [OK] Successfully exported {item['name']} (SVG & PNG)")

    print("\nAll Research 3 diagrams generated successfully via mermaid-py!")

if __name__ == "__main__":
    build_diagrams()
