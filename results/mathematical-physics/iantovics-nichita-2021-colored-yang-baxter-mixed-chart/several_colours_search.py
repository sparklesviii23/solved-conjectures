"""Exhaustive search for several colours: python several_colours_search.py p n C [k].
Arrows (x,u,v), x in Z/n, colours u,v < C, values in P^2(GF(p)) with invertible R."""
import itertools, sys
p=int(sys.argv[1]); n=int(sys.argv[2]); C=int(sys.argv[3])
pts=set()
for v in itertools.product(range(p),repeat=3):
    if v==(0,0,0): continue
    i=next(j for j in range(3) if v[j]); inv=pow(v[i],p-2,p); pts.add(tuple(x*inv%p for x in v))
allowed=sorted(u for u in pts if ((u[2]-u[0])*(u[2]+u[1]))%p)
def ok(U1,U2,U3):
    d1,e1,k1=U1; d2,e2,k2=U2; d3,e3,k3=U3
    Pd,Pe,Pk=d2*d1,e2*e1,d1*k2+e2*k1
    return all(t%p==0 for t in (Pd*k3-Pk*d3, Pd*e3-Pe*d3, Pk*e3-Pe*k3, d2*(k1*e3-e1*k3)+d3*e1*k2))
arrows=[(x,u,v) for u in range(C) for v in range(C) for x in range(n)]
idx={a:i for i,a in enumerate(arrows)}
# constraints: (x,u,v),(y,v,w) -> (x+y,u,w)
cons=[(idx[(x,u,v)],idx[(y,v,w)],idx[((x+y)%n,u,w)]) for x in range(n) for y in range(n) for u in range(C) for v in range(C) for w in range(C)]
# backtracking in arrow order
bycheck={}
for c in cons:
    mx=max(c); bycheck.setdefault(mx,[]).append(c)
sols=[]
cur=[None]*len(arrows)
def bt(i):
    if i==len(arrows): sols.append(tuple(cur)); return
    for a in allowed:
        cur[i]=a
        if all(ok(cur[c[0]],cur[c[1]],cur[c[2]]) for c in bycheck.get(i,[])): bt(i+1)
    cur[i]=None
bt(0)
def typ(u):
    d,e,k=u
    return 'A' if d and e else ('Bd' if d else ('Be' if e else 'N'))
print(p,n,C,len(allowed),'solutions',len(sols))
from collections import Counter
pat=Counter(tuple(typ(u) for u in s) for s in sols)
for k,v in sorted(pat.items(),key=lambda t:-t[1])[:40]: print(v,k)
if len(sys.argv)>4:
    from collections import defaultdict
    g=defaultdict(list)
    for s in sols:
        loops=tuple(typ(s[idx[(0,u,u)]]) for u in range(C))
        g[loops].append(s)
    for k,v in sorted(g.items()):
        print(k,len(v))
        for s in v[:int(sys.argv[4])]:
            print('   ',{(u,w):s[idx[(0,u,w)]] for u in range(C) for w in range(C)})
