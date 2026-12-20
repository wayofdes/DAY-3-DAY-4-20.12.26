def rabin_karp(text, pat):
    m = len(pat)
    if not m:
        return 0
    base, mod = 257, 1000003
    power = pow(base, m - 1, mod)
    target = window = 0
    for a, b in zip(pat, text):
        target = (target * base + ord(a)) % mod
        window = (window * base + ord(b)) % mod
    for i in range(len(text) - m + 1):
        if window == target and text[i : i + m] == pat:
            return i
        if i + m < len(text):
            window -= ord(text[i]) * power
            window = (window * base + ord(text[i + m])) % mod
    return -1


print(rabin_karp("abracadabra", "cada"))
