"""Additional exact zero sums for the affine weighted Gram test."""
from forms import *
import forms as old
import os
def extra(a,M,D,H,ex=2,use=True):
    # directed positions X=0,Y=1,Z=2. Return an ordinary contribution and the
    # list of mixed coefficients before the i,j swap.
    w=1-a
    if M:
        for j in range(2,2+ex):
            f=one
            for _ in range(j):f=f*(2*xx-1)
            A0=blank()
            for r in perms:A0[1][r[2]]=A0[1][r[2]]+I*f.perm(r)
            yield A0,[(1,1,2,I*(f*(-M))),(2,1,0,I*(f*F(1,9))),(1,2,1,I*(f*F(1,9)))]
    if not use:return
    m=9*(H+1)
    for r in [(0,2,1),(2,0,1)]:
        xi=r[0];z=r[1]
        g=[0,0,a]
        Q=list(directs(H,g[xi],g[z]))
        g[0]=F(1,9)
        R=list(directs(H,g[xi],g[z]))
        for j,(_,L) in enumerate(potentials(H,0)):
            if j<m:
                yield blank(),[(1,1,xi,L.perm(r)),(1,0,xi,Q[j].perm(r)*F(-9,7)),(2,0,xi,(Q[j]-R[j]).perm(r)*F(9,7))]
    if M:
        a0=G[0,2]*G[2,0];r=2*a0-1;f=one
        for j in range(H+2):
            yield blank(),[(1,1,1,I*f),(1,0,2,I*(f*(-M*F(9,7)))),(2,0,0,I*(f*F(1,7)))]
            f=f*r

def allcols(a,M,D,H,ex=2,use=True):
    o=normalcols(D,H,M)
    z=mixed(a,M,D,H)
    for ord1,terms in extra(a,M,D,H,ex,use):
        h={k:blank() for k in axes}
        for p,q,k,Y in terms:
            if p>=q:
                v=h[p,q][1];v[k]=v[k]+Y
            if p<=q:
                v=h[q,p][1];v[swap[k]]=v[swap[k]]+Y.perm(swap)
        o.insert(-1,ord1);z.insert(-1,h)
    return o,z
