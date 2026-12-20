def selection(a):
    for i in range(len(a)):
        j = min(range(i, len(a)), key=a.__getitem__)
        a[i], a[j] = a[j], a[i]
    return a


print(selection([24, 3, 12, 3, 0]))
