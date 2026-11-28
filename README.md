
# Yen's Algorithm — k Shortest Simple Paths

Implementation of Yen's algorithm for finding the k shortest simple paths in a directed weighted graph.

The project contains implementations in Python and Java, automated tests, and performance benchmarks compared with NetworkX.

## 1. Project structure

```text
Yens-algorithm/
├── src/
│   ├── python/
│   │   ├── dijkstra.py
│   │   └── yen.py
│   └── java/
│       ├── Dijkstra.java
│       ├── Yen.java
│       ├── Benchmark.java
│       └── *Test.java
├── tests/
├── benchmarks/
│   ├── data/
│   ├── generate_graphs.py
│   ├── benchmark_python.py
│   ├── compare_results.py
│   ├── plot_results.py
│   ├── create_summary.py
│   └── *.csv
├── plots/
├── report/
├── presentation/
└── requirements.txt
```

## 2. Algorithm

Yen's algorithm finds up to k shortest loopless (simple) paths between a source and a target vertex.

It uses Dijkstra's algorithm to find shortest paths and generates alternative paths by:
- splitting an accepted path into root and spur paths;
- temporarily removing selected edges and vertices;
- finding alternative spur paths;
- combining root and spur paths;
- selecting the shortest candidate.

## 3. Graph assumptions

The implementations assume:
- directed weighted graphs;
- no parallel edges;
- non-negative edge weights;
- paths must be simple (no repeated vertices).

If fewer than k paths exist, all available paths are returned.

## 4. Requirements

Python 3.13 or compatible version.

Install dependencies:

```bash
pip install -r requirements.txt
```

Java JDK is required to compile and run the Java implementation.

## 5. Running Python

Run commands from the project root.

Example:

```bash
PYTHONPATH=. python -c "from src.python.yen import yen_k_shortest_paths; print(yen_k_shortest_paths({0: [(1, 1), (2, 2)], 1: [(2, 1)], 2: []}, 0, 2, 2))"
```

## 6. Running Java

Compile:

```bash
javac src/java/*.java
```

Run the Java tests:

```bash
java -cp src/java DijkstraTest
java -cp src/java YenTest
java -cp src/java YenEdgeCaseTest
java -cp src/java YenRandomTest
```

## 7. Running Python tests

```bash
PYTHONPATH=. python tests/manual_tests.py
PYTHONPATH=. python tests/yen_tests.py
PYTHONPATH=. python tests/edge_case_tests.py
PYTHONPATH=. python tests/random_tests.py
```

## 8. Benchmarks

Generate test graphs:

```bash
PYTHONPATH=. python benchmarks/generate_graphs.py
```

Run Python benchmarks:

```bash
PYTHONPATH=. python benchmarks/benchmark_python.py
```

Run Java benchmarks:

```bash
javac src/java/*.java
java -cp src/java Benchmark
```

Combine results:

```bash
python benchmarks/compare_results.py
```

Generate plots:

```bash
python benchmarks/plot_results.py
```

Generate the summary table:

```bash
python benchmarks/create_summary.py
```

The experiments use 25 generated graphs:
- 5 graph sizes: 20, 50, 100, 200, and 300 vertices;
- 5 graph instances per size;
- k = 1, 3, and 5;
- 10 timing repetitions after 2 warm-up runs.

Python and Java implementations are compared with NetworkX's `shortest_simple_paths`.

## 9. Results

Benchmark results are stored in `benchmarks/`.

Final comparison plots are stored in `plots/`.

## 10. Limitations

The implementations do not support parallel edges or negative edge weights.

Benchmark results depend on the machine and runtime environment.
