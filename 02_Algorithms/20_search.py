def interpolate(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi and a[lo] <= x <= a[hi]:
        if a[lo] == a[hi]:
            return lo
        i = lo + (x - a[lo]) * (hi - lo) // (a[hi] - a[lo])
        if a[i] == x:
            return i
        if a[i] < x:
            lo = i + 1
        else:
            hi = i - 1
    return -1


print(interpolate([1, 4, 6, 8, 12], 8))
