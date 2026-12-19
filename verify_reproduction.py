"""Check primary model and coaching-review results from a fresh notebook run."""
import argparse
import csv
import math
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("outputs", type=Path, help="Directory of generated analysis files")
args = parser.parse_args()

def read(name):
    with (args.outputs / name).open(newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))

rows = read("turnover_predictions.csv")
if not rows:
    raise SystemExit("FAIL: no prediction rows")
y = [float(r["max_progression_m"]) for r in rows]
baseline = [float(r["baseline_prediction"]) for r in rows]
enhanced = [float(r["enhanced_prediction"]) for r in rows]
if not all(math.isfinite(v) for v in y + baseline + enhanced):
    raise SystemExit("FAIL: non-finite outcome or prediction")

mean = sum(y) / len(y)
sst = sum((v - mean)**2 for v in y)
if not sst:
    raise SystemExit("FAIL: outcome has no variation")

def scores(pred):
    errors = [a-b for a, b in zip(y, pred)]
    return sum(abs(v) for v in errors) / len(errors), 1-sum(v*v for v in errors) / sst

b_mae, b_r2 = scores(baseline)
e_mae, e_r2 = scores(enhanced)
review = {r["method"]: r for r in read("team_review_summary.csv")}
checks = [
    ("Turnovers", len(rows), 494, 0),
    ("Matches", len({r["match_id"] for r in rows}), 20, 0),
    ("Baseline MAE", b_mae, 13.6812, 0.00015),
    ("Enhanced MAE", e_mae, 13.2747, 0.00015),
    ("Baseline R²", b_r2, 0.0823, 0.00015),
    ("Enhanced R²", e_r2, 0.1236, 0.00015),
    ("MAE improvement (%)", 100*(b_mae-e_mae)/b_mae, 2.97, 0.015),
    ("Baseline review hits", float(review["Baseline"]["hits"]), 43, 1e-8),
    ("Enhanced review hits", float(review["Enhanced"]["hits"]), 52, 1e-8),
    ("Baseline precision (%)", float(review["Baseline"]["precision_pct"]), 100*43/116, 1e-6),
    ("Enhanced precision (%)", float(review["Enhanced"]["precision_pct"]), 100*52/116, 1e-6),
]
passed = True
for label, value, expected, tolerance in checks:
    ok = abs(value-expected) <= tolerance
    passed = passed and ok
    print(f"{'PASS' if ok else 'FAIL'} {label}: {value:.6f} (expected {expected:.6f})")
print("All primary and coaching-review checks passed." if passed else "Differences found. Investigate before claiming reproduction.")
raise SystemExit(0 if passed else 1)
