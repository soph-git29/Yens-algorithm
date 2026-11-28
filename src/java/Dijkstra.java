import java.util.*;

public class Dijkstra {

    static class Edge {
        int to;
        double weight;

        Edge(int to, double weight) {
            this.to = to;
            this.weight = weight;
        }
    }

    static class Result {
        List<Integer> path;
        double distance;

        Result(List<Integer> path, double distance) {
            this.path = path;
            this.distance = distance;
        }
    }

    static class Node implements Comparable<Node> {
        int vertex;
        double distance;

        Node(int vertex, double distance) {
            this.vertex = vertex;
            this.distance = distance;
        }

        @Override
        public int compareTo(Node other) {
            return Double.compare(this.distance, other.distance);
        }
    }

    public static Result dijkstra(
            Map<Integer, List<Edge>> graph,
            int source,
            int target,
            Set<Integer> bannedNodes,
            Set<String> bannedEdges
    ) {
        Map<Integer, Double> distances = new HashMap<>();
        Map<Integer, Integer> previous = new HashMap<>();

        for (int vertex : graph.keySet()) {
            distances.put(vertex, Double.POSITIVE_INFINITY);
        }

        if (!graph.containsKey(source) || !graph.containsKey(target)) {
            return new Result(null, Double.POSITIVE_INFINITY);
        }

        if (bannedNodes.contains(source) || bannedNodes.contains(target)) {
            return new Result(null, Double.POSITIVE_INFINITY);
        }

        distances.put(source, 0.0);

        PriorityQueue<Node> queue = new PriorityQueue<>();
        queue.add(new Node(source, 0.0));

        while (!queue.isEmpty()) {
            Node current = queue.poll();

            int u = current.vertex;

            if (current.distance > distances.get(u)) {
                continue;
            }

            if (u == target) {
                break;
            }

            for (Edge edge : graph.get(u)) {
                int v = edge.to;

                if (bannedNodes.contains(v)) {
                    continue;
                }

                String edgeKey = u + "->" + v;

                if (bannedEdges.contains(edgeKey)) {
                    continue;
                }

                double newDistance = distances.get(u) + edge.weight;

                if (newDistance < distances.get(v)) {
                    distances.put(v, newDistance);
                    previous.put(v, u);

                    queue.add(new Node(v, newDistance));
                }
            }
        }

        double distance = distances.get(target);

        if (Double.isInfinite(distance)) {
            return new Result(null, Double.POSITIVE_INFINITY);
        }

        List<Integer> path = new ArrayList<>();
        int current = target;

        while (current != source) {
            path.add(current);
            current = previous.get(current);
        }

        path.add(source);
        Collections.reverse(path);

        return new Result(path, distance);
    }
}
