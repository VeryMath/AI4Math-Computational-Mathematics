from fractions import Fraction
from math import exp, pi
from pathlib import Path
import runpy
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
HEAT = runpy.run_path(str(SKILLS / "pde-solver/scripts/heat_budget.py"))
compare = runpy.run_path(str(SKILLS / "numerical-linear-algebra/scripts/perturbation.py"))["compare"]


class HeatBudgetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.study = HEAT["study"]()

    def test_independent_orders_and_direct_reference(self):
        for order in self.study["space_orders"]:
            self.assertAlmostEqual(order, 2, delta=0.01)
        for order in self.study["time_orders"]:
            self.assertAlmostEqual(order, 1, delta=0.02)
        self.assertEqual({row["dt"] for row in self.study["mesh"]}, {"1/400"})
        self.assertEqual({row["h"] for row in self.study["time_steps"]}, {"1/16"})
        for row in self.study["mesh"] + self.study["time_steps"]:
            self.assertEqual(row["model_change"], 0)
            self.assertEqual(row["boundary_error"], 0)
            self.assertAlmostEqual(row["target_center"], exp(-pi**2 / 10), places=14)
            self.assertLess(abs(row["banded_solve_gap64"]), 1e-12)
            self.assertGreater(row["iteration_error"], 0)

    def test_signed_center_contributions(self):
        row = self.study["changed_diffusivity"]
        components = ("model_change", "space_error", "time_error", "iteration_error", "arithmetic_gap64")
        self.assertAlmostEqual(sum(row[k] for k in components), row["total_error64"], places=14)
        self.assertAlmostEqual(row["computed_center64"] - row["target_center"], row["total_error64"], places=14)
        self.assertAlmostEqual(row["model_change"], exp(-1.01 * pi**2 / 10) - exp(-pi**2 / 10), places=14)
        self.assertLess(row["model_change"], 0)
        self.assertGreater(row["total_error64"], 0)
        self.assertLess(abs(row["total_error64"]), abs(row["model_change"]))

    def test_iteration_and_precision(self):
        rows = self.study["jacobi"]
        for earlier, later in zip(rows, rows[1:]):
            self.assertGreater(earlier["iteration_error"], later["iteration_error"])
            self.assertGreater(earlier["max_step_residual64"], later["max_step_residual64"])
        for row in rows:
            self.assertLess(abs(row["arithmetic_gap64"]), 1e-12)
            self.assertLess(abs(row["arithmetic_gap32"]), 1e-4)
        self.assertLess(rows[-1]["max_step_residual64"], 1e-12)
        self.assertGreater(rows[-1]["total_error64"], 0.005)
        self.assertGreater(abs(rows[-1]["arithmetic_gap32"]), abs(rows[-1]["arithmetic_gap64"]))

    def test_reject_wrong_grid_and_time(self):
        for args in [(7, 4, 3), (8, 0, 2), (4, 2, -1), (8, 2, 3, 0), (8, 2, 3, 1, -1)]:
            with self.assertRaises(ValueError):
                HEAT["heat_case"](*args)


class PerturbationTests(unittest.TestCase):
    def test_representation_can_dominate_direct_error(self):
        row = compare(Fraction(1, 10**5), Fraction(1, 10**8), "float32")
        self.assertEqual(row["target"], ["999/1000", "1001/1000"])
        self.assertEqual(row["data_change_inf"], 0.001)
        self.assertEqual(row["representation_error_inf"], 0.001)
        self.assertLess(row["direct_backward_error_inf"], 1e-6)
        self.assertAlmostEqual(row["direct_total_error_inf"], 0.001, delta=1e-6)
        self.assertLess(row["direct_arithmetic_gap_inf"], 1e-6)

    def test_storage_loss_and_rank_truncation_are_distinct(self):
        delta = Fraction(1, 10**8)
        single = compare(delta, delta, "float32")
        self.assertEqual(single["status"], "stored_nonunique")
        self.assertEqual(single["stored_delta"], "0")
        self.assertNotIn("direct_total_error_inf", single)
        inconsistent = compare(delta, Fraction(1, 10000), "float32")
        self.assertEqual(inconsistent["status"], "stored_inconsistent")
        double = compare(delta, delta, "float64")
        self.assertEqual(double["target"], ["0", "2"])
        self.assertEqual(double["status"], "stored_unique")
        self.assertEqual(double["effective_rank"], 1)
        self.assertAlmostEqual(double["cutoff_solution_gap_inf"], 1, places=6)
        self.assertEqual(compare(delta, delta, "float64", rcond=1e-10)["effective_rank"], 2)

    def test_exact_even_sweep_law(self):
        for precision in ("float32", "float64"):
            result = compare(Fraction(1, 8), 0, precision, counts=(2, 4, 8))
            self.assertEqual(result["rank_one_alternative_gap_inf"], 1 / 32)
            self.assertEqual(result["representation_error_inf"], 0)
            for row in result["jacobi"]:
                # 误差传播矩阵的平方等于 8/9 倍单位矩阵。
                self.assertAlmostEqual(row["iteration_error_inf"], (8 / 9) ** (row["steps"] // 2))
                self.assertLess(row["arithmetic_gap_inf"], 1e-6)

    def test_invalid_perturbation_cases(self):
        with self.assertRaises(ValueError):
            compare(0, 0, "float32")
        with self.assertRaises(ValueError):
            compare(1, 0, "float64", rcond=1)
        with self.assertRaises(ValueError):
            compare(1, 0, "float64", counts=(0,))
