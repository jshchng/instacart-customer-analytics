#!/usr/bin/env python3
"""Create small sample CSVs from large CSVs in data/raw/.

This script uses reservoir sampling to uniformly sample up to N rows
from each CSV in `data/raw/` and writes the sampled CSV to `data/sample/`.

Usage:
  python3 scripts/sample_data.py --n 1000

Outputs:
  data/sample/<original_filename>

Safe for large files (streaming, memory bounded by sample size).
"""
from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path


def reservoir_sample_file(src: Path, dst: Path, n: int, seed: int | None = 42) -> int:
    """Sample up to n rows from src CSV and write to dst. Returns number of sampled rows."""
    random.seed(seed)

    dst.parent.mkdir(parents=True, exist_ok=True)

    with src.open("r", newline="", encoding="utf-8") as fin:
        reader = csv.reader(fin)
        try:
            header = next(reader)
        except StopIteration:
            # empty file
            with dst.open("w", newline="", encoding="utf-8") as fout:
                pass
            return 0

        reservoir: list[list[str]] = []
        for i, row in enumerate(reader, start=1):
            if i <= n:
                reservoir.append(row)
            else:
                j = random.randint(1, i)
                if j <= n:
                    reservoir[j - 1] = row

    # If the file had fewer than n rows, reservoir contains all rows; write them all.
    with dst.open("w", newline="", encoding="utf-8") as fout:
        writer = csv.writer(fout)
        writer.writerow(header)
        writer.writerows(reservoir)

    return len(reservoir)


def main():
    parser = argparse.ArgumentParser(description="Create small sample CSVs from data/raw CSVs")
    parser.add_argument("--n", type=int, default=1000, help="max rows to sample per file (default: 1000)")
    parser.add_argument("--raw-dir", type=str, default="data/raw", help="source raw CSV directory")
    parser.add_argument("--out-dir", type=str, default="data/sample", help="destination sample directory")
    parser.add_argument("--seed", type=int, default=42, help="random seed for sampling")
    args = parser.parse_args()

    raw_dir = Path(args.raw_dir)
    out_dir = Path(args.out_dir)

    if not raw_dir.exists():
        print(f"Source raw directory not found: {raw_dir.resolve()}")
        return

    csv_files = sorted(raw_dir.glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in {raw_dir}")
        return

    summary = []
    for src in csv_files:
        dst = out_dir / src.name
        print(f"Sampling up to {args.n} rows from {src} -> {dst}")
        sampled = reservoir_sample_file(src, dst, args.n, seed=args.seed)
        summary.append((src.name, sampled))

    print("\nSample summary:")
    for name, count in summary:
        print(f"  {name}: {count} rows sampled")


if __name__ == "__main__":
    main()
