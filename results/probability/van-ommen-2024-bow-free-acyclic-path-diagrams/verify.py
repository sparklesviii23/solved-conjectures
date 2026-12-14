"""Exact signed path enumeration for all labeled three-vertex diagrams."""
from collections import Counter
from itertools import permutations, product, combinations

pairs = list(combinations(range(3), 2))

def diagram(code):
    arrows, both = set(), set()
    for (a,b), c in zip(pairs,code):
        if c == 1: arrows.add((a,b))
        if c == 2: arrows.add((b,a))
        if c == 3: both.add((a,b))
    return arrows, both

def skeleton(g):
    return {tuple(sorted(e)) for e in g[0]} | g[1]

def collider(g):
    if len(skeleton(g)) != 2:
        return False
    return any(sum(b == v for a,b in g[0])+sum(v in e for e in g[1]) == 2
               for v in range(3))

def paths(g,v):
    yield (v,)
    for u,w in g[0]:
        if w == v:
            for p in paths(g,u):
                yield p+(v,)

def count(g,h,a,b,disjoint):
    tree = []
    def build(x):
        k = len(tree)
        tree.append([])
        children = [p for p,v in sorted(h[0]) if v == x]
        tree[k] = [x,children, [build(p) for p in children]]
        return k
    root, other = build(a), build(b)
    edges = [(root,0,other,0)]
    choices = []
    for k,(v,parents,children) in enumerate(tree):
        edges.extend((k,j+1,r,0) for j,r in enumerate(children))
        order = [v]+parents
        choices.append([(tuple(order[j] for j in p),
                         (-1)**sum(x>y for x,y in combinations(p,2)))
                        for p in permutations(range(len(order)))])
    result = Counter()
    for assignment in product(*choices):
        sign = 1
        for perm,t in assignment: sign *= t
        legs = []
        for u,i,v,j in edges:
            here = []
            for p,q in product(paths(g,assignment[u][0][i]),
                               paths(g,assignment[v][0][j])):
                top = tuple(sorted((p[0],q[0])))
                if top[0] != top[1] and top not in g[1]:
                    continue
                marks = [('t',)+top]
                for path in (p,q):
                    marks.extend(('a',s,t) for s,t in zip(path,path[1:]))
                here.append((u,set(p),v,set(q),marks))
            legs.append(here)
        for system in product(*legs):
            seen = [set() for _ in tree]
            mon = []
            for u,p,v,q,marks in system:
                if disjoint and (seen[u]&p or seen[v]&q):
                    break
                seen[u] |= p
                seen[v] |= q
                mon.extend(marks)
            else:
                result[tuple(sorted(mon))] += sign
    return {key:v for key,v in result.items() if v}

graphs = [diagram(c) for c in product(range(4),repeat=3)
          if c not in ((1,2,1),(2,1,2))]
assert len(graphs) == 62
tests = same = equivalent = 0
for g,h in product(graphs,repeat=2):
    if skeleton(g) != skeleton(h):
        continue
    same += 1
    ok = True
    for a,b in set(pairs)-skeleton(h):
        reduced = count(g,h,a,b,True)
        assert reduced == count(g,h,a,b,False)
        tests += 1
        ok &= not reduced
    # With a two-edge skeleton the missing pair is marginally
    # independent at a collider, conditionally independent otherwise.
    assert ok == (collider(g) == collider(h))
    equivalent += ok
print("Labeled diagrams:",len(graphs))
print("Ordered pairs:",len(graphs)**2,"same skeleton:",same,
      "equivalent:",equivalent)
print("Tree comparisons with and without cancellation:",tests)
