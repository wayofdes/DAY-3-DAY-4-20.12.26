deleted = object()
slots = [None, 1, 4]
slots[1] = deleted


def find(key):
    for step in range(len(slots)):
        i = (key + step) % len(slots)
        if slots[i] is None:
            break
        if slots[i] is not deleted and slots[i] == key:
            return i
    return -1


print(find(1), find(4))
