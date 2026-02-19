line = open('24var10.txt').readline().strip()
frags = [len(l) for l in line.split('A')]
res = []
for i in range(1, len(frags) - 36):
    s = sum(frags[i:i + 34]) + 35
    res.append(s)
print(min(res))
