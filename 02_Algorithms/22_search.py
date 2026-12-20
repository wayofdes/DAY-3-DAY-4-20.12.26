def fibonacci(a, x):
    f, g = 0, 1
    while g < len(a):
        f, g = g, f + g
    offset = -1
    while g > 1:
        i = min(offset + g - f, len(a) - 1)
        if a[i] == x:
            return i
        if a[i] < x:
            offset = i
            f, g = g - f, f
        else:
            f, g = 2 * f - g, g - f
    i = offset + 1
    return i if i < len(a) and a[i] == x else -1


print(fibonacci([1, 4, 6, 8, 12], 8))
