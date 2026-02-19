with open('26var08.txt') as file:
    N = int(file.readline())
    events = []
    for l in file:
        a, b, c = [int(o) for o in l.split()]
        events.append([a, min([b, c])])

for i in range(0, len(events)):
    events[i] = [events[i][0], events[i][0]+events[i][1]]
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
print(len(res), res[-1][0] - res[-2][-1])