# Explore: for each set S (levels d..k) and each d-subset F of S, the fiber of P_F containing S.
# World(F,S): points of F open q brackets, points outside S close one, points of S\F neutral.
# Y(F;S) = unmatched closers (size k-|S|). top T(F,S) = S u Y(F;S).
# bottom b(F,S) = T \ C*, C* = maximal C subset T\F with unmatched(world(F, T\C)) = C.
import sys, itertools
d=int(sys.argv[1]); q=int(sys.argv[2]); n=d+q*(d+1); k=d+q
def unmatched(Fm, Sm):
    # Lindley pass twice
    L=0; res=0
    for t in range(2*n):
        p=t%n; b=1<<p
        if Fm&b: L+=q
        elif not (Sm&b):
            if L>0: L-=1
            elif t>=n: res|=b
    return res
def popc(x): return bin(x).count('1')
def bottom(Fm,Tm):
    # maximal C subset T\F all unmatched: iterate: C = T\F; shrink to unmatched set until stable
    C=Tm&~Fm
    while True:
        U=unmatched(Fm,Tm&~C)
        C2=U&C
        if C2==C and U==C: return Tm&~C
        if C2==C: # U has extra? impossible since count = |C|
            return Tm&~C
        C=C2
def subsets(m,r):
    bits=[i for i in range(n) if m>>i&1]
    for c in itertools.combinations(bits,r):
        yield sum(1<<i for i in c)
# L1 membership
from functools import lru_cache
L1={}
for Fm in subsets((1<<n)-1,d):
    Y=unmatched(Fm,Fm)
    for r in range(q+1):
        for J in subsets(Y,r): L1[Fm|J]=Fm
print("n",n,"k",k,"|L1|",len(L1))
from collections import Counter
stat=Counter(); ties=Counter()
for s in range(d+2,k+1):
    for S in subsets((1<<n)-1,s):
        if S in L1: continue
        bs=[]
        for Fm in subsets(S,d):
            B=bottom(Fm, S|unmatched(Fm,S))
            bs.append((popc(B),Fm,B))
        m=min(x[0] for x in bs); c=sum(1 for x in bs if x[0]==m)
        stat[(s,m)]+=1; ties[(s,m,c)]+=1
for key in sorted(stat): print("level",key[0],"min|b|",key[1],"count",stat[key])
for key in sorted(ties): print("level",key[0],"min",key[1],"#argmin",key[2],":",ties[key])
