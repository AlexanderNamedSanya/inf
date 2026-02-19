with open('26var02.txt') as file:
    N, M, K = [int(i) for i in file.readline().split()]
    ships = [[] for i in range(K + 1)]
    for line in file.readlines():
        a, b = [int(i) for i in line.split()]
        ships[b] += [a]

res = [0, 0]

for i in range(1, K + 1 - 2):
    cols = [ships[i], ships[i + 1], ships[i + 2]]
    a = []
    for col in cols:
        if len(col) > 0:
            a.append(min(col) - 1)
        else:
            a.append(M + 1 - 1)
    r = min(a)
    c = i + 2
    if res[0] <= r:
        res = [r, c]

print(*res)
