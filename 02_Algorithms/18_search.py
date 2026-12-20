def ternary(a, x):
    l, r = 0, len(a) - 1
    while l <= r:
        d = (r - l) // 3
        i, j = l + d, r - d
        if a[i] == x:
            return i
        if a[j] == x:
            return j
        if x < a[i]:
            r = i - 1
        elif x > a[j]:
            l = j + 1
        else:
            l, r = i + 1, j - 1
    return -1


print(ternary([1, 4, 6, 8, 12], 8))
