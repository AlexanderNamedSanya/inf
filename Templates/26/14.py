with open("26var14.txt") as file:
    N = map(int, file.readline())
    A = [[] for i in range(100001)]
    for i in file.readlines():
        x, y = map(int, i.split())
        A[x].append(y)

for x in range(1, len(A)):
    M = [y + 2 for y in A[x] if y + 3 in A[x]]
    if len(M) > 0:
        print(x, max(M))
        break