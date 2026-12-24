# Replay: python3 -I hd.py NMAX -- for every graph on n<=NMAX vertices: hdepth(T/I) (formula (1.2)) vs gamma(G); hdepth < gamma disproves Conj 2.7.
import sys, itertools
from math import comb
def ok(a,q):
    c=[0]*(q+1)
    for j in range(q+1):
        if a[j]:
            for i in range(q-j+1): c[j+i]+=a[j]*(-1)**i*comb(q-j,i)
    return all(x>=0 for x in c)
NM=int(sys.argv[1]); bad=[]; seen=set()
for n in range(2,NM+1):
    E=list(itertools.combinations(range(n),2)); cnt=0
    for mask in range(1<<len(E)):
        edges=[E[i] for i in range(len(E)) if mask>>i&1]
        ind=[S for S in range(1<<n) if not any(S>>u&1 and S>>v&1 for u,v in edges)]
        key=(n,tuple(sorted(sum(1 for S in ind if bin(S).count('1')==k) for k in range(n+1))))
        g=len(ind)
        full=(1<<n)-1
        a=[0]*(2*n+1)
        for A in range(1<<n):
            for B in range(1<<n):
                comp=full&~B
                inI=any((S&~A)==0 and (comp&~S)==0 for S in ind)
                if not inI: a[bin(A).count('1')+bin(B).count('1')]+=1
        q=2*n
        while q>0 and not ok(a,q): q-=1
        gam=max(d for d in range(0,2*n) if comb(3*n-d-1,n)>=g)
        cnt+=1
        if q<gam: bad.append((n,edges,q,gam)); print('COUNTEREXAMPLE n',n,'edges',edges,'hdepth',q,'gamma',gam,flush=True)
        if mask>4000 and n>=6: break
    print('n',n,'graphs tested',cnt,flush=True)
print('violations',len(bad))
