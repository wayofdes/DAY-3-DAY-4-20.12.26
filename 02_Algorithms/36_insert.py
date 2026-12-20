chains = [[] for _ in range(3)]
slots = [None] * 3
for key in [1, 4]:
    i = key % 3
    chains[i].append(key)
    while slots[i] is not None:
        i = (i + 1) % 3
    slots[i] = key
print(chains, slots)
