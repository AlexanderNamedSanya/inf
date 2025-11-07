line = open('24var08.txt').readline()
frags = line.split('A')
res = []
for i in range(len(frags) - 700):
    f = 'A'.join(frags[i:i+701])
    if 'E' not in f:
        res.append(f)
res = [len(r) for r in res]
print(max(res))

