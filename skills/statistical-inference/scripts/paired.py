import argparse
from collections import defaultdict
import csv
from fractions import Fraction
import json
from pathlib import Path
from statistics import mean, median

from scipy.stats import binomtest


FIELDS = ["unit", "observation", "baseline", "candidate"]


def read_pairs(path: Path) -> list:
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"expected CSV columns {FIELDS}")
        return list(reader)


def analyze(rows, design, better, confidence=0.95):
    if design not in {"tuning", "unverified", "iid-paired"} or better not in {"lower", "higher"}:
        raise ValueError("declare design and direction")
    if not 0 < confidence < 1:
        raise ValueError("confidence level must be strictly between zero and one")
    seen = set()
    grouped = defaultdict(list)
    for row in rows:
        if set(row) != set(FIELDS) or any(not (row[field] or "").strip() for field in FIELDS):
            raise ValueError("incomplete pair or unexpected field, audit missingness before analysis")
        key = (row["unit"].strip(), row["observation"].strip())
        if key in seen:
            raise ValueError(f"duplicate unit and observation: {key}")
        seen.add(key)
        grouped[key[0]].append(Fraction(row["candidate"]) - Fraction(row["baseline"]))
    if not grouped:
        raise ValueError("need at least one paired unit")
    # 先在每个独立单位内取平均，再给每个单位相同的权重。
    differences = {unit: mean(values) for unit, values in grouped.items()}
    direction = 1 if better == "higher" else -1
    wins = sum(value * direction > 0 for value in differences.values())
    losses = sum(value * direction < 0 for value in differences.values())
    count = len(differences)
    total = sum(differences.values())
    reference = None
    if wins + losses:
        test = binomtest(wins, wins + losses, p=0.5, alternative="two-sided")
        interval = test.proportion_ci(confidence_level=confidence, method="exact")
        reference = {
            "target": "probability of improvement conditional on a non-tie",
            "n_non_ties": wins + losses,
            "estimate": str(Fraction(wins, wins + losses)),
            "two_sided_p_under_half": float(test.pvalue),
            "confidence_level": confidence,
            "clopper_pearson": [float(interval.low), float(interval.high)],
        }
    return {
        "design": design,
        "interpretation": "conditional_on_declared_iid_design" if design == "iid-paired"
                          else "descriptive_only_reference_model_unverified",
        "better": better,
        "rows": len(seen),
        "units": count,
        "unit_means_candidate_minus_baseline": {unit: str(x) for unit, x in differences.items()},
        "mean_difference": str(total / count),
        "median_difference": str(median(differences.values())),
        "wins": wins,
        "losses": losses,
        "ties": count - wins - losses,
        "leave_one_unit_out_means": {
            unit: str((total - value) / (count - 1)) for unit, value in differences.items()
        } if count > 1 else None,
        "iid_sign_reference": reference,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Paired unit means and an exact sign reference.")
    parser.add_argument("csv", type=Path)
    parser.add_argument("--design", choices=["tuning", "unverified", "iid-paired"], required=True)
    parser.add_argument("--better", choices=["lower", "higher"], required=True)
    parser.add_argument("--confidence", type=float, default=0.95)
    args = parser.parse_args()
    result = analyze(read_pairs(args.csv), args.design, args.better, args.confidence)
    print(json.dumps(result, indent=2, allow_nan=False))
