from heapq import heappop, heappush


def astar(graph, start, goal, h):
    queue = [(h[start], 0, start)]
    best = {start: 0}
    while queue:
        _, cost, v = heappop(queue)
        if cost != best[v]:
            continue
        if v == goal:
            return cost
        for u, w in graph[v]:
            new = cost + w
            if new < best.get(u, float("inf")):
                best[u] = new
                heappush(queue, (new + h[u], new, u))
    return None


print(
    astar(
        {1: [(2, 2), (3, 7)], 2: [(3, 1)], 3: []},
        1,
        3,
        {1: 2, 2: 1, 3: 0},
    )
)
