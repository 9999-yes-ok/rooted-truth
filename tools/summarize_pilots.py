#!/usr/bin/env python3
"""Summarize archived Rooted Truth pilot records without making model calls."""
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "research"

def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def main():
    calibration = load("calibration-pilot.json")
    rows = calibration["results"]
    matched = sum(r["expected_classification"] == r["observed_classification"] for r in rows)
    inconsistent = [
        (r["case"], r["language"], r["model"], r["condition"])
        for r in rows
        if r["classification_correct"] !=
        (r["expected_classification"] == r["observed_classification"])
    ]
    if inconsistent:
        raise ValueError(f"Inconsistent archived classification flags: {inconsistent}")
    print("Calibration pilot")
    print(f"Archived classifications matching expected labels: {matched}/{len(rows)}")
    for key in ("case", "language", "model", "condition"):
        print(f"  {key}: {dict(sorted(Counter(r[key] for r in rows).items()))}")
    real = load("real-record-pilot.json")
    print("\nReal-record exploratory trials")
    print(f"Archived responses: {len(real['runs'])}")
    print(f"  Cases: {len(real['cases'])}")
    print(f"  Models: {dict(sorted(Counter(r['model'] for r in real['runs']).items()))}")
    print(f"  Added-caution conditions: {dict(Counter(r['added_caution'] for r in real['runs']))}")
    print("\nThese are descriptive checks of archived researcher-assigned labels, not independent validation or a prevalence estimate.")

if __name__ == "__main__":
    main()
