from itertools import combinations

text = open('24var02.txt').readline()
text = text.replace('-', '+').replace('++', '+ +')
text = text.replace('5', '1').replace('6', '1').replace('7', '1').replace('8', '1')
lines = text.split()

mx = 0
for l in lines:
    if len(l) > mx:
        for a, b in combinations(range(0, len(l)), 2):
            s = l[a:b+1].strip('+')
            if '+' in s and '+00' not in s and '+01' not in s and s[:2] not in '001':
                mx = max(mx, len(s))

# print(mx)

lines = text.split()
lines.sort(key=lambda l: len(l), reverse=True)
for l in lines:
    print(len(l), l, end='')
    input()

