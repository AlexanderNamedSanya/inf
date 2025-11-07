N = 94681235
divs = set()
for d in range(2, int(N**0.5) + 1):
    if N % d == 0:
        divs.add(d)
        divs.add(N // d)
len(divs)

F = max(divs) - min(divs)
for F in divs:
    if F != 0 and F // 11:
        print(N, F)
        break
