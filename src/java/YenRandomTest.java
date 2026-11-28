
import java.util.*;

public class YenRandomTest {

    static Random random = new Random(42);

    static class Path {
        List<Integer> nodes;
        double distance;

        Path(List<Integer> nodes, double distance) {
            this.nodes = new ArrayList<>(nodes);
            this.distance = distance;
        }
    }

    static void enumeratePaths(
            Map<Integer, List<Dijkstra.Edge>> graph,
            int current,
            int target,
            Set<Integer> visited,
            List<Integer> path,
            double distance,
            List<Path> allPaths
    ) {
        if (current == target) {
            allPaths.add(new Path(path, distance));
            return;
        }

        for (Dijkstra.Edge edge : graph.get(current)) {
            if (!visited.contains(edge.to)) {
                visited.add(edge.to);
                path.add(edge.to);

                enumeratePaths(
                        graph, edge.to, target,
                        visited, path,
                        distance + edge.weight,
                        allPaths
                );

                path.remove(path.size() - 1);
                visited.remove(edge.to);
            }
        }
    }

    static void testRandomGraphs() {
        int numberOfTests = 200;

        for (int test = 1; test <= numberOfTests; test++) {

            int n = 4 + random.nextInt(5);

            Map<Integer, List<Dijkstra.Edge>> graph = new HashMap<>();

            for (int i = 0; i < n; i++) {
                graph.put(i, new ArrayList<>());
            }

            for (int u = 0; u < n; u++) {
                for (int v = 0; v < n; v++) {
                    if (u != v && random.nextDouble() < 0.3) {
                        int weight = 1 + random.nextInt(10);
                        graph.get(u).add(new Dijkstra.Edge(v, weight));
                    }
                }
            }

            int source = random.nextInt(n);
            int target = random.nextInt(n);

            while (target == source) {
                target = random.nextInt(n);
            }

            int k = 1 + random.nextInt(5);

            // Get Yen's results
            List<Yen.PathResult> yenPaths =
                    Yen.yenKShortestPaths(graph, source, target, k);

            // Enumerate all simple paths using DFS
            List<Path> allPaths = new ArrayList<>();

            Set<Integer> visited = new HashSet<>();
            List<Integer> currentPath = new ArrayList<>();

            visited.add(source);
            currentPath.add(source);

            enumeratePaths(
                    graph, source, target,
                    visited, currentPath, 0,
                    allPaths
            );

            // Sort all paths by distance
            allPaths.sort(
                    Comparator.comparingDouble(p -> p.distance)
            );

            // Compare the first k distances
            int expectedSize = Math.min(k, allPaths.size());

            if (yenPaths.size() != expectedSize) {
                throw new AssertionError(
                        "Test " + test + ": incorrect number of paths"
                        + "\nExpected: " + expectedSize
                        + "\nActual: " + yenPaths.size()
                        + "\nGraph: " + graph
                );
            }

            for (int i = 0; i < expectedSize; i++) {
                double expected = allPaths.get(i).distance;
                double actual = yenPaths.get(i).distance;

                if (Double.compare(expected, actual) != 0) {
                    throw new AssertionError(
                            "Test " + test + " failed at path " + i
                            + "\nExpected distance: " + expected
                            + "\nActual distance: " + actual
                            + "\nGraph: " + graph
                    );
                }
            }
        }

        System.out.println(
                "All " + numberOfTests + " Java random tests passed!"
        );
    }

    public static void main(String[] args) {
        testRandomGraphs();
    }
}
