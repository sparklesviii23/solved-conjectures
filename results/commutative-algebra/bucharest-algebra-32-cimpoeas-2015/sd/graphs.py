# Non-isomorphic graphs on n vertices (brute-force canonical form). Prints: n m e1u e1v ...
import sys, itertools
n=int(sys.argv[1]); E=list(itertools.combinations(range(n),2)); seen=set()
perms=list(itertools.permutations(range(n)))
for mask in range(1<<len(E)):
    ed=[E[i] for i in range(len(E)) if mask>>i&1]
    can=min(tuple(sorted(tuple(sorted((p[u],p[v]))) for u,v in ed)) for p in perms)
    if can in seen: continue
    seen.add(can)
    print(n,len(can),' '.join(f'{u} {v}' for u,v in can))
