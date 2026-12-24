"""rgg.py n side seed : random unit-disk graph in [0,side]^2 (largest component). Writes edge list to stdout and
'# eta=... diam=... lemmaE(lam)=...' summary to stderr, eta = max (d_G - |p-q|)."""
import sys, math, random
from collections import deque
n,side,seed=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); random.seed(seed)
P=[(random.uniform(0,side),random.uniform(0,side)) for _ in range(n)]
adj=[[j for j in range(n) if j!=i and math.dist(P[i],P[j])<=1] for i in range(n)]
seen=[False]*n; best=[]
for s in range(n):
    if seen[s]: continue
    comp=[s]; seen[s]=True; q=deque([s])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if not seen[v]: seen[v]=True; comp.append(v); q.append(v)
    if len(comp)>len(best): best=comp
idx={v:k for k,v in enumerate(best)}; m=len(best)
E=[(idx[u],idx[v]) for u in best for v in adj[u] if v in idx and idx[u]<idx[v]]
eta=0; diam=0
for s in best:
    D={s:0}; q=deque([s])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v not in D: D[v]=D[u]+1; q.append(v)
    for t,dd in D.items(): eta=max(eta,dd-math.dist(P[s],P[t])); diam=max(diam,dd)
print(m,len(E)); print("\n".join(f"{a} {b}" for a,b in E))
print("# eta=%.3f diam=%d lemmaE:"%(eta,diam)+" ".join("%d:%.1f"%(l,4*eta+2*eta*diam/(l+1-eta)) for l in range(0,diam) if l+1-eta>0),file=sys.stderr)
