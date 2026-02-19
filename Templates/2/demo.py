from itertools import *


def f(x, y, z, w):
    return (y <= z) and (w == (x <= y)) and (not x)


for a in product([0, 1], repeat=7):
    table = [
        (0, 1, a[0], a[1]),
        (1, a[2], a[3], a[4]),
        (a[5], 0, 1, a[6])
    ]
    if len(table) == len(set(table)):
        for p in permutations('xyzw'):
            if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
                print(*p)
