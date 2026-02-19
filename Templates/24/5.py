line = open("24var05.txt").readline().strip()
fr = line.split("A")

res = []
for i in range(1, len(fr) - 2023):
    f = "A".join(fr[i:i + 2023])
    res.append(len(f) + 2)
print(min(res))