from fractions import Fraction
import json
from pathlib import Path
import runpy
import unittest

import networkx as nx


SKILLS = Path(__file__).resolve().parents[1] / "skills"
GRAPH = runpy.run_path(str(SKILLS / "example-lab/scripts/graphs.py"))
design = runpy.run_path(str(SKILLS / "model-formulation/scripts/decay.py"))["design"]
PAIRED = runpy.run_path(str(SKILLS / "statistical-inference/scripts/paired.py"))
ROOTS = SKILLS / "certified-computation"
enclose = runpy.run_path(str(ROOTS / "scripts/enclose.py"))["enclose"]
verify = runpy.run_path(str(ROOTS / "scripts/verify.py"))["verify"]


class GraphTests(unittest.TestCase):
    def test_atlas_scope_and_minima(self):
        result = GRAPH["atlas_report"](7, include_records=True)
        counts = result["by_order"]
        self.assertEqual(len(result["records"]), 994)
        self.assertEqual(sum(row["m_at_least_n"] for row in counts.values()), 971)
        self.assertEqual(sum(row["no_hamilton_among_m_at_least_n"] for row in counts.values()), 528)
        examples = result["smallest_by_order_edges_atlas_id"]
        self.assertFalse(examples["outside_edge_premise"]["has_cycle"])
        self.assertEqual(examples["hamiltonian"]["hamilton_cycles"], 1)
        self.assertEqual(examples["cycle_without_hamilton"]["n"], 4)
        separator = examples["no_cut_without_hamilton"]
        self.assertEqual(separator["n"], 5)
        graph = nx.from_graph6_bytes(separator["graph6"].encode("ascii"))
        self.assertTrue(nx.is_isomorphic(graph, nx.complete_bipartite_graph(2, 3)))
        missed = result["nonhamiltonian_m_at_least_n_missed_by_deletion"]
        self.assertEqual(len(missed), 4)
        for r, index in enumerate(missed):
            self.assertTrue(nx.is_isomorphic(nx.graph_atlas(index), GRAPH["forced_family"](3, r)))

    def test_boundaries_and_fresh_graph(self):
        self.assertTrue(GRAPH["describe"](GRAPH["forced_family"](4, 4))["forced_vertices"])
        petersen = GRAPH["describe"](nx.petersen_graph())
        self.assertEqual(petersen["hamilton_cycles"], 0)
        self.assertIsNone(petersen["deletion_witness"])
        self.assertFalse(petersen["forced_vertices"])
        self.assertEqual(GRAPH["describe"](nx.complete_graph(6))["hamilton_cycles"], 60)
        with self.assertRaises(ValueError):
            GRAPH["atlas_report"](8)
        with self.assertRaises(ValueError):
            GRAPH["describe"](nx.empty_graph(3))


class ModelTests(unittest.TestCase):
    def test_indistinguishable_rates(self):
        answer = design([1, 1], rates=[3, 3])
        self.assertEqual(answer["rank"], 1)
        self.assertEqual(answer["nullspace"], [["-1", "1"]])
        first, second = answer["indistinguishable_pairs"]
        self.assertNotEqual(first, second)
        for pair in (first, second):
            self.assertEqual(sum(map(Fraction, pair)), 3)
        self.assertEqual(design([0], flux=True, rates=[1, 1])["rank"], 1)

    def test_distinguishing_measurements(self):
        self.assertEqual(design([1], flux=True, rates=[3, 1])["a_b"], ["1", "2"])
        answer = design([3, 1, 2], rates=[7, 3, 5], epsilon=Fraction(1, 100))
        self.assertEqual(answer["a_b"], ["1", "2"])
        self.assertEqual(answer["absolute_error_bounds_a_b"], ["1/50", "1/100"])
        close = design([1, Fraction(101, 100)], epsilon=Fraction(1, 100))
        self.assertEqual(close["absolute_error_bounds_a_b"][1], "2")

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            design([1, 1], rates=[3, 7])
        with self.assertRaises(ValueError):
            design([1, 3], rates=[3, 3])
        with self.assertRaises(ValueError):
            design([-1])
        with self.assertRaises(ValueError):
            design([1], epsilon=-1)


class InferenceTests(unittest.TestCase):
    def setUp(self):
        self.rows = PAIRED["read_pairs"](SKILLS / "statistical-inference/examples/admm.csv")

    def test_public_admm_pairs(self):
        result = PAIRED["analyze"](self.rows, "tuning", "lower")
        self.assertEqual(result["mean_difference"], "-13/3")
        self.assertEqual(result["median_difference"], "-5/2")
        self.assertEqual([result[key] for key in ("wins", "losses", "ties")], [3, 2, 1])
        self.assertEqual(result["leave_one_unit_out_means"]["seed59_cond120"], "-2/5")
        self.assertTrue(result["interpretation"].startswith("descriptive_only"))
        sign = result["iid_sign_reference"]
        self.assertEqual(sign["n_non_ties"], 5)
        self.assertEqual(sign["two_sided_p_under_half"], 1.0)
        lo, hi = sign["clopper_pearson"]
        self.assertAlmostEqual(lo, 0.1466328, places=6)
        self.assertAlmostEqual(hi, 0.9472550, places=6)

    def test_whole_search_as_one_unit(self):
        # 同一轮调参的六个算例也可以汇总为一次搜索的结果。
        rows = [dict(row, unit="formal-001", observation=row["unit"]) for row in self.rows]
        result = PAIRED["analyze"](rows, "tuning", "lower")
        self.assertEqual((result["rows"], result["units"]), (6, 1))
        self.assertEqual(result["iid_sign_reference"]["n_non_ties"], 1)
        self.assertIsNone(result["leave_one_unit_out_means"])

    def test_ties_duplicates_and_missing(self):
        tied = [row for row in self.rows if row["baseline"] == row["candidate"]]
        self.assertIsNone(PAIRED["analyze"](tied, "tuning", "lower")["iid_sign_reference"])
        with self.assertRaises(ValueError):
            PAIRED["analyze"](self.rows + self.rows, "tuning", "lower")
        del self.rows[0]["baseline"]
        with self.assertRaises(ValueError):
            PAIRED["analyze"](self.rows, "tuning", "lower")


class CertificateTests(unittest.TestCase):
    def setUp(self):
        self.statement = json.loads((ROOTS / "examples/sqrt2.json").read_text(encoding="utf-8"))
        self.interval = json.loads((ROOTS / "examples/interval.json").read_text(encoding="utf-8"))

    def test_exact_square_root_bound(self):
        self.assertEqual(enclose(Fraction(2), 6), self.interval)
        answer = verify(self.statement, self.interval)
        self.assertEqual(answer["absolute_error_at_most"], "1/2000000")
        self.assertLess(Fraction(answer["endpoint_values"][0]), 0)
        self.assertGreater(Fraction(answer["endpoint_values"][1]), 0)
        self.assertGreater(Fraction(answer["derivative_enclosure"][0]), 0)

    def test_quadratic_and_cubic_edges(self):
        for q in [Fraction(4), Fraction(1, 10**20), Fraction(7, 3)]:
            claim = dict(self.statement, coefficients=["1", "0", str(-q)], domain=["0", "3"])
            answer = verify(claim, enclose(q, 6))
            self.assertLessEqual(Fraction(answer["width"]), Fraction(1, 10**6))
        cubic = dict(self.statement, coefficients=["-1", "0", "0", "2"])
        result = verify(cubic, {"left": "1.259921", "right": "1.259922"})
        self.assertLess(Fraction(result["derivative_enclosure"][1]), 0)

    def test_reject_wrong_branch_or_insufficient_evidence(self):
        with self.assertRaises(ValueError):
            verify(self.statement, {"left": "-1.414214", "right": "-1.414213"})
        with self.assertRaises(ValueError):
            verify(self.statement, dict(self.interval, left="1.414214"))
        with self.assertRaises(ValueError):
            verify(dict(self.statement, max_width="1/10000000"), self.interval)
        with self.assertRaises(TypeError):
            verify(self.statement, dict(self.interval, left=1.414213))
        cubic = {"coefficients": ["1", "0", "0", "0"], "domain": ["-1", "1"], "max_width": "2"}
        with self.assertRaisesRegex(ValueError, "derivative"):
            verify(cubic, {"left": "-1", "right": "1"})
