line = open('24var07.txt').readline()
frags = [f for f in line.split('A')]
res = []
for i in range(1, len(frags) - 499):
    s = 'A'.join(frags[i:i+499])
    res += [len(s) + 2]
print(min(res))