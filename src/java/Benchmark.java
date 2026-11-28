
import java.io.*;
import java.util.*;

public class Benchmark {

    private static final int REPETITIONS = 10;
    private static final int WARMUP_RUNS = 2;

    private static Map<Integer, List<Dijkstra.Edge>> loadGraph(
            String filename, int n
    ) throws IOException {

        Map<Integer, List<Dijkstra.Edge>> graph = new HashMap<>();

        for (int i = 0; i < n; i++) {
            graph.put(i, new ArrayList<>());
        }

        try (BufferedReader reader = new BufferedReader(
                new FileReader(filename))) {

            String line;
            reader.readLine(); // Skip CSV header.

            while ((line = reader.readLine()) != null) {
                String[] parts = line.split(",");

                int u = Integer.parseInt(parts[0]);
                int v = Integer.parseInt(parts[1]);
                double weight = Double.parseDouble(parts[2]);

                graph.get(u).add(new Dijkstra.Edge(v, weight));
            }
        }

        return graph;
    }

    private static double measureMedian(
            Map<Integer, List<Dijkstra.Edge>> graph,
            int source,
            int target,
            int k
    ) {
        // Warm-up runs (not included in measurements).
        for (int i = 0; i < WARMUP_RUNS; i++) {
            Yen.yenKShortestPaths(graph, source, target, k);
        }

        double[] measurements = new double[REPETITIONS];

        for (int i = 0; i < REPETITIONS; i++) {
            long start = System.nanoTime();

            Yen.yenKShortestPaths(graph, source, target, k);

            long end = System.nanoTime();

            measurements[i] = (end - start) / 1_000_000_000.0;
        }

        Arrays.sort(measurements);

        // Median of 10 measurements.
        return (measurements[4] + measurements[5]) / 2.0;
    }

    public static void main(String[] args) throws IOException {

        int[] sizes = {20, 50, 100, 200, 300};
        int[] kValues = {1, 3, 5};

        String outputFile = "benchmarks/java_results.csv";

        try (BufferedWriter writer =
                     new BufferedWriter(new FileWriter(outputFile))) {

            writer.write(
                    "vertices,graph_id,edges,k,java_yen_seconds\n"
            );

            for (int n : sizes) {
                for (int graphId = 1; graphId <= 5; graphId++) {

                    String filename =
                            "benchmarks/data/graph_" + n
                            + "_" + graphId + ".csv";

                    Map<Integer, List<Dijkstra.Edge>> graph =
                            loadGraph(filename, n);

                    int edgeCount = graph.values()
                            .stream()
                            .mapToInt(List::size)
                            .sum();

                    for (int k : kValues) {

                        double time = measureMedian(
                                graph, 0, n - 1, k
                        );

                        writer.write(
                                n + "," + graphId + ","
                                + edgeCount + "," + k + ","
                                + time + "\n"
                        );

                        System.out.printf(
                                "n=%d, graph=%d, k=%d: "
                                + "Java Yen=%.6fs%n",
                                n, graphId, k, time
                        );
                    }
                }
            }
        }

        System.out.println(
                "\nResults saved to " + outputFile
        );
    }
}
