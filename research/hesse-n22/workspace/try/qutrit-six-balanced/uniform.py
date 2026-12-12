"""Six tight contacts with common coefficient 1/2, including both Gram determinants."""
import spherical, sdp, solver
from moment3 import *
import os,sys
def fields0(v):return writefields(fields((ZERO,0,x) for x in v))
def targets(d):
    for j,((_,u),v) in enumerate(zip(potentials(d,0),directs(d,F(1,4),F(1,4)))):
        if j==9*(d+1):break
        yield u-v
    yield I*(xx-F(1,5))
    yield Y-I*F(2,5)
    yield I
def conditional(level):
    for key,row in spherical.blocks2():
        mode,m,k,i=key
        if i:continue
        row=[(0,p) for p in range(level+1)]
        def two(p,q):
            for j in [1,2]:
                H=spherical.kernel(m,k,mode,1,j)
                f=spherical.power(2*xx-1,p[1])*spherical.power(2*G[0,j]*G[j,0]-1,q[1])
                yield H*(f*F(1,4) if j==1 else f)
        cols=[]
        for i,p in enumerate(row):
            for j,q in enumerate(row[:i+1]):
                t=list(two(p,q))
                if i!=j:t+=list(two(q,p))
                cols.append(fields0(t))
        yield ('harm',key),len(row),cols
def gram(alpha,a=10,d=2,l=1):
    for j,u in enumerate(targets(d)):
        yield ('target',j),0,[fields0([u])]
    full=(0,0,0)
    ratio={(0,0):alpha/(1-2*alpha)}
    comp=(one-xx-G[1,2]*G[2,1]-G[0,2]*G[2,0])*2-det
    for name,p,D in [('all',one,a),('comp',comp,a-4)]:
        if name=='comp' and os.getenv('COMP','1')=='0':continue
        for mode,i,j in orbits(full):
            for bi,n,ops in sdp.wt.raw(D,mode=='R'):
                def single(H):
                    return sdp.scatter(H*p,ZERO,mode,i,j,alpha,None,0)
                yield (name,mode,i,j,bi),n,[single(H) for H in ops]
    for bi,n,ops in sdp.wt.raw(a-2,False):
        def power(H):
            g=H.tr()*2
            for i in range(3):
                g=g-H.c-sum((m*G[j,i]*G[i,k] for (k,j),m in H.B.items()),P())
            return fields0([I*g])
        yield ('cap',bi),n,[power(H) for H in ops]
    yield from conditional(l)
if __name__=='__main__':
    v=float(sys.argv[1])
    p=sdp.wt.info(gram((1-v)/3,*map(int,sys.argv[2:])))
    solver.solve([p],int(os.getenv('IT',62)),float(os.getenv('TOL',1.e-10)))
