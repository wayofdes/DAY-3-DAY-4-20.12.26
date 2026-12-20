import heapq


def intro(a, depth=None):
    if depth is None:
        depth = 2 * len(a).bit_length()
    if len(a) < 4:
        return sorted(a)
    if depth == 0:
        heapq.heapify(a)
        return [heapq.heappop(a) for _ in range(len(a))]
    p = a[len(a) // 2]
    left = intro([x for x in a if x < p], depth - 1)
    right = intro([x for x in a if x > p], depth - 1)
    return left + [x for x in a if x == p] + right


print(intro([24, 3, 12, 3, 0]))
