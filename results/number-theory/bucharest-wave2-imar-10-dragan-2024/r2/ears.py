# ears.py: base graph (ad.c format, first block of stdin) plus one new vertex adjacent to a clique
# of size 1..3 of the base graph (all choices).  Output in ad.c format.
import sys, itertools
tok=sys.stdin.read().split(); name=tok[0]; n=int(tok[1]); m=int(tok[2])
E=[(int(tok[3+2*k]),int(tok[4+2*k])) for k in range(m)]
adj={i:set() for i in range(n)}
for a,b in E: adj[a].add(b); adj[b].add(a)
cl=[(v,) for v in range(n)]+[e for e in E]+[t for t in itertools.combinations(range(n),3) if t[1] in adj[t[0]] and t[2] in adj[t[0]] and t[2] in adj[t[1]]]
for c in cl:
    F=E+[(v,n) for v in c]
    print(f"{name}+{'-'.join(map(str,c))} {n+1} {len(F)}")
    for a,b in F: print(a,b)
