# Random graphs, n = 6..7: hdepth(T/I) vs gamma(G).
import sys, random, itertools
from math import comb
exec(open('hd.py').read().split('NM=int')[0])
random.seed(1); n=int(sys.argv[1]); T=int(sys.argv[2]); bad=0
E=list(itertools.combinations(range(n),2)); full=(1<<n)-1
for t in range(T):
    p=random.random(); edges=[e for e in E if random.random()<p]
    ind=[S for S in range(1<<n) if not any(S>>u&1 and S>>v&1 for u,v in edges)]
    g=len(ind); a=[0]*(2*n+1)
    for A in range(1<<n):
        for B in range(1<<n):
            comp=full&~B
            if not any((S&~A)==0 and (comp&~S)==0 for S in ind): a[bin(A).count('1')+bin(B).count('1')]+=1
    q=2*n
    while q>0 and not ok(a,q): q-=1
    gam=max(d for d in range(0,2*n) if comb(3*n-d-1,n)>=g)
    if q<gam: bad+=1; print('COUNTEREXAMPLE',n,edges,q,gam,flush=True)
print('n',n,'tested',T,'violations',bad)
