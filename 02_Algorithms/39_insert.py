heap = [2, 5, 4]
heap.append(1)
i = len(heap) - 1
while i:
    parent = (i - 1) // 2
    if heap[parent] <= heap[i]:
        break
    heap[parent], heap[i] = heap[i], heap[parent]
    i = parent
print(heap)
