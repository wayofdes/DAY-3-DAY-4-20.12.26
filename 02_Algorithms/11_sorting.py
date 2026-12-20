def bucket(a):
    bins = {}
    for x in a:
        bins.setdefault(x // 10, []).append(x)
    return [x for k in sorted(bins) for x in sorted(bins[k])]


print(bucket([24, 3, 12, 3, 0]))
