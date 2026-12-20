def kmp(text, pat):
    if not pat:
        return 0
    pi = [0] * len(pat)
    j = 0
    for i in range(1, len(pat)):
        while j and pat[j] != pat[i]:
            j = pi[j - 1]
        if pat[i] == pat[j]:
            j += 1
        pi[i] = j
    j = 0
    for i, c in enumerate(text):
        while j and pat[j] != c:
            j = pi[j - 1]
        if pat[j] == c:
            j += 1
        if j == len(pat):
            return i - j + 1
    return -1


print(kmp("abracadabra", "cada"))
