with open('26var05.txt') as file:
    N = int(file.readline())
    events = [[int(n) for n in l.split()] for l in file]

# N = 5
# events = [[20, 120], [90, 20], [147, 43], [150, 30], [120, 20]]

for i in range(0, len(events)):
    events[i] = [events[i][0], events[i][0] + events[i][1]]
events.sort(key=lambda x: x[1])
events_copy = events

res = []
while len(events) > 0:
    e = events[0]
    new_events = []
    for ev in events[1:]:
        if ev[0] >= e[1]:
            new_events.append(ev)
    events = new_events
    res.append(e)

res[-1] = max(events_copy)
print(len(res), res[-1][0] - res[-2][1])
