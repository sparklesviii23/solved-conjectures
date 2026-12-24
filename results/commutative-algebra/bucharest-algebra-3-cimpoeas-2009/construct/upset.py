# Is the remainder R (sets of size >= d+1 outside layer 1, all sizes) an up-set? i.e. is layer 1 closed under
# taking subsets of size >= d?  Tight case n = d + q(d+1).
import sys, itertools, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layer import Y
d,q=int(sys.argv[1]),int(sys.argv[2]); n=d+q*(d+1)
bm=lambda s: sum(1<<i for i in s)
L=set()
for F in itertools.combinations(range(n),d):
    Fm=bm(F); y=bm(Y(n,F,q)); t=y
    while True:
        L.add(Fm|t)
        if t==0: break
        t=(t-1)&y
bad=0
for S in L:
    if bin(S).count('1')<=d: continue
    for i in range(n):
        if S>>i&1 and (S&~(1<<i)) not in L: bad+=1; break
print("d",d,"q",q,"n",n,"layer-1 sets",len(L),"sets with a non-layer-1 facet of size>=d:",bad)
