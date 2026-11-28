
import java.util.*;

public class Yen {

    static class PathResult {
        List<Integer> path;
        double distance;

        PathResult(List<Integer> path, double distance) {
            this.path = new ArrayList<>(path);
            this.distance = distance;
        }

        @Override
        public String toString() {
            return path + " (distance: " + distance + ")";
        }
    }

    private static double calculatePathDistance(
            Map<Integer, List<Dijkstra.Edge>> graph,
            List<Integer> path
    ) {
        double distance = 0;

        for (int i = 0; i < path.size() - 1; i++) {
            int u = path.get(i);
            int v = path.get(i + 1);

            for (Dijkstra.Edge edge : graph.get(u)) {
                if (edge.to == v) {
                    distance += edge.weight;
                    break;
                }
            }
        }

        return distance;
    }

    public static List<PathResult> yenKShortestPaths(
            Map<Integer, List<Dijkstra.Edge>> graph,
            int source,
            int target,
            int k
    ) {
        List<PathResult> acceptedPaths = new ArrayList<>();

        if (k <= 0) {
            return acceptedPaths;
        }

        Dijkstra.Result initial = Dijkstra.dijkstra(
                graph, source, target,
                new HashSet<>(), new HashSet<>()
        );

        if (initial.path == null) {
            return acceptedPaths;
        }

        acceptedPaths.add(new PathResult(initial.path, initial.distance));

        PriorityQueue<PathResult> candidates = new PriorityQueue<>(
                Comparator.comparingDouble((PathResult p) -> p.distance)
                        .thenComparing(p -> p.path.toString())
        );

        Set<List<Integer>> candidatePaths = new HashSet<>();
        candidatePaths.add(new ArrayList<>(initial.path));

        while (acceptedPaths.size() < k) {
            PathResult previousPath =
                    acceptedPaths.get(acceptedPaths.size() - 1);

            List<Integer> previousNodes = previousPath.path;

            for (int i = 0; i < previousNodes.size() - 1; i++) {

                List<Integer> rootPath =
                        new ArrayList<>(previousNodes.subList(0, i + 1));

                int spurNode = rootPath.get(rootPath.size() - 1);

                Set<String> bannedEdges = new HashSet<>();

                for (PathResult accepted : acceptedPaths) {
                    List<Integer> path = accepted.path;

                    if (path.size() > i + 1
                        && path.subList(0, i + 1).equals(rootPath)) {

                        String edgeKey =
                                path.get(i) + "->" + path.get(i + 1);

                        bannedEdges.add(edgeKey);
                    }
                }

                Set<Integer> bannedNodes = new HashSet<>();

                for (int j = 0; j < rootPath.size() - 1; j++) {
                    bannedNodes.add(rootPath.get(j));
                }

                Dijkstra.Result spurResult = Dijkstra.dijkstra(
                        graph, spurNode, target,
                        bannedNodes, bannedEdges
                );

                if (spurResult.path != null) {
                    List<Integer> totalPath =
                            new ArrayList<>(rootPath);

                    totalPath.addAll(
                            spurResult.path.subList(1, spurResult.path.size())
                    );

                    if (!candidatePaths.contains(totalPath)) {
                        double totalDistance =
                                calculatePathDistance(graph, totalPath);

                        candidates.add(
                                new PathResult(totalPath, totalDistance)
                        );

                        candidatePaths.add(new ArrayList<>(totalPath));
                    }
                }
            }

            if (candidates.isEmpty()) {
                break;
            }

            acceptedPaths.add(candidates.poll());
        }

        return acceptedPaths;
    }
}
