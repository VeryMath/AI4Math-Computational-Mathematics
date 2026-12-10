from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path


def _finite(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def _true(value):
    return str(value).strip().lower() in {"true", "1", "yes"}


def _passes(row, rule):
    value = _finite(row.get(rule["field"]))
    op = rule["operator"]
    if op == "within":
        target = _finite(rule["target"])
        tolerance = _finite(rule["tolerance"])
        if target is None or tolerance is None or tolerance < 0:
            raise ValueError("Invalid target or tolerance")
        return value is not None and abs(value - target) <= tolerance
    if op not in {"lt", "le"}:
        raise ValueError(f"Unsupported comparison: {op}")
    bound = _finite(row.get(rule["other_field"])) if "other_field" in rule else _finite(rule["value"])
    if value is None or bound is None:
        return False
    return value < bound if op == "lt" else value <= bound


def choose_best(
    rows: list[dict],
    primary_metric: str = "runtime",
    direction: str = "minimize",
    feasibility_threshold: float | None = 1e-4,
    *,
    required_flags=(),
    comparisons=(),
    tie_breakers=(),
) -> dict:
    if direction not in {"minimize", "maximize"}:
        raise ValueError(f"Invalid direction: {direction}")
    if feasibility_threshold is None and not comparisons:
        raise ValueError("Explicit numeric validation conditions are required")
    if feasibility_threshold is not None:
        if not math.isfinite(feasibility_threshold) or feasibility_threshold < 0:
            raise ValueError("Invalid feasibility threshold")
        comparisons = [
            *comparisons,
            *({"field": key, "operator": "le", "value": feasibility_threshold}
              for key in ("primal_residual", "dual_residual", "objective_gap")),
        ]
    ranked = []
    for row in rows:
        has_execution_status = "success" in row or "status" in row
        if not has_execution_status:
            continue
        if "success" in row and not _true(row["success"]):
            continue
        if "status" in row and str(row["status"]).strip().lower() != "success":
            continue
        if "exit_code" in row and _finite(row["exit_code"]) != 0:
            continue
        flags = set(required_flags) | {
            key for key in ("valid", "primal_satisfied", "dual_satisfied", "objective_close") if key in row
        }
        if any(not _true(row.get(key)) for key in flags):
            continue
        if not all(_passes(row, rule) for rule in comparisons):
            continue
        values = [_finite(row.get(key)) for key in (primary_metric, *tie_breakers)]
        if any(value is None for value in values):
            continue
        score = (-values[0] if direction == "maximize" else values[0], *values[1:])
        ranked.append((score, row))
    return min(ranked, key=lambda item: item[0])[1] if ranked else {}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", required=True)
    parser.add_argument("--primary-metric", default="runtime")
    parser.add_argument("--direction", choices=("minimize", "maximize"), default="minimize")
    parser.add_argument("--selection-config", help="JSON object containing choose_best keyword arguments")
    args = parser.parse_args()
    settings = {"primary_metric": args.primary_metric, "direction": args.direction}
    if args.selection_config:
        settings.update(json.loads(Path(args.selection_config).read_text()))
    with Path(args.csv).open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    best = choose_best(rows, **settings)
    print(json.dumps({**best, "selection_status": "best_valid_trial" if best else "no_valid_candidate"}, indent=2))


if __name__ == "__main__":
    main()
