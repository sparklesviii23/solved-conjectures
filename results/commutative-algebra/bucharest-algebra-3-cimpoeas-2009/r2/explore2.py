# Is L1 membership determined by window statistics of c_S (q on S, -1 off)?
import sys, itertools
from collections import Counter
d=int(sys.argv[1]); q=int(sys.argv[2]); n=d+q*(d+1); k=d+q
def unmatched(Fm, Sm):
    L=0; res=0
    for t in range(2*n):
        p=t%n; b=1<<p
        if Fm&b: L+=q
        elif not (Sm&b):
            if L>0: L-=1
            elif t>=n: res|=b
    return res
def subsets(m,r):
    bits=[i for i in range(n) if m>>i&1]
    for c in itertools.combinations(bits,r):
        yield sum(1<<i for i in c)
L1={}
for Fm in subsets((1<<n)-1,d):
    Y=unmatched(Fm,Fm)
    for r in range(q+1):
        for J in subsets(Y,r): L1[Fm|J]=Fm
def minwin(S):
    c=[q if S>>i&1 else -1 for i in range(n)]
    best=10**9; mx=-10**9
    for a in range(n):
        s=0
        for l in range(1,n):
            s+=c[(a+l-1)%n]; best=min(best,s); mx=max(mx,s)
    return best,mx
for s in range(d,k+1):
    cl=Counter(); cr=Counter()
    for S in subsets((1<<n)-1,s):
        mw=minwin(S)
        (cl if S in L1 else cr)[mw]+=1
    print("level",s,"L1:",sorted(cl.items()),"\n        R:",sorted(cr.items()))
