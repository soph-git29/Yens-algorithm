
import csv

python_file = "benchmarks/python_results.csv"
java_file = "benchmarks/java_results.csv"
output_file = "benchmarks/combined_results.csv"

results = {}

# Read Python and NetworkX results
with open(python_file, newline="") as file:
    for row in csv.DictReader(file):
        key = (
            int(row["vertices"]),
            int(row["graph_id"]),
            int(row["k"])
        )

        results[key] = {
            "vertices": key[0],
            "graph_id": key[1],
            "edges": int(row["edges"]),
            "k": key[2],
            "python_yen_seconds": float(row["python_yen_seconds"]),
            "java_yen_seconds": None,
            "networkx_seconds": float(row["networkx_seconds"])
        }

# Read Java results
with open(java_file, newline="") as file:
    for row in csv.DictReader(file):
        key = (
            int(row["vertices"]),
            int(row["graph_id"]),
            int(row["k"])
        )

        if key not in results:
            raise ValueError(f"Missing Python result for {key}")

        results[key]["java_yen_seconds"] = float(
            row["java_yen_seconds"]
        )

# Verify that all results are present
if len(results) != 75:
    raise ValueError(f"Expected 75 results, got {len(results)}")

if any(row["java_yen_seconds"] is None for row in results.values()):
    raise ValueError("Some Java results are missing")

fieldnames = [
    "vertices",
    "graph_id",
    "edges",
    "k",
    "python_yen_seconds",
    "java_yen_seconds",
    "networkx_seconds"
]

with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()

    for key in sorted(results):
        writer.writerow(results[key])

print(f"Successfully combined {len(results)} measurements.")
print(f"Results saved to {output_file}")
