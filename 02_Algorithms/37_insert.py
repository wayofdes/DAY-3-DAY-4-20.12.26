def insert(t, x):
    if t is None:
        return [x, None, None]
    if x < t[0]:
        t[1] = insert(t[1], x)
    if x > t[0]:
        t[2] = insert(t[2], x)
    return t


root = None
for x in [5, 3, 7]:
    root = insert(root, x)
print(root)
