def dfs(graph, start):
    stack = [start]
    seen = set()
    order = []
    while stack:
        v = stack.pop()
        if v not in seen:
            seen.add(v)
            order.append(v)
            stack.extend(reversed(graph[v]))
    return order


print(dfs({1: [2, 3], 2: [4], 3: [], 4: []}, 1))
