"""Inspect recorded settings; not a training or inference implementation."""
import json
from pathlib import Path
from math import prod

def main():
    root = Path(__file__).resolve().parents[1]
    cfg = json.loads((root / "models/observed_config.json").read_text())
    data, model, train = cfg["data"], cfg["model"], cfg["train"]
    checks = {
        "upsample_matches_hop": prod(model["upsample_rates"]) == data["hop_length"],
        "segment_aligned_to_hop": train["segment_size"] % data["hop_length"] == 0,
        "positive_sample_rate": data["sample_rate"] > 0,
    }
    print(json.dumps(checks, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
