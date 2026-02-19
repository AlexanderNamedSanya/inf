f = open("24var03.txt").readline()
f = f.replace("*", "-")
f = f.replace("2", "1")
f = f.replace("3", "1")
f = f.replace("4", "1")
f = f.replace("5", "1")
f = f.replace("6", "1")
f = f.replace("7", "1")
f = f.replace("8", "1")
f = f.replace("9", "1")
f = f.replace("--", "- -")
f = f.replace("--", "- -")
f = f.replace("-0-", "-1-")
f = f.replace("-0", "-0 ")
f = f.replace(" 0", " ")

line = f.split(" ")

res = []
for i in line:
    if len(i) > 1:
        if i[0] == "-":
            i = i[1:]
        if i[-1] == "-":
            i = i[:-1]
        res.append(len(i))

print(max(res))