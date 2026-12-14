"""Stationary supports. The chance vertex always uses both edges."""

from itertools import product

edges = {"A": "BC", "B": "AE", "C": "DB"}
values = {"D": (-1, 2), "E": (-2, 1), "infinite": (0, 0)}


def outcome(a, b):
    g = dict(edges, A=a, B=b)
    reach = {"A"}
    for _ in g:
        reach.update({v for u in reach if u in g for v in g[u]})
    sinks = reach & {"D", "E"}
    can_stop = sinks.copy()
    for _ in g:
        can_stop.update({u for u in reach if u in g and set(g[u]) & can_stop})
    if reach - can_stop:
        sinks.add("infinite")
    return max(values[t][0] for t in sinks), min(values[t][1] for t in sinks)


for a, b in product(("B", "C", "BC"), ("A", "E", "AE")):
    x, y = outcome(a, b)
    gains = ["A->" + u for u in "BC" if outcome(u, b)[0] > x]
    gains += ["B->" + v for v in "AE" if outcome(a, v)[1] > y]
    assert gains
    print(a, b, (x, y), "profitable:", *gains)
