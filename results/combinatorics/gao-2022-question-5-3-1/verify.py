"""Finite witness for Gao, Question 5.3.1. No graph matching is needed."""
from itertools import combinations
from collections import Counter

mates = [
162,157,158,159,160,161,143,144,145,
149,148,146,150,153,152,147,151,155,
154,156,118,117,122,121,130,119,123,
126,134,131,125,133,138,120,124,128,
136,132,127,135,139,140,129,137,142,
141,82,83,91,87,84,95,92,105,
86,94,99,109,104,89,85,97,93,
107,88,96,100,110,106,101,111,114,
90,98,103,113,108,102,112,115,116]

def inversions(w):
    # The coefficient at the smaller index decides the sign.
    result = set()
    for i, j in combinations(range(len(w)), 2):
        for s in (-1, 1):
            lead = w[i] if abs(w[i]) < abs(w[j]) else s*w[j]
            if lead < 0:
                result.add((i, j, s))
    return result

def reflect(x, i, j, sign):
    y = list(x)
    y[i], y[j] = sign*x[j], sign*x[i]
    return tuple(y)

def step(x, s):
    if s == len(x):
        return reflect(x, s-2, s-1, -1)
    return reflect(x, s-1, s, 1)

def interval(w, word):
    n = len(w)
    z = tuple(range(1, n+1))
    vertices = {z}
    for s in word:
        vertices |= {step(x, s) for x in vertices}
        z = step(z, s)
    assert z == w and len(word) == len(inversions(w))
    rank = {x: len(inversions(x)) for x in vertices}
    order = sorted(vertices, key=lambda x: (rank[x], x))
    number = {x: k for k, x in enumerate(order, 1)}
    edges = set()
    for x in vertices:
        for i, j in combinations(range(n), 2):
            for sign in (-1, 1):
                y = reflect(x, i, j, sign)
                if rank.get(y) == rank[x] + 1:
                    edges.add((number[x], number[y]))
    print("D", n, "ranks", [list(rank.values()).count(k)
                             for k in range(len(word)+1)], "covers", len(edges))
    return len(order), edges

w, v = (3, 4, -1, 5, -2), (3, -1, 4, -2)
coords = (0, 2, 3, 4)
assert {(coords.index(i), coords.index(j), s) for i, j, s in inversions(w)
        if i in coords and j in coords} == inversions(v)
print("D5 inversion set restricts to that of D4 example")
n, edges = interval(w, [1,2,1,3,2,4,3,5,3])
assert n == 162 and len(edges) == 621
assert sorted(mates) == list(range(82, 163))
dual = dict(enumerate(mates, 1))
dual.update({v: k for k, v in dual.items()})
assert {(dual[y], dual[x]) for x, y in edges} == edges
print("D5 certificate reverses every edge")
n, edges = interval(v, [1,2,1,3,2,4,2])
assert n == 54 and len(edges) == 162
outdeg, indeg = Counter(i for i, j in edges), Counter(j for i, j in edges)
bottom = sorted(outdeg[j] for i, j in edges if i == 1)
top = sorted(indeg[i] for i, j in edges if j == n)
assert bottom == [4,4,4,6] and top == [4,4,5,5]
print("D4 atom up-degrees", bottom, "coatom down-degrees", top)
