def F(a, b, m):
    if a + b >= 231:
        return m % 2 == 0
    if m == 0:
        return 0
    h = [F(a + 1, b, m - 1), F(a, b + 1, m - 1), F(a * 2, b, m - 1), F(a, b * 2, m - 1)]
    return any(h) if (m - 1) % 2 == 0 else all(h)


print('19', [s for s in range(1, 214) if F(17, s, 2)])
print('20', [s for s in range(1, 214) if not F(17, s, 1) and F(17, s, 3)])
print('21', [s for s in range(1, 214) if not F(17, s, 2) and F(17, s, 4)])