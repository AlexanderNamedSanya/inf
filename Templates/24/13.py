line = open("24var13-16.txt").readline()
fr = line.split("00")

res = []
for i in fr:
    res.append(len(i) + 2)

print(max(res))