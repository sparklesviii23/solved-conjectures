"""Enumerate terminal-labelled 2-trees and solve the large-book residual problem."""
import sys
from functools import lru_cache
from check_dominance import distances


@lru_cache(None)
def shapes(t):
    # A rooted edge carries an unordered multiset of triangles. Each triangle
    # has an ordered pair of child edges because the root terminals are ordered.
    if not t:
        return ((),)
    items = []
    for weight in range(1,t+1):
        for left_size in range(weight):
            for left in shapes(left_size):
                for right in shapes(weight-1-left_size):
                    items.append((weight,(left,right)))

    def fill(first, left):
        if not left:
            yield ()
        else:
            for j in range(first,len(items)):
                weight,branch = items[j]
                if weight > left:
                    break
                for tail in fill(j,left-weight):
                    yield (branch,)+tail

    return tuple(fill(0,t))


def build(shape):
    edges = [(0,1)]
    n = 2

    def expand(u,v,forest):
        nonlocal n
        for left,right in forest:
            x = n
            n += 1
            edges.extend(((u,x),(x,v)))
            expand(u,x,left)
            expand(x,v,right)

    expand(0,1,shape)
    return n,edges


def residual(n,edges):
    # Orient the root edge 0 -> 1. List longest paths from 1 to 0.
    adj = [[] for _ in range(n)]
    for u,v in edges:
        adj[u].append(v)
        adj[v].append(u)
    paths = []

    def visit(path):
        if path[-1] == 0:
            paths.append(path)
        else:
            for v in adj[path[-1]]:
                if v not in path:
                    visit(path+(v,))

    visit((1,))
    longest = max(map(len,paths))-1
    if longest == n-1 or longest < 3:
        return longest,None
    best = [(-1,-1),(-1,-1)]
    seen = set()
    for path in paths:
        if len(path) != longest+1:
            continue
        pos = {v:i for i,v in enumerate(path)}
        forced = 0
        optional = []
        for i,(u,v) in enumerate(edges):
            if u not in pos or v not in pos:
                optional.append(1 << i)
            else:
                delta = pos[v]-pos[u]
                if delta == -1 or delta > 1:
                    forced |= 1 << i
        masks = [forced]
        for bit in optional:
            masks += [s | bit for s in masks]
        for s in masks:
            if s in seen:
                continue
            seen.add(s)
            arcs = [e[::-1] if s >> i & 1 else e for i,e in enumerate(edges)]
            flat = distances(arcs,n)
            if flat[n-1] != longest:  # row 1, column 0
                continue
            outward = [0]+list(flat[n-1:2*(n-1)])
            inward = [0]+[flat[i*(n-1)] for i in range(1,n)]
            # Each row excludes its diagonal. Add the two terminal self terms.
            linear = 2+sum(1+d for d in outward+inward if d)
            pair = (linear,sum(flat))
            strong = all(flat)
            best[strong] = max(best[strong],pair)
    assert best[1][0] >= 0
    return longest,best


if __name__ == '__main__':
    for n in range(3,int(sys.argv[1])+1):
        total = ham = short = tested = ties = 0
        for shape in shapes(n-2):
            total += 1
            order,edges = build(shape)
            assert order==n
            length,best = residual(n,edges)
            if length<3:
                short+=1
            elif length==n-1:
                ham+=1
            else:
                tested+=1
                if best[0]>best[1]:
                    print('lexicographic gap',edges,length,best,flush=True)
                    sys.exit()
                ties+=best[0]==best[1]
        print(n,total,short,ham,tested,ties,flush=True)
