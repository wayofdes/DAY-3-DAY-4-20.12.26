from heapq import heappop, heappush


def dijkstra(graph, start):
    dist = {start: 0}
    queue = [(0, start)]
    while queue:
        cost, v = heappop(queue)
        if cost != dist[v]:
            continue
        for u, w in graph[v]:
            new = cost + w
            if new < dist.get(u, float("inf")):
                dist[u] = new
                heappush(queue, (new, u))
    return dist


print(dijkstra({1: [(2, 2), (3, 7)], 2: [(3, 1)], 3: []}, 1))
