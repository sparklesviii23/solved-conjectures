# check.py n d k file : independent check that the intervals [F,G] (bitmasks) partition
# {S subset [n] : d <= |S| <= k} with |F| >= d, F subset G, |G| = k  (truncated form, Lemma T).
# Uses set-based enumeration (no bit tricks shared with the generator).
import sys, itertools
n,d,k=map(int,sys.argv[1:4])
def toset(x): return frozenset(i for i in range(n) if x>>i&1)
seen={}
ok=True; cntI=0
for line in open(sys.argv[4]):
    a,b=map(int,line.split()); F,G=toset(a),toset(b); cntI+=1
    if not (F<=G and len(F)>=d and len(G)==k): ok=False; print("bad interval",a,b); break
    rest=sorted(G-F)
    for r in range(len(rest)+1):
        for T in itertools.combinations(rest,r):
            S=F|frozenset(T)
            if S in seen: ok=False; print("overlap",sorted(S)); break
            seen[S]=1
        if not ok: break
    if not ok: break
from math import comb
total=sum(comb(n,j) for j in range(d,k+1))
if ok and len(seen)!=total: ok=False; print("covered",len(seen),"of",total)
print("VALID" if ok else "INVALID", "n",n,"d",d,"k",k,"intervals",cntI,"sets",len(seen))
