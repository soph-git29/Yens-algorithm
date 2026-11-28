
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("benchmarks/combined_results.csv")

os.makedirs("plots", exist_ok=True)

implementations = {
    "python_yen_seconds": "Python Yen",
    "java_yen_seconds": "Java Yen",
    "networkx_seconds": "NetworkX"
}

# Aggregate results across 5 graphs of each size
grouped = df.groupby(["vertices", "k"])

summary = grouped.agg({
    column: ["median", "min", "max"]
    for column in implementations
}).reset_index()

summary.to_csv("benchmarks/summary_results.csv", index=False)

for k in sorted(df["k"].unique()):
    subset = summary[summary["k"] == k]

    plt.figure(figsize=(10, 6))

    for column, label in implementations.items():
        medians = subset[(column, "median")]
        minimums = subset[(column, "min")]
        maximums = subset[(column, "max")]

        x = subset["vertices"]

        plt.plot(
            x,
            medians,
            marker="o",
            label=label
        )

        plt.fill_between(
            x,
            minimums,
            maximums,
            alpha=0.12
        )

    plt.title(f"Yen's Algorithm: Execution Time (k={k})")
    plt.xlabel("Number of vertices")
    plt.ylabel("Execution time (seconds)")
    plt.yscale("log")
    plt.xticks(sorted(df["vertices"].unique()))
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    filename = f"plots/final_comparison_k{k}.png"
    plt.savefig(filename, dpi=300)
    plt.close()

    print(f"Saved {filename}")

print("Summary saved to benchmarks/summary_results.csv")
