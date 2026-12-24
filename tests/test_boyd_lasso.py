import csv
from decimal import Decimal
import json
from pathlib import Path
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
CASE = SKILLS / "scientific-computing-reproduction/example/boyd_admm_lasso_20260513"


def read_rows(relative_path):
    with (CASE / relative_path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def residuals(row):
    return (Decimal(row["r_norm"]) < Decimal(row["eps_pri"]),
            Decimal(row["s_norm"]) < Decimal(row["eps_dual"]))


class BoydLassoTests(unittest.TestCase):
    def test_trial_selection_from_numbers(self):
        rows = read_rows("tuning/tuning_results.csv")
        self.assertEqual(len(rows), 20)
        baseline, = [r for r in rows if Decimal(r["rho"]) == Decimal(r["alpha"]) == 1]
        f0 = Decimal(baseline["final_objective"])
        accepted = [r for r in rows if all(residuals(r))
                    and abs(Decimal(r["final_objective"]) - f0) <= Decimal("0.1")]
        self.assertEqual([int(r["trial"]) for r in accepted], [1, 2, 3, 4, 5, 6, 7, 9, 10])
        fastest = min(rows, key=lambda r: int(r["iterations"]))
        self.assertEqual((fastest["trial"], fastest["iterations"]), ("16", "11"))
        self.assertTrue(all(residuals(fastest)))
        chosen = min(accepted, key=lambda r: int(r["iterations"]))
        self.assertEqual((chosen["trial"], chosen["iterations"]), ("10", "13"))
        saved = json.loads((CASE / "tuning/best_parameters.json").read_text(encoding="utf-8"))
        for field in ("trial", "iterations", "rho", "alpha"):
            self.assertEqual(float(chosen[field]), saved[field])

    def test_baseline_first_stop(self):
        history = read_rows("results/lasso_history.csv")
        self.assertEqual([int(r["iter"]) for r in history if all(residuals(r))], [15])
        self.assertEqual([residuals(r) for r in history[-3:]],
                         [(False, False), (True, False), (True, True)])
