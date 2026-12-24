# Test of the cycle-lemma claim rule in the tight case n = d + q(d+1).
# Points Z_n. For a (d+1)-set H: walk around the circle, step +q at points of H, -1 elsewhere (sum +1).
# Cycle lemma: exactly one start point gives all partial sums > 0; it is a point a* of H. Rule: H is "claimed" by F = H - a*.
# Checks: (1) every F (d-set) claims exactly q sets; (2) G_F = F + claimed points: the intervals [F, G_F] are pairwise disjoint.
import sys, itertools
from collections import defaultdict
d,q=int(sys.argv[1]),int(sys.argv[2]); n=d+q*(d+1)
def dist(H):
    good=[]
    for s in range(n):
        t=0; ok=True
        for j in range(n):
            t+= q if (s+j)%n in H else -1
            if j<n-1 and t<=0: ok=False; break
        if ok: good.append(s)
    assert len(good)==1 and good[0] in H, (H,good)
    return good[0]
claims=defaultdict(list)
for H in itertools.combinations(range(n),d+1):
    a=dist(set(H)); F=tuple(x for x in H if x!=a); claims[F].append(a)
cnts=set(len(v) for v in claims.values())
print("n",n,"d",d,"q",q,"#F with claims",len(claims),"of",len(list(itertools.combinations(range(n),d))),"claim counts",cnts)
G={F:frozenset(F)|frozenset(v) for F,v in claims.items()}
bad=0
Fs=list(G)
for i in range(len(Fs)):
    for j in range(i+1,len(Fs)):
        U=frozenset(Fs[i])|frozenset(Fs[j])
        if U<=G[Fs[i]] and U<=G[Fs[j]]: bad+=1
print("overlapping pairs",bad)
