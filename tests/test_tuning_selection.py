import csv
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "skills" / "scientific-computing-reproduction"
SCRIPT = ROOT / "skills" / "auto_tuning_skill" / "scripts" / "result_analyzer.py"
SPEC = importlib.util.spec_from_file_location("result_analyzer", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class BoydSelectionTests(unittest.TestCase):
    def test_recorded_lasso_trials(self):
        path = ROOT / "example" / "boyd_admm_lasso_20260513" / "tuning" / "tuning_results.csv"
        with path.open(newline="") as handle:
            rows = list(csv.DictReader(handle))
        options = dict(feasibility_threshold=None,
                       required_flags=["valid", "primal_satisfied", "dual_satisfied", "objective_close"],
                       comparisons=[
                           {"field": "r_norm", "operator": "lt", "other_field": "eps_pri"},
                           {"field": "s_norm", "operator": "lt", "other_field": "eps_dual"},
                           {"field": "final_objective", "operator": "within", "target": 17.2693553575, "tolerance": 0.1},
                       ])
        self.assertEqual(MODULE.choose_best(rows, "iterations", tie_breakers=["final_objective", "elapsed_seconds", "rho"], **options)["trial"], "10")
        self.assertEqual(MODULE.choose_best(rows, "elapsed_seconds", **options)["trial"], "9")
        self.assertEqual(MODULE.choose_best([row for row in rows if row["valid"] == "0"], "elapsed_seconds", **options), {})


if __name__ == "__main__":
    unittest.main()
