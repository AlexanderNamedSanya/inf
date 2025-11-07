line = open('24var17-20.txt').readline()
while 'ZX' in line or 'YX' in line or 'ZY' in line:
    line = line.replace('ZX', 'Z X')
    line = line.replace('YX', 'Y X')
    line = line.replace('ZY', 'Z Y')
frags = line.split()
res = [len(f) for f in frags]
print(max(res))
