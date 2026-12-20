def lookup(a, x):
    positions = {v: i for i, v in enumerate(a)}
    return positions.get(x, -1)


print(lookup([1, 4, 6, 8, 12], 8))
