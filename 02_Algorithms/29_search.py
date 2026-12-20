def boyer_moore(text, pat):
    last = {c: i for i, c in enumerate(pat)}
    pos = 0
    while pos <= len(text) - len(pat):
        j = len(pat) - 1
        while j >= 0 and pat[j] == text[pos + j]:
            j -= 1
        if j < 0:
            return pos
        pos += max(1, j - last.get(text[pos + j], -1))
    return -1


print(boyer_moore("abracadabra", "cada"))
