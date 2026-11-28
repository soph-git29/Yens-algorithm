from src.python.dijkstra import dijkstra
from math import inf


graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}


# Test 1: Normal shortest path
path, distance = dijkstra(graph, 0, 3)

assert path == [0, 2, 1, 3]
assert distance == 4

print("Test 1 passed")


# Test 2: Banned edge
path, distance = dijkstra(
    graph,
    0,
    3,
    banned_edges={(2, 1)}
)

assert path == [0, 1, 3]
assert distance == 5

print("Test 2 passed")


# Test 3: Banned vertex
path, distance = dijkstra(
    graph,
    0,
    3,
    banned_nodes={1}
)

assert path == [0, 2, 3]
assert distance == 6

print("Test 3 passed")


# Test 4: Unreachable target
path, distance = dijkstra(graph, 3, 0)

assert path is None
assert distance == inf

print("Test 4 passed")


# Test 5: Source equals target
path, distance = dijkstra(graph, 2, 2)

assert path == [2]
assert distance == 0

print("Test 5 passed")


print("\nAll tests passed!")
