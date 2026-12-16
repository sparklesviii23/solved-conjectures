# Replay: python3 -I delta.py N   -- all matroids on <= N elements (by bases), Delta profiles, collisions among
# non-isomorphic connected matroids of equal size and rank.
# Delta_{B1,B2} = number of unordered pairs {J1,J2} of bases with J1 (+) J2 = B1 (+) B2 as multisets (arXiv:2611.39094).
import sys, itertools
from collections import Counter, defaultdict
N=int(sys.argv[1])
def is_matroid(B):
    Bs=set(B)
    for b1 in B:
        for b2 in B:
            for x in b1-b2:
                if not any((b1-{x})|{y} in Bs for y in b2-b1): return False
    return True
def canon(n,B):
    best=None
    for p in itertools.permutations(range(n)):
        c=tuple(sorted(tuple(sorted(p[i] for i in b)) for b in B))
        if best is None or c<best: best=c
    return best
def connected(n,B):
    # connected iff no proper separator: use circuits? simple: M connected iff for every partition E=X|Y nonempty, r(X)+r(Y)>r(E)
    r=len(next(iter(B)))
    def rank(X): return max(len(b&X) for b in B)
    for mask in range(1,2**n-1):
        X=frozenset(i for i in range(n) if mask>>i&1); Y=frozenset(range(n))-X
        if rank(X)+rank(Y)==r: return False
    return True
def profile(B):
    Bs=list(B); prof=defaultdict(Counter)
    for i in range(len(Bs)):
        for j in range(i,len(Bs)):
            b1,b2=Bs[i],Bs[j]; ms=Counter(b1)+Counter(b2); d=len(b1-b2)
            cnt=0
            for a in range(len(Bs)):
                for c in range(a,len(Bs)):
                    if Counter(Bs[a])+Counter(Bs[c])==ms: cnt+=1
            prof[d][cnt]+=1
    return tuple(sorted((d,tuple(sorted(c.items()))) for d,c in prof.items()))
seen={}
groups=defaultdict(list)
for n in range(2,N+1):
    E=range(n)
    for r in range(1,n):
        subs=[frozenset(c) for c in itertools.combinations(E,r)]
        for k in range(1,2**len(subs)):
            B=[subs[i] for i in range(len(subs)) if k>>i&1]
            if not is_matroid(B): continue
            if not connected(n,B): continue
            c=canon(n,B)
            if (n,c) in seen: continue
            seen[(n,c)]=1
            groups[(n,r,profile(B))].append(c)
coll={k:v for k,v in groups.items() if len(v)>1}
print('connected matroids:',len(seen),'| profile collisions:',len(coll))
for (n,r,p),v in list(coll.items())[:5]: print('n',n,'r',r,'matroids',v,'profile',p)
