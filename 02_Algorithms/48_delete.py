heap = [1, 3, 2, 7, 5, 4]
minimum = heap[0]
heap[0] = heap.pop()
i = 0
while 2 * i + 1 < len(heap):
    child = 2 * i + 1
    if child + 1 < len(heap) and heap[child + 1] < heap[child]:
        child += 1
    if heap[i] <= heap[child]:
        break
    heap[i], heap[child] = heap[child], heap[i]
    i = child
print(minimum, heap)
