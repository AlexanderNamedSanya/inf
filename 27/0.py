from random import *
from turtle import *
# from math import dist


def dist(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return ((x1 - x2)**2 + (y1 - y2)**2)**0.5


def clustering(data):
    clusters = []
    while data:
        cl = [data.pop()]
        for p in cl:
            tmp = [p1 for p1 in data if dist(p, p1) < 1]
            for p1 in tmp:
                cl.append(p1)
                data.remove(p1)
        clusters.append(cl)
    return clusters


def print_clusters(clusters):
    tracer(0)
    penup()
    for cl in clusters:
        color = random(), random(), random()
        for x, y in cl:
            goto(x * 50, y * 50)
            dot(5, color)
    done()


def find_centroid(cl):
    m = []
    for p in cl:
        d = 0
        for p1 in cl:
            d += dist(p, p1)
        m.append([d, p])
    return min(m)[1]


data = []
for line in open('27А.txt'):
    x, y = [float(i) for i in line.replace(',', '.').split()]
    data.append([x, y])

clusters = clustering(data)
for cl in clusters:
    print(len(cl))

print_clusters(clusters)
centroids = [find_centroid(cl) for cl in clusters]

px = sum(x for x, y in centroids) / len(centroids) * 10000
py = sum(y for x, y in centroids) / len(centroids) * 10000

print(int(px), int(py))
