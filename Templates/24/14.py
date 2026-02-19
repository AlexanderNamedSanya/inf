line = open('24var13-16.txt').readline()
while '000' in line:
    line = line.replace('000', '00 00')
frags = line.split()
res = [len(f) for f in frags]
print(max(res))
