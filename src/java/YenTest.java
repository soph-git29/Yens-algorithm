
import java.util.*;

public class YenTest {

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

        List<Yen.PathResult> paths =
                Yen.yenKShortestPaths(graph, 0, 3, 3);

        double[] expectedDistances = {4, 5, 6};

        if (paths.size() != 3) {
            throw new AssertionError("Expected 3 paths, got " + paths.size());
        }

        for (int i = 0; i < paths.size(); i++) {
            System.out.println(paths.get(i));

            if (paths.get(i).distance != expectedDistances[i]) {
                throw new AssertionError(
                        "Incorrect distance at position " + i
                );
            }
        }

        System.out.println("All Yen tests passed!");
    }
}
