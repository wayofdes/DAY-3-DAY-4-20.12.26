import heapq


def heap_sort(a):
    heapq.heapify(a)
    return [heapq.heappop(a) for _ in range(len(a))]


print(heap_sort([24, 3, 12, 3, 0]))
