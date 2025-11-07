nums = [int(l) for l in open('17var01.txt')]

m = min(nums)
res = []
for i in range(0, len(nums) - 1):
    a, b = nums[i], nums[i + 1]
    if a % 27 == m or b % 27 == m:
        res.append(a + b)
print(len(res), max(res))