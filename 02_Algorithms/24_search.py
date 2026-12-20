from collections import deque


def bfs(graph, start):
    queue = deque([start])
    seen = {start}
    order = []
    while queue:
        v = queue.popleft()
        order.append(v)
        for u in graph[v]:
            if u not in seen:
                seen.add(u)
                queue.append(u)
    return order


print(bfs({1: [2, 3], 2: [4], 3: [], 4: []}, 1))
