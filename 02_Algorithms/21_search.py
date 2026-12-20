from bisect import bisect_left


def exponential(a, x):
    end = 1
    while end < len(a) and a[end] < x:
        end *= 2
    i = bisect_left(a, x, end // 2, min(end + 1, len(a)))
    return i if i < len(a) and a[i] == x else -1


print(exponential([1, 4, 6, 8, 12], 8))
