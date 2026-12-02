import unittest
import tempfile
from pathlib import Path

from main import load_graph, calculate_jaccard, calculate_katz


class TestLinkPrediction(unittest.TestCase):

    def setUp(self):
        self.test_data = """1 2 1
2 3 1
3 4 1
1 2 1
2 2 1
"""

        self.temp_file = tempfile.NamedTemporaryFile(
            mode="w", delete=False
        )
        self.temp_file.write(self.test_data)
        self.temp_file.close()

        self.graph, self.edges = load_graph(self.temp_file.name)

    def tearDown(self):
        Path(self.temp_file.name).unlink()

    def test_node_count(self):
        self.assertEqual(len(self.graph), 4)

    def test_edge_count(self):
        self.assertEqual(len(self.edges), 3)

    def test_undirected_graph(self):
        self.assertIn(2, self.graph[1])
        self.assertIn(1, self.graph[2])

    def test_no_self_loops(self):
        self.assertNotIn(2, self.graph[2])

    def test_jaccard_score(self):
        scores = calculate_jaccard(self.graph, self.edges)

        self.assertAlmostEqual(scores[(1, 3)], 0.5)

    def test_katz_score(self):
        scores = calculate_katz(self.graph, self.edges)

        self.assertIn((1, 3), scores)
        self.assertGreater(scores[(1, 3)], 0)


if __name__ == "__main__":
    unittest.main()