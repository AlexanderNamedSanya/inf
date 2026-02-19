line = open('24var09.txt').readline()
frags = [f for f in line.split('A')]
res = []
for i in range(0, len(frags) - 3):
    s = 'A'.join(frags[i:i + 4])
    res += [len(s)]
print(max(res))