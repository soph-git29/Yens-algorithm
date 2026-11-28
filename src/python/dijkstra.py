import heapq
from math import inf


def dijkstra(graph, source, target, banned_nodes=None, banned_edges=None):
    """
    Finds the shortest path from source to target using Dijkstra's algorithm.

    Parameters:
        graph: adjacency list
        source: starting vertex
        target: destination vertex
        banned_nodes: vertices that cannot be visited
        banned_edges: edges that cannot be used

    Returns:
        (path, distance)
        If no path exists, returns (None, inf).
    """

    if banned_nodes is None:
        banned_nodes = set()

    if banned_edges is None:
        banned_edges = set()

    # If source or target is forbidden, no path is possible
    if source in banned_nodes or target in banned_nodes:
        return None, inf

    # Initial distances
    distances = {vertex: inf for vertex in graph}
    distances[source] = 0

    # Stores the previous vertex for path reconstruction
    previous = {}

    # Priority queue: (distance, vertex)
    priority_queue = [(0, source)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        # Ignore outdated queue entries
        if current_distance > distances[current_vertex]:
            continue

        # We reached the destination
        if current_vertex == target:
            break

        # Check all outgoing edges
        for neighbor, weight in graph[current_vertex]:

            # Skip forbidden vertices
            if neighbor in banned_nodes:
                continue

            # Skip forbidden edges
            if (current_vertex, neighbor) in banned_edges:
                continue

            new_distance = current_distance + weight

            # Relaxation step
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_vertex

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    # If the target is unreachable
    if distances[target] == inf:
        return None, inf

    # Reconstruct the path
    path = []
    current_vertex = target

    while current_vertex != source:
        path.append(current_vertex)
        current_vertex = previous[current_vertex]

    path.append(source)
    path.reverse()

    return path, distances[target]
