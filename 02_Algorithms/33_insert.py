buffer = [1, 2]
size = 2
if size == len(buffer):
    bigger = [None] * max(1, 2 * size)
    bigger[:size] = buffer
    buffer = bigger
buffer[size] = 3
size += 1
print(buffer[:size], len(buffer))
