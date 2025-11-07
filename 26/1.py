with open("26var01.txt") as file:
    N, M, K = map(int, file.readline().split())
    res = [0, 0]
    A = [[] for i in range(K + 1)]
    for l in file.readlines():
        x, y = map(int, l.split())
        A[y].append(x)

for i in range(1, len(A) - 1):
    a, b = A[i], A[i + 1]
    c = a + b
    if len(c) > 0:
        mn = min(c) - 1
        if mn > res[0]:
            res[0] = mn
            res[1] = i
    else:
        res = [M, i]
print(*res)

