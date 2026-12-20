def rotate_right(t):
    left = t[1]
    t[1] = left[2]
    left[2] = t
    return left


# После вставки 1 в дерево с ключами 3 и 2
root = [3, [2, [1, None, None], None], None]
root = rotate_right(root)
print(root[1][0], root[0], root[2][0])
# Красные родитель и дядя при чёрном корне
color = {3: "black", 2: "red", 4: "red", 1: "red"}
if color[2] == color[4] == "red":
    color[2] = color[4] = "black"
    color[3] = "black"
print(color)
