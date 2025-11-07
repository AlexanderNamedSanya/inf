nums = [int(l) for l in open('17var05.txt')]

M = []
for n in nums:
    if n % 100 == 25:
        M.append(n)
m = min(M)

res = []
for i in range(2, len(nums)):
    A = [nums[i-2], nums[i-1], nums[i]]
    k = 0 # кол-во двузначных чисел
    for a in A:
        if 10 <= a < 100:
            k += 1
    if k == 1 and sum(A) < m:
        res.append(sum(A))
print(len(res), max(res))