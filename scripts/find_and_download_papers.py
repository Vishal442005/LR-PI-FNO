import json
import subprocess
import os
import sys
import re
import time

OPENALEX_CLI = r"C:\Users\Visha\.gemini\config\plugins\science\skills\literature_search_openalex\scripts\openalex_cli.py"
PAPERS_DIR = r"E:\Phara+dosage+loop\research3\papers"
os.makedirs(PAPERS_DIR, exist_ok=True)

VENUES = [
    {
        "tag": "MSSP",
        "name": "Mechanical Systems and Signal Processing",
        "source_id": "S128368299",
        "queries": [
            "physics-informed remaining useful life bearing",
            "physics-informed neural network fault diagnosis bearing",
            "digital twin remaining useful life",
            "vibration remaining useful life C-MAPSS"
        ]
    },
    {
        "tag": "RESS",
        "name": "Reliability Engineering & System Safety",
        "source_id": "S202403813",
        "queries": [
            "physics-informed remaining useful life",
            "fusing physics-based deep learning prognostics",
            "uncertainty remaining useful life prediction",
            "degradation modeling remaining useful life"
        ]
    },
    {
        "tag": "IEEE_TIM",
        "name": "IEEE Transactions on Instrumentation and Measurement",
        "source_id": "S10892749",
        "queries": [
            "remaining useful life prediction bearing",
            "bearing fault diagnosis neural network",
            "digital twin fault diagnosis",
            "transformer remaining useful life"
        ]
    }
]

def clean_filename(title):
    words = re.findall(r'[A-Za-z0-9]+', title)
    return "_".join(words[:6])

def query_openalex(source_id, query, per_page=15):
    cmd = [
        "uv", "run", OPENALEX_CLI, "filter", "works",
        "--filter", f"primary_location.source.id:{source_id},publication_year:2020-2026,has_oa_accepted_or_published_version:true",
        "--search", query,
        "--select", "id,title,publication_year,doi,cited_by_count,open_access,authorships",
        "--per-page", str(per_page)
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode != 0:
        print(f"Error querying {source_id} with query '{query}': {res.stderr}")
        return []
    try:
        data = json.loads(res.stdout)
        return data.get("results", [])
    except Exception as e:
        print(f"JSON parse error: {e}")
        return []

def download_work_pdf(work_id, output_path):
    cmd = ["uv", "run", OPENALEX_CLI, "download-pdf", work_id, output_path]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if res.returncode == 0 and os.path.exists(output_path) and os.path.getsize(output_path) > 50000:
        return True, os.path.getsize(output_path)
    else:
        if os.path.exists(output_path):
            os.remove(output_path)
        return False, 0

all_downloaded = []

for venue in VENUES:
    tag = venue["tag"]
    print(f"\n==========================================")
    print(f"Searching and Downloading for {tag} ({venue['name']})")
    print(f"==========================================")
    
    candidates = {}
    for q in venue["queries"]:
        print(f"Searching: '{q}'...")
        results = query_openalex(venue["source_id"], q, per_page=12)
        for r in results:
            wid = r["id"].split("/")[-1]
            if wid not in candidates:
                candidates[wid] = r
        time.sleep(1)
    
    print(f"Total unique OA candidates found for {tag}: {len(candidates)}")
    
    # Sort candidates by cited_by_count or relevance
    sorted_candidates = sorted(candidates.values(), key=lambda x: x.get("cited_by_count", 0), reverse=True)
    
    downloaded_for_venue = []
    target_count = 5
    
    for item in sorted_candidates:
        if len(downloaded_for_venue) >= target_count:
            break
        
        wid = item["id"].split("/")[-1]
        title = item.get("title", "Untitled")
        year = item.get("publication_year", 2023)
        slug = clean_filename(title)
        filename = f"{tag}_{year}_{slug}_{wid}.pdf"
        filepath = os.path.join(PAPERS_DIR, filename)
        
        print(f"Attempting download for {wid}: '{title[:60]}...'")
        success, size = download_work_pdf(wid, filepath)
        if success:
            print(f"  -> SUCCESS: Saved {filename} ({size / (1024*1024):.2f} MB)")
            authors = [a.get("author", {}).get("display_name", "") for a in item.get("authorships", [])[:3]]
            entry = {
                "venue_tag": tag,
                "venue_name": venue["name"],
                "work_id": wid,
                "title": title,
                "year": year,
                "doi": item.get("doi", ""),
                "cited_by_count": item.get("cited_by_count", 0),
                "authors": authors,
                "filename": filename,
                "filepath": filepath,
                "filesize_bytes": size,
                "oa_url": item.get("open_access", {}).get("oa_url", "")
            }
            downloaded_for_venue.append(entry)
            all_downloaded.append(entry)
        else:
            print(f"  -> FAILED / Non-PDF fallback.")
        time.sleep(1)

print(f"\n==========================================")
print(f"Download complete! Total papers downloaded: {len(all_downloaded)}")
print(f"==========================================")

# Save metadata json
json_path = os.path.join(PAPERS_DIR, "papers_metadata.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(all_downloaded, f, indent=2)

print(f"Metadata saved to {json_path}")
