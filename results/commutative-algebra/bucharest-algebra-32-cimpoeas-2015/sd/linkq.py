# Link obstruction: for u in P, {H in P : u subset H} is partitioned by the traces [F|u, G] of a
# partition of P, so sdepth(P) <= |u| + sdepth(link_P(u)) <= |u| + qdepth(link_P(u)).
# For each graph: min over u of |u| + qdepth(link(u)) (qdepth via the beta numbers of the source).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from math import comb
from poset import *
def qdepth(alpha,N):
    best=-1
    for d in range(0,N+1):
        beta=[]; okd=True
        for k in range(0,d+1):
            b=alpha[k]-sum(beta[j]*comb(d-j,k-j) for j in range(k))
            beta.append(b)
            if b<0: okd=False; break
        if okd: best=d
        else: break
    return best
for line in open(sys.argv[1]):
    n,E=parse(line); P=poset(n,E); Ps=set(P); g=len(indsets(n,E)); gam=gamma(n,g); N=2*n
    best=(99,None)
    for u in P:
        al=[0]*(N+1)
        for H in P:
            if H&u==u: al[pc(H)-pc(u)]+=1
        q=pc(u)+qdepth(al,N-pc(u))
        if q<best[0]: best=(q,u)
    q,u=best
    print(n,[(a+1,b+1) for a,b in E],'g',g,'gamma',gam,'min_u |u|+qdepth(link u)=',q,'at s',[i+1 for i in range(n) if u>>i&1],'t',[i+1 for i in range(n) if u>>(n+i)&1],'<--' if q<gam else '')
