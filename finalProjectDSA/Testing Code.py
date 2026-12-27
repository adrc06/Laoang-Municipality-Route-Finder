import unittest
from route_finder import GRAPH, bfs, dfs

class RouteTests(unittest.TestCase):
    def test_graph_size_and_symmetry(self):
        self.assertGreaterEqual(len(GRAPH), 15)
        for node, neighbors in GRAPH.items():
            for neighbor in neighbors:
                self.assertIn(node, GRAPH[neighbor])

    def test_valid_routes(self):
        for algorithm in (bfs, dfs):
            for start, end in [('Municipal Hall', 'Library'), ('Bridge', 'Hospital')]:
                route = algorithm(GRAPH, start, end)
                self.assertEqual(route[0], start)
                self.assertEqual(route[-1], end)
                self.assertTrue(all(b in GRAPH[a] for a, b in zip(route, route[1:])))

    def test_bfs_shortest(self):
        self.assertEqual(bfs(GRAPH, 'Municipal Hall', 'Library'), ['Municipal Hall', 'Town Plaza', 'Library'])

    def test_no_route(self):
        for algorithm in (bfs, dfs):
            self.assertIsNone(algorithm(GRAPH, 'Municipal Hall', 'Island Viewpoint'))

    def test_same_location(self):
        for algorithm in (bfs, dfs):
            self.assertEqual(algorithm(GRAPH, 'Church', 'Church'), ['Church'])

if __name__ == '__main__':
    unittest.main()
