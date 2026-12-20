def remove(t, x):
    if not t:
        return None
    if x != t[0]:
        side = 1 if x < t[0] else 2
        t[side] = remove(t[side], x)
    elif not t[1] or not t[2]:
        return t[1] or t[2]
    else:
        successor = t[2]
        while successor[1]:
            successor = successor[1]
        t[0] = successor[0]
        t[2] = remove(t[2], t[0])
    return t


root = [5, [3, None, None], [7, [6, None, None], None]]
print(remove(root, 5))
