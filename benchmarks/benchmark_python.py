
import csv
import json
import glob
import os
import time
import statistics
import itertools
import networkx as nx

from src.python.yen import yen_k_shortest_paths


K_VALUES = [1, 3, 5]
REPETITIONS = 10
WARMUP_RUNS = 2


def measure_median(function):
    # Warm-up runs (not included in measurements)
    for _ in range(WARMUP_RUNS):
        function()

    measurements = []

    for _ in range(REPETITIONS):
        start = time.perf_counter()
        function()
        end = time.perf_counter()

        measurements.append(end - start)

    return statistics.median(measurements)


def benchmark_graph(filename):
    with open(filename) as file:
        data = json.load(file)

    n = data["n"]
    source = data["source"]
    target = data["target"]

    graph = {
        int(u): [(int(v), int(w)) for v, w in edges]
        for u, edges in data["graph"].items()
    }

    edge_count = sum(len(edges) for edges in graph.values())

    nx_graph = nx.DiGraph()

    for u, edges in graph.items():
        for v, weight in edges:
            nx_graph.add_edge(u, v, weight=weight)

    graph_id = int(os.path.basename(filename).split("_")[2].split(".")[0])

    results = []

    for k in K_VALUES:
        python_time = measure_median(
            lambda: yen_k_shortest_paths(graph, source, target, k)
        )

        networkx_time = measure_median(
            lambda: list(
                itertools.islice(
                    nx.shortest_simple_paths(
                        nx_graph, source, target, weight="weight"
                    ),
                    k
                )
            )
        )

        results.append({
            "vertices": n,
            "graph_id": graph_id,
            "edges": edge_count,
            "k": k,
            "python_yen_seconds": python_time,
            "networkx_seconds": networkx_time
        })

        print(
            f"n={n}, graph={graph_id}, k={k}: "
            f"Python Yen={python_time:.6f}s, "
            f"NetworkX={networkx_time:.6f}s"
        )

    return results


def main():
    files = sorted(
        glob.glob("benchmarks/data/graph_*_*.json"),
        key=lambda name: (
            int(os.path.basename(name).split("_")[1]),
            int(os.path.basename(name).split("_")[2].split(".")[0])
        )
    )

    all_results = []

    for filename in files:
        all_results.extend(benchmark_graph(filename))

    output_file = "benchmarks/python_results.csv"

    with open(output_file, "w", newline="") as file:
        fieldnames = [
            "vertices",
            "graph_id",
            "edges",
            "k",
            "python_yen_seconds",
            "networkx_seconds"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_results)

    print(f"\nResults saved to {output_file}")


if __name__ == "__main__":
    main()
