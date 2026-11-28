import java.util.*;

public class DijkstraTest {

    public static void main(String[] args) {

        Map<Integer, List<Dijkstra.Edge>> graph = new HashMap<>();

        graph.put(0, Arrays.asList(
                new Dijkstra.Edge(1, 4),
                new Dijkstra.Edge(2, 1)
        ));

        graph.put(1, Arrays.asList(
                new Dijkstra.Edge(3, 1)
        ));

        graph.put(2, Arrays.asList(
                new Dijkstra.Edge(1, 2),
                new Dijkstra.Edge(3, 5)
        ));

        graph.put(3, new ArrayList<>());

        Set<Integer> bannedNodes = new HashSet<>();
        Set<String> bannedEdges = new HashSet<>();

        Dijkstra.Result result = Dijkstra.dijkstra(
                graph, 0, 3, bannedNodes, bannedEdges
        );

        System.out.println("Path: " + result.path);
        System.out.println("Distance: " + result.distance);

        if (!result.path.equals(Arrays.asList(0, 2, 1, 3))
                || result.distance != 4.0) {
            throw new AssertionError("Dijkstra test failed!");
        }

        System.out.println("Test passed!");
    }
}
