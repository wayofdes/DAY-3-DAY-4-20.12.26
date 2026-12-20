def comb(a):
    gap = len(a)
    changed = True
    while gap > 1 or changed:
        gap = max(1, int(gap / 1.3))
        changed = False
        for i in range(len(a) - gap):
            j = i + gap
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
                changed = True
    return a


print(comb([24, 3, 12, 3, 0]))
