# Индексы объектов служат адресами
memory = [[2], [1], [], [0]]
roots = [0]
marked = set()
todo = roots.copy()
while todo:
    i = todo.pop()
    if i not in marked:
        marked.add(i)
        todo.extend(memory[i])
for i in range(len(memory)):
    if i not in marked:
        memory[i] = None
move = {old: new for new, old in enumerate(sorted(marked))}
compact = [[move[j] for j in memory[i]] for i in sorted(marked)]
roots = [move[i] for i in roots]
print(compact, roots)
