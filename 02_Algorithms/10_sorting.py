def radix(a):
    place = 1
    while place <= max(a, default=0):
        bins = [[] for _ in range(10)]
        for x in a:
            bins[x // place % 10].append(x)
        a = [x for group in bins for x in group]
        place *= 10
    return a


print(radix([24, 3, 12, 3, 0]))
