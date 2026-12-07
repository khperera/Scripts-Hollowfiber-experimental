"""Summarize the processed fiber table without notebook dependencies."""
import argparse
import csv
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("Polymer Type", "Temperature", "Was CFD?", "Hollow")


def summarize(path):
    path = Path(path)
    groups = defaultdict(list)
    missing = 0
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        absent = sorted(set(REQUIRED) - set(reader.fieldnames or []))
        if absent:
            raise ValueError("Missing columns: " + ", ".join(absent))
        rows = list(reader)
    if not rows:
        raise ValueError("The table is empty.")
    for index, row in enumerate(rows, 2):
        key = tuple((row.get(name) or "").strip() for name in REQUIRED[:3])
        values = groups[key]
        raw = (row.get("Hollow") or "").strip()
        if not raw:
            missing += 1
            continue
        try:
            value = float(raw)
        except ValueError as exc:
            raise ValueError(f"Row {index}: Hollow must be numeric or blank.") from exc
        if not math.isfinite(value) or not 0 <= value <= 1:
            raise ValueError(f"Row {index}: Hollow must be a finite fraction in [0, 1].")
        values.append(value * 100)
    return {
        "dataset": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "rows": len(rows), "missing_hollow": missing,
        "groups": [
            {"polymer": key[0], "temperature_as_recorded": key[1], "cfd_flag_as_recorded": key[2],
             "observations": len(v), "mean_hollow_percent": sum(v) / len(v) if v else None,
             "min_hollow_percent": min(v) if v else None, "max_hollow_percent": max(v) if v else None}
            for key, v in sorted(groups.items())
        ],
        "interpretation": "Descriptive row averages; no inference or image-count weighting.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "35denierFiberData.csv")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        result = summarize(args.input)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    text = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
