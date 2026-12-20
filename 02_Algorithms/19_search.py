from math import isqrt


def jump(a, x):
    step = max(1, isqrt(len(a)))
    for i in range(0, len(a), step):
        end = min(i + step, len(a))
        if a[end - 1] >= x:
            for j in range(i, end):
                if a[j] == x:
                    return j
            break
    return -1


print(jump([1, 4, 6, 8, 12], 8))
