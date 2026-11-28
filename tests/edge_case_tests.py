from src.python.yen import yen_k_shortest_paths


# Test 1: Graph with a cycle
graph1 = {
    0: [(1, 1), (2, 3)],
    1: [(2, 1), (3, 5)],
    2: [(1, 1), (3, 1)],
    3: []
}

paths = yen_k_shortest_paths(graph1, 0, 3, 5)

assert len(paths) == 4

for path, distance in paths:
    assert len(path) == len(set(path)), "Path contains repeated vertices"

assert [distance for _, distance in paths] == [3, 4, 6, 9]

print("Test 1 passed: cycles")


# Test 2: Equal-length paths
graph2 = {
    0: [(1, 1), (2, 1)],
    1: [(3, 1)],
    2: [(3, 1)],
    3: []
}

paths = yen_k_shortest_paths(graph2, 0, 3, 2)

assert len(paths) == 2
assert [distance for _, distance in paths] == [2, 2]

print("Test 2 passed: equal-length paths")


# Test 3: Only one possible path
graph3 = {
    0: [(1, 2)],
    1: [(2, 3)],
    2: []
}

paths = yen_k_shortest_paths(graph3, 0, 2, 10)

assert len(paths) == 1
assert paths[0] == ([0, 1, 2], 5)

print("Test 3 passed: single path")


# Test 4: Source equals target
paths = yen_k_shortest_paths(graph3, 1, 1, 3)

assert paths == [([1], 0)]

print("Test 4 passed: source equals target")


# Test 5: k = 1
paths = yen_k_shortest_paths(graph2, 0, 3, 1)

assert len(paths) == 1
assert paths[0][1] == 2

print("Test 5 passed: k = 1")


# Test: zero-weight edges
graph4 = {
    0: [(1, 0), (2, 2)],
    1: [(2, 0), (3, 3)],
    2: [(3, 1)],
    3: []
}

paths4 = yen_k_shortest_paths(graph4, 0, 3, 5)

distances4 = [distance for path, distance in paths4]

assert distances4 == [1, 3, 3], (
    f"Zero-weight test failed: {paths4}"
)

for path, distance in paths4:
    assert len(path) == len(set(path))

print("Zero-weight test passed!")



print("\nAll edge case tests passed!")
