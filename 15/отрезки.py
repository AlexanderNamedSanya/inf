res = []

for a1 in [10, 150, 160, 240, 250, 300]:
    for a2 in [10, 150, 160, 240, 250, 300]:
        for x in [8, 140, 155, 165, 245, 275]:
            f = ((160 < x < 250) <= (10 < x < 150)) or ((not (a1 < x < a2)) <= (240 < x < 300))
            if f == 0:
                break
        else:
            res.append(a2 - a1)

print(min(res))