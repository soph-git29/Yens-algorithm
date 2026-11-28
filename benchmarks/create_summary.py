
import pandas as pd

df = pd.read_csv("benchmarks/combined_results.csv")

columns = [
    "python_yen_seconds",
    "java_yen_seconds",
    "networkx_seconds"
]

names = {
    "python_yen_seconds": "Python Yen (ms)",
    "java_yen_seconds": "Java Yen (ms)",
    "networkx_seconds": "NetworkX (ms)"
}

summary = (
    df.groupby(["vertices", "k"])[columns]
    .median()
    .mul(1000)
    .rename(columns=names)
    .reset_index()
)

summary.to_csv("benchmarks/report_table.csv", index=False)

print(summary.round(4).to_string(index=False))
print("\nSaved to benchmarks/report_table.csv")
