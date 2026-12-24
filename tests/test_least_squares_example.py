from pathlib import Path
import unittest

from markdown_it import MarkdownIt
import numpy as np


class ThurberExampleTests(unittest.TestCase):
    def test_thurber_fit(self):
        source = Path(__file__).resolve().parents[1] / "skills/least-squares/examples.md"
        snippets = [token.content for token in MarkdownIt().parse(source.read_text(encoding="utf-8"))
                    if token.type == "fence" and token.info == "python"
                    and "rational_cubic_cubic" in token.content]
        self.assertEqual(len(snippets), 1)
        result = {}
        exec(compile(snippets[0], str(source), "exec"), result)
        x, y, b = result["x_data"], result["y_data"], result["popt"]
        self.assertEqual(x.shape, (37,))
        self.assertEqual(y.shape, (37,))
        prediction = np.polyval(b[3::-1], x) / np.polyval([b[6], b[5], b[4], 1], x)
        self.assertAlmostEqual(np.sum((y - prediction)**2), 5642.7082397, places=4)
        self.assertAlmostEqual(result["rss"], 5642.7082397, places=4)
        self.assertAlmostEqual(b[0], 1288.13968, places=3)
