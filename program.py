# Greedy Best-First Search

graph = {
    'S': [('A', 2), ('B', 1)],
    'A': [('G', 10)],
    'B': [('G', 4)],
    'G': []
}

h = {
    'S': 4,
    'A': 2,
    'B': 3,
    'G': 0
}


def cost_of(path):
    """Add up the actual edge costs of a finished path."""
    return sum(
        w
        for a, b in zip(path, path[1:])
        for n, w in graph[a]
        if n == b
    )


def greedy(start, goal):
    queue = [(h[start], [start])]

    while queue:
        queue.sort()

        _, path = queue.pop(0)
        node = path[-1]

        if node == goal:
            return path, cost_of(path)

        for n, w in graph[node]:
            queue.append((h[n], path + [n]))

    return None


path, cost = greedy('S', 'G')

print("Greedy path :", path)
print("Actual cost :", cost)
