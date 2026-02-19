line = open('24var01.txt').readline()

line = line.replace('-', '+')
line = line.replace('++', '+ +')
line = line.replace('++', '+ +')
line = line.replace('+0+', '+1+')
line = line.replace('+0', '+0 ')
while ' 0' in line:
    line = line.replace(' 0', ' ')

fr = line.split()

res = []

for f in fr:
    if len(f) > 1:
        if f[0] == '+':
            f = f[1:]
        if f[-1] == '+':
            f = f[:-1]
    res.append(len(f))
print(max(res))