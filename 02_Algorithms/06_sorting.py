def quick(a):
    if len(a) < 2:
        return a
    p = a[len(a) // 2]
    less = quick([x for x in a if x < p])
    more = quick([x for x in a if x > p])
    return less + [x for x in a if x == p] + more


print(quick([24, 3, 12, 3, 0]))
