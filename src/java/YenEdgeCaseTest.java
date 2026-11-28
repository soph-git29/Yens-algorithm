
import java.util.*;

public class YenEdgeCaseTest {

    public static void main(String[] args) {

        // Test 1: Multiple paths with cycles in the graph
        Map<Integer, List<Dijkstra.Edge>> graph1 = new HashMap<>();

        graph1.put(0, Arrays.asList(
                new Dijkstra.Edge(1, 1),
                new Dijkstra.Edge(2, 3)
        ));
        graph1.put(1, Arrays.asList(
                new Dijkstra.Edge(2, 1),
                new Dijkstra.Edge(3, 5)
        ));
        graph1.put(2, Arrays.asList(
                new Dijkstra.Edge(1, 1),
                new Dijkstra.Edge(3, 1)
        ));
        graph1.put(3, new ArrayList<>());

        List<Yen.PathResult> paths1 =
                Yen.yenKShortestPaths(graph1, 0, 3, 5);

        double[] expected = {3, 4, 6, 9};

        if (paths1.size() != 4) {
            throw new AssertionError("Expected 4 paths, got " + paths1.size());
        }

        for (int i = 0; i < expected.length; i++) {
            if (paths1.get(i).distance != expected[i]) {
                throw new AssertionError("Incorrect distance in cycle test");
            }
        }

        // Test 2: Two paths with equal distances
        Map<Integer, List<Dijkstra.Edge>> graph2 = new HashMap<>();

        graph2.put(0, Arrays.asList(
                new Dijkstra.Edge(1, 1),
                new Dijkstra.Edge(2, 1)
        ));
        graph2.put(1, Arrays.asList(new Dijkstra.Edge(3, 1)));
        graph2.put(2, Arrays.asList(new Dijkstra.Edge(3, 1)));
        graph2.put(3, new ArrayList<>());

        List<Yen.PathResult> paths2 =
                Yen.yenKShortestPaths(graph2, 0, 3, 2);

        if (paths2.size() != 2
                || paths2.get(0).distance != 2
                || paths2.get(1).distance != 2) {
            throw new AssertionError("Equal distance test failed");
        }

        // Test 3: Only one possible path
        Map<Integer, List<Dijkstra.Edge>> graph3 = new HashMap<>();

        graph3.put(0, Arrays.asList(new Dijkstra.Edge(1, 2)));
        graph3.put(1, Arrays.asList(new Dijkstra.Edge(2, 3)));
        graph3.put(2, new ArrayList<>());

        List<Yen.PathResult> paths3 =
                Yen.yenKShortestPaths(graph3, 0, 2, 10);

        if (paths3.size() != 1 || paths3.get(0).distance != 5) {
            throw new AssertionError("Single path test failed");
        }

        // Test 4: Source equals target
        List<Yen.PathResult> paths4 =
                Yen.yenKShortestPaths(graph3, 1, 1, 5);

        if (paths4.size() != 1
                || !paths4.get(0).path.equals(Arrays.asList(1))
                || paths4.get(0).distance != 0) {
            throw new AssertionError("Source equals target test failed");
        }

        // Test 5: k = 0
        List<Yen.PathResult> paths5 =
                Yen.yenKShortestPaths(graph3, 0, 2, 0);

        if (!paths5.isEmpty()) {
            throw new AssertionError("k = 0 test failed");
        }


        // Test 6: Zero-weight edges
        Map<Integer, List<Dijkstra.Edge>> graph4 = new HashMap<>();

        graph4.put(0, Arrays.asList(
                new Dijkstra.Edge(1, 0),
                new Dijkstra.Edge(2, 2)
        ));
        graph4.put(1, Arrays.asList(
                new Dijkstra.Edge(2, 0),
                new Dijkstra.Edge(3, 3)
        ));
        graph4.put(2, Arrays.asList(
                new Dijkstra.Edge(3, 1)
        ));
        graph4.put(3, new ArrayList<>());

        List<Yen.PathResult> paths6 =
                Yen.yenKShortestPaths(graph4, 0, 3, 5);

        double[] expected6 = {1, 3, 3};

        if (paths6.size() != 3) {
            throw new AssertionError("Zero-weight test: incorrect path count");
        }

        for (int i = 0; i < expected6.length; i++) {
            if (paths6.get(i).distance != expected6[i]) {
                throw new AssertionError("Zero-weight test failed");
            }
        }

        System.out.println("Zero-weight test passed!");

        System.out.println("All Java Yen edge-case tests passed!");
    }
}
