from collections import deque

stack = []
queue = deque()
for x in [5, 8]:
    stack.append(x)
    queue.append(x)
print(stack, list(queue))
