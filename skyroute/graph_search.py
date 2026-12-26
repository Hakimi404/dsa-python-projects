from collections import deque


def bfs(graph, start, target):
    """Return the path with the fewest stops, or None."""
    if start == target:
        return [start]
    queue = deque([[start]])
    visited = {start}
    while queue:
        path = queue.popleft()
        for neighbor in graph[path[-1]]:
            if neighbor in visited:
                continue
            if neighbor == target:
                return path + [neighbor]
            visited.add(neighbor)
            queue.append(path + [neighbor])
    return None


def dfs(graph, current, target, visited=None):
    """Return True if there is any way from current to target."""
    if visited is None:
        visited = set()
    visited.add(current)
    if current == target:
        return True
    return any(
        dfs(graph, neighbor, target, visited)
        for neighbor in graph[current]
        if neighbor not in visited
    )
