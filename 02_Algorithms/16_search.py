def linear(a, x):
    for i, v in enumerate(a):
        if v == x:
            return i
    return -1


print(linear([1, 4, 6, 8, 12], 8))
