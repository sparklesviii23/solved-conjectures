"""One marked label, ordinary triples with all three local weights."""
from moment3 import *
import os
def powers(level):
    return [ZERO,U,V,UV]+([UU,(0,2,0),UUV,(1,2,0)] if level>=2 else [])
def centered(D,level=2):
    # each yields category, terms on an ordinary triple, terms on a marked one
    g=list(generate(D,1))
    n=9*(D+1)+3*(D+2);l=6
    f=g[:n]
    for e in powers(level):
        for j,h in enumerate(f):
            v=[(add(w,e),i,H) for w,i,H in h]
            yield 'pair',v,v,2,1
            if all(not H.B and i==0 for w,i,H in v):
                y=[(w,3,H) for w,i,H in v]
                yield 'pairM',y,y,2,1
        # freely transfer a pair term to the unique marked triple
        r=one
        for ell in range(D+2):
            for i,Q in [(0,I),(0,Y),(3,I)]:
                t=[(e,i,Q*r)]
                yield 'shift',t,t,2,-6
            r=r*(2*xx-1)
    # Pairs with one mark, condition on these and center k as before
    for pos in (0,1):
        for k in range(level+1):
            e=(k*pos,k*(1-pos),0)
            for h in f:
                v=[(add(w,e),i,H) for w,i,H in h]
                yield 'contains',[],v,pos,1
                if all(not H.B and i==0 for w,i,H in v):
                    yield 'containsM',[],[(w,3,H) for w,i,H in v],pos,1
    # row identities with i regular (any j), and i marked
    for k in range(level+1):
        for h in g[4*n+l:4*n+2*l]:
            v=[(add(w,(k,0,0)),i,H) for w,i,H in h]
            yield 'row',v,v,3,1
            if k==0:yield 'row0',[],v,0,1
    # terms on the 8 ordinary indices, arbitrary omitted labels
    for h in g[-3:-1]:
        yield 'single',h,h,4,1
    # constant transfer, each pair has six ordinary choices of k
    for h in ([(ZERO,3,I)],[(U,3,I)],[(U,0,I)]):
        yield 'between',h,h,2,-6
    h=g[-1]
    yield 'objective',h,h,4,1
def marked(terms,pos,scale,A0,t):
    # A0=9p_mark, s_mark=t*M. Represent M by s_mark/t
    b={}
    for r in perms:
        if pos<3 and r[pos]!=2:continue
        if pos==3 and r[0]==2:continue
        for e,i,H in terms:
            p,q,z=[e[r.index(j)] for j in base]
            if p<q:continue
            if (p,q) not in b:b[p,q]=blank()
            h=b[p,q][1];j=2 if i==3 else r[i]
            h[j]=h[j]+H.perm(r)*(scale*(A0**z)/(t if i==3 else 1))
    return {(p,q,*key):v for (p,q),y in b.items() for key,v in expand(y) if v}
