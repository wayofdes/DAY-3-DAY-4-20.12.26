def insertion(a):
    for i in range(1, len(a)):
        x = a[i]
        while i and a[i - 1] > x:
            a[i] = a[i - 1]
            i -= 1
        a[i] = x
    return a


print(insertion([24, 3, 12, 3, 0]))
