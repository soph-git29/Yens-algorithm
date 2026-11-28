import heapq

from src.python.dijkstra import dijkstra


def yen_k_shortest_paths(graph, source, target, k):
    """
    Finds up to k shortest simple paths using Yen's algorithm.

    Returns:
        A list of (path, distance) tuples.
    """

    # Handle invalid k
    if k <= 0:
        return []

    # Step 1: Find the first shortest path
    first_path, first_distance = dijkstra(graph, source, target)

    # If no path exists, return an empty list
    if first_path is None:
        return []

    # A: paths already accepted as shortest
    accepted_paths = [(first_path, first_distance)]

    # B: candidate paths waiting to be selected
    candidates = []

    # Store paths to prevent duplicates
    candidate_paths = set()

    # Continue until we find k paths or run out of candidates
    while len(accepted_paths) < k:

        # Take the most recently accepted path
        previous_path = accepted_paths[-1][0]

        # Generate alternative paths
        for i in range(len(previous_path) - 1):

            # Spur node: the vertex where we try a different route
            spur_node = previous_path[i]

            # Root path: the beginning of the previous path
            root_path = previous_path[:i + 1]

            # Edges that must temporarily be forbidden
            banned_edges = set()

            for path, _ in accepted_paths:

                # If an accepted path has the same root,
                # forbid its next edge
                if (
                    len(path) > i + 1
                    and path[:i + 1] == root_path
                ):
                    banned_edges.add((path[i], path[i + 1]))

            # Forbid vertices in the root path,
            # except the spur node itself
            banned_nodes = set(root_path[:-1])

            # Find an alternative path from spur node to target
            spur_path, spur_distance = dijkstra(
                graph,
                spur_node,
                target,
                banned_nodes,
                banned_edges
            )

            if spur_path is not None:

                # Combine root path and spur path
                total_path = root_path[:-1] + spur_path

                # Calculate the weight of the root path
                root_distance = 0

                for j in range(len(root_path) - 1):
                    u = root_path[j]
                    v = root_path[j + 1]

                    for neighbor, weight in graph[u]:
                        if neighbor == v:
                            root_distance += weight
                            break

                total_distance = root_distance + spur_distance

                # Avoid duplicate candidate paths
                path_tuple = tuple(total_path)

                if path_tuple not in candidate_paths:

                    heapq.heappush(
                        candidates,
                        (total_distance, path_tuple)
                    )

                    candidate_paths.add(path_tuple)

        # If there are no more candidates, stop
        if not candidates:
            break

        # Select the candidate with the smallest distance
        distance, path = heapq.heappop(candidates)

        accepted_paths.append((list(path), distance))

    return accepted_paths
