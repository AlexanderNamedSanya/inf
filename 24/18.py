line = open('24var17-20.txt').readline()
line = line.replace('XY', 'X Y')
line = line.replace('XZ', 'X Z')
line = line.replace('YZ', 'Y Z')
a = [len(l) for l in line.split(' ')]
print(max(a))