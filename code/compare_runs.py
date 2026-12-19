"""Plot recorded experiment metadata, not model quality.

New analysis utility, separate from the original training code.
Run: python code/compare_runs.py
Requires matplotlib.
"""
import csv
from pathlib import Path
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parents[1]
with (root / "models" / "training_runs.csv").open(newline="") as f:
    runs = list(csv.DictReader(f))

epochs = [int(r["epoch"]) for r in runs]
steps = [int(r["step"]) for r in runs]
plt.bar([str(e) for e in epochs], steps)
plt.xlabel("Epoch")
plt.ylabel("Step recorded in filename")
plt.title("Recorded training runs")
plt.tight_layout()
plt.show()
