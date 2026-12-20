#!/usr/bin/env python3
"""Zero-dependency summary analyzer for sample-30-verified-paid-micro-saas.csv."""
import csv
from collections import Counter
from pathlib import Path

csv_path = Path(__file__).parent / "sample-30-verified-paid-micro-saas.csv"
with csv_path.open(encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))

print(f"Loaded {len(rows)} verified solo-buildable paid products")
print("By build type:", dict(Counter(r["build_difficulty"] for r in rows)))
print("By billing model:", dict(Counter(r["billing_model"] for r in rows)))
cats = Counter(c.strip() for r in rows for c in r["categories"].split(",") if c.strip())
print("Top categories:", cats.most_common(8))
