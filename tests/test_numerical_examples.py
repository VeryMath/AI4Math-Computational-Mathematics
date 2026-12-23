from pathlib import Path
import runpy
import unittest

import numpy as np


SKILLS = Path(__file__).resolve().parents[1] / "skills"


class NumericalTests(unittest.TestCase):
    def test_ista(self):
        solve = runpy.run_path(str(SKILLS / "algorithm-to-code/scripts/ista.py"), run_name="__main__")["ista"]
        trace, status = solve([[1, 1]], [2], 1, 0.25, 100, 1e-10)
        self.assertEqual(status, "converged")
        np.testing.assert_allclose(trace[1], [0.25, 0.25])
        np.testing.assert_allclose(trace[-1], [.5, .5])
        with self.assertRaises(ValueError):
            solve([[1, 1]], [2], 1, 1, 100, 1e-10)

    def test_rank(self):
        analyze = runpy.run_path(str(SKILLS / "numerical-linear-algebra/scripts/diagnose.py"), run_name="__main__")["diagnose"]
        result = analyze([[1, 1]], [2])
        np.testing.assert_allclose(result["x"], [1, 1])
        self.assertLess(result["reconstruction"], 1e-12)

    def test_dirichlet(self):
        solve = runpy.run_path(str(SKILLS / "pde-solver/scripts/poisson.py"), run_name="__main__")["poisson"]
        x, y, u, _ = solve(9, lambda x, y: -4, lambda x, y: x*x+y*y)
        np.testing.assert_allclose(u, x*x+y*y, atol=1e-12, rtol=0)

    def test_level_path(self):
        path = SKILLS / "scientific-computing-reproduction/skills/visualization_skill/scripts/level_path.py"
        points = runpy.run_path(str(path))["trajectory"](0.5, 3)
        np.testing.assert_allclose(points[:, 1], [1, -1, 1, -1])
