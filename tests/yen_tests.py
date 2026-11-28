from src.python.yen import yen_k_shortest_paths


graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}


# Test 1: Find 3 shortest paths
paths = yen_k_shortest_paths(graph, 0, 3, 3)

print("Test 1: Three shortest paths")

for path, distance in paths:
    print(path, "Distance:", distance)

assert len(paths) == 3

assert [distance for _, distance in paths] == [4, 5, 6]

print("Test 1 passed!")


# Test 2: Find only 2 shortest paths
paths = yen_k_shortest_paths(graph, 0, 3, 2)

assert len(paths) == 2
assert [distance for _, distance in paths] == [4, 5]

print("Test 2 passed!")


# Test 3: Request more paths than possible
paths = yen_k_shortest_paths(graph, 0, 3, 10)

assert len(paths) == 3

print("Test 3 passed!")


# Test 4: No path exists
paths = yen_k_shortest_paths(graph, 3, 0, 5)

assert paths == []

print("Test 4 passed!")


# Test 5: k = 0
paths = yen_k_shortest_paths(graph, 0, 3, 0)

assert paths == []

print("Test 5 passed!")


print("\nAll Yen tests passed!")
