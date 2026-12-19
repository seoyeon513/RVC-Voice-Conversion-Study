"""Post-experiment analysis (AI-assisted, not original training code)."""
import csv
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]

def main():
    with (ROOT / "dataset/segment_counts.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    counts = [int(row["segments"]) for row in rows]
    info = json.loads((ROOT / "models/observed_model_info.json").read_text())
    print(json.dumps({"source_ids": len(rows), "segments": sum(counts),
        "mean_segments": mean(counts), "min_segments": min(counts),
        "max_segments": max(counts), "duration_seconds": info["total_seconds"]},
        indent=2))

if __name__ == "__main__":
    main()
