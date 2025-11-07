# 67890 98765

rows = {i: [] for i in range(1, 100_001)}
res = []

with open('26var13.txt') as file:
    N = int(file.readline())
    for line in file:
        x, y = [int(l) for l in line.split()]
        rows[x].append(y)

for row, pxls in rows.items():
    pxls.sort()
    for i in range(0, len(pxls) - 1):
        a, b = pxls[i], pxls[i + 1]
        if a + 3 == b:
            res.append([row, a, b])

for r in res:
    print(*r)

