# АВЛ после удаления правого листа 5
t = [4, [2, [1, None, None], [3, None, None]], [5, None, None]]
t[2] = None
left = t[1]
t[1], left[2] = left[2], t
print(left[0], left[2][0])
# Чёрный узел с единственным красным потомком
node = [4, "black", [2, "red", None]]
node = node[2]
node[1] = "black"
print(node)
# B-дерево степени 2: удаление ключа 2 из корня
keys = [2]
a, b = [1], [3]
merged = a + [keys.pop()] + b
merged.remove(2)
print(merged)
