
import random
import json
import os


def generate_graph(n, probability, seed):
    rng = random.Random(seed)
    graph = {i: [] for i in range(n)}

    # Guarantee a path from source (0) to target (n-1)
    for u in range(n - 1):
        weight = rng.randint(1, 20)
        graph[u].append([u + 1, weight])

    # Add random directed edges
    for u in range(n):
        for v in range(n):
            if u != v and rng.random() < probability:
                # Avoid duplicate edges
                if not any(edge[0] == v for edge in graph[u]):
                    weight = rng.randint(1, 20)
                    graph[u].append([v, weight])

    return graph


def save_graph(graph, n, graph_id):
    data = {
        "n": n,
        "source": 0,
        "target": n - 1,
        "graph": graph
    }

    base = f"benchmarks/data/graph_{n}_{graph_id}"

    with open(base + ".json", "w") as file:
        json.dump(data, file)

    with open(base + ".csv", "w") as file:
        file.write("source,target,weight\n")

        for u, edges in graph.items():
            for v, weight in edges:
                file.write(f"{u},{v},{weight}\n")

    return sum(len(edges) for edges in graph.values())


def main():
    os.makedirs("benchmarks/data", exist_ok=True)

    configurations = [
        (20, 0.15),
        (50, 0.10),
        (100, 0.05),
        (200, 0.03),
        (300, 0.02)
    ]

    graphs_per_size = 5

    for n, probability in configurations:
        for graph_id in range(1, graphs_per_size + 1):
            seed = 42 + n * 10 + graph_id

            graph = generate_graph(n, probability, seed)
            edge_count = save_graph(graph, n, graph_id)

            print(
                f"Generated graph {n}_{graph_id}: "
                f"{n} vertices, {edge_count} edges"
            )


if __name__ == "__main__":
    main()
