from turtle import *


# speed(10000)
k = 50
tracer(0)

pendown()
left(90)
begin_fill()
for i in range(4):
    forward(9 * k)
    right(90)
end_fill()
penup()
canvas = getcanvas()
cnt = 0
points = [['' for i in range(200)] for j in range(200)]
for x in range(-50 * k, 50 * k, k):
    for y in range(-50 * k, 50 * k, k):
        point = canvas.find_overlapping(x, y, x, y)
        if len(point) > 0:
            points[y // k + 100][x // k + 100] = point
            cnt += 1


for p in points:
    print(p)
print(cnt)
done()


