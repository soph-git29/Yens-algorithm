
import random
import networkx as nx

from src.python.yen import yen_k_shortest_paths


def generate_random_graph(n, rng):
    """Generate a random directed graph with positive edge weights."""
    graph = {i: [] for i in range(n)}
    nx_graph = nx.DiGraph()

    nx_graph.add_nodes_from(range(n))

    for u in range(n):
        for v in range(n):
            if u != v and rng.random() < 0.3:
                weight = rng.randint(1, 10)

                graph[u].append((v, weight))
                nx_graph.add_edge(u, v, weight=weight)

    return graph, nx_graph


def calculate_path_weight(graph, path):
    total = 0

    for u, v in zip(path, path[1:]):
        for neighbor, weight in graph[u]:
            if neighbor == v:
                total += weight
                break

    return total


def test_random_graphs():
    rng = random.Random(42)

    number_of_graphs = 200
    max_k = 5

    for test_number in range(number_of_graphs):
        n = rng.randint(4, 10)
        source = rng.randrange(n)
        target = rng.randrange(n)

        while target == source:
            target = rng.randrange(n)

        k = rng.randint(1, max_k)

        graph, nx_graph = generate_random_graph(n, rng)

        our_paths = yen_k_shortest_paths(
            graph, source, target, k
        )

        try:
            reference_paths = list(
                nx.shortest_simple_paths(
                    nx_graph, source, target, weight="weight"
                )
            )[:k]
        except nx.NetworkXNoPath:
            reference_paths = []

        our_distances = [distance for path, distance in our_paths]

        reference_distances = [
            calculate_path_weight(graph, path)
            for path in reference_paths
        ]

        assert our_distances == reference_distances, (
            f"\nTest {test_number + 1} failed!"
            f"\nGraph: {graph}"
            f"\nSource: {source}, Target: {target}, k: {k}"
            f"\nOur results: {our_paths}"
            f"\nReference: {list(zip(reference_paths, reference_distances))}"
        )

        for path, distance in our_paths:
            assert path[0] == source
            assert path[-1] == target
            assert len(path) == len(set(path)), "Path is not simple!"
            assert calculate_path_weight(graph, path) == distance

    print(f"All {number_of_graphs} random tests passed!")


if __name__ == "__main__":
    test_random_graphs()
