"""Exact incidence norm comparison for selected edge vectors."""
from itertools import combinations

endpoint = 1
def apply(n, edges):
    out = [0]*n
    for i,j,w in edges:
        out[i] += w
        out[j] += endpoint*w
    return out

def energy(x):
    return sum(t*t for t in x)

count = graphs = 0
for n in range(1,6):
    pairs = list(combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        edges = [e for k,e in enumerate(pairs) if mask>>k & 1]
        graphs += 1
        for mode in range(2):
            es = [(i,j,1 if mode == 0 else (-1)**k*(1+k%3))
                  for k,(i,j) in enumerate(edges)]
            g = energy(apply(n,es))
            for sub in range(1,1<<n):
                H = {i for i in range(n) if sub>>i & 1}
                h = [(i,j,abs(w)) for i,j,w in es if i in H and j in H]
                y = [abs(w) for i,j,w in es if i not in H or j not in H]
                u = apply(n,h)
                v = max(H,key=lambda i:abs(u[i]))
                star = [(v,n+k,w) if u[v]>=0 else (n+k,v,w)
                        for k,w in enumerate(y)]
                new = energy(apply(n+len(y),h+star))
                assert new == energy(u)+2*abs(u[v])*sum(y)+energy(y)+sum(y)**2
                assert new >= g
                count += 1
print("Labeled graphs:",graphs,"induced subgraph and vector tests:",count)
