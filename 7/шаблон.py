from math import ceil
for N in range (1, 1000):
    if ceil(6 * N / 8) * 1567123 > 20 * 2**20:
        print(N)
        break