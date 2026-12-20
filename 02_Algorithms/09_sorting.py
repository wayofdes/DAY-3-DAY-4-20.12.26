def counting(a):
    count = [0] * (max(a, default=0) + 1)
    for x in a:
        count[x] += 1
    return [x for x, n in enumerate(count) for _ in range(n)]


print(counting([24, 3, 12, 3, 0]))
