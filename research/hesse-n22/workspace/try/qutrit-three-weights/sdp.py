"""Polynomial Gram search with homogeneous terms through degree three."""
from moment3 import *
import weighted as wt
import compact,numpy as np,sys,os
from time import perf_counter as clock
def scatter(H,e,mode,i,j,alpha,m,inc):
    pair=box()
    for c,r in mapto(e):
        op=H.perm(r);ii,jj=r[i],r[j]
        if mode in 'TBSR':
            apply(pair[0],(0,1,2),mode,ii,jj,op,{(ii,jj):alpha/(1-2*alpha)},alpha)
        elif mode in 'LH':
            sg=1 if mode=='L' else -1
            g=m if mode=='L' else m*(1/alpha-2)
            Y=pair[0][1];Y[ii]=Y[ii]+op*sg
            pair[1]=pair[1]+op.c*(-sg*g)
    return {(c,0,*key):v for key,v in parts(pair) if v}
def blocks1(name,axes_,co,poly,D,alpha,m,inc,types='TBSRLH'):
    # axes_ is the stabilizer color partition
    for mode,i,j in list(orbits(axes_))+[(md,i,j) for md in 'LH' for kind,i,j in orbits(axes_) if kind=='S' and inc]:
        if mode not in types:continue
        for bi,n,ops in wt.raw(D,mode in 'RLH'):
            norms={}
            def groupmat(x,y):
                out=[]
                for b,g in co:
                    e=add(add(x,y),g)
                    if e not in norms:norms[e]=[scatter(H,e,mode,i,j,alpha,m,inc) for H in ops]
                    out.append((b,norms[e]))
                return out
            lookup={(a,b):groupmat(x,y) for a,x in enumerate(poly) for b,y in enumerate(poly[:a+1])}
            N=n*len(poly);cols=[]
            for a in range(N):
                i1,h=divmod(a,n)
                for b in range(a+1):
                    i2,t=divmod(b,n)
                    u,v=max(h,t),min(h,t)
                    k=u*(u+1)//2+v
                    mul=2 if h==t and a!=b else 1
                    col={}
                    for c,G in lookup[i1,i2]:
                        for key,w in G[k].items():col[key]=col.get(key,0)+w*(mul*c)
                    cols.append(col)
            yield (name,mode,i,j,bi),N,cols
def capacity(name,e,ix,D,inc):
    # positive tr[H(3I-uX-vY-wZ)] times s_ix or the global mean
    for bi,n,ops in wt.raw(D,False):
        vals=[]
        for H in ops:
            terms=[(e,ix,I*(H.tr()*3))]
            for i,t in enumerate([U,V,W]):
                v=H.c+sum((m*G[j,i]*G[i,k] for (k,j),m in H.B.items()),P())
                terms.append((add(e,t),ix,I*(v*(-1))))
            vals.append(writefields(fields(terms)))
        yield ('cap',name,ix,bi),n,vals
def gram(D,inc,alpha,m,a,b,c,k=0):
    yield from columns(D,inc)
    full=(0,0,0);ab=(0,0,1);bc=(0,1,1);asym=(0,1,2)
    one=[ZERO]
    def g(name,h,G,poly,d,types='TBSRLH'):
        yield from blocks1(name,h,G,poly,d,alpha,m,inc,types)
    yield from g('xyz',full,[(1,UVW)],one,a)
    yield from g('xy',ab,[(1,UV)],one,b)
    yield from g('x',bc,[(1,U)],[ZERO,V,W],b)
    yield from g('3x',asym,[(3,UV),(-1,UUV)],one,c)
    yield from g('s',asym,[(3,U),(-1,UU)],one,c)
    yield from g('sq',bc,[(1,UU)],one,c)
    if k>=1:
        yield from g('xs',bc,[(3,ZERO),(-1,U)],[ZERO,V,W],c)
        yield from g('m',full,[(1,ZERO)],[ZERO,U,V,W],c)
        yield from g('c',bc,[(3,UV),(-1,UVW)],one,c)
    if k>=2:
        for name,e,ix in [('x',U,[0,1]),('xy',UV,[0,2])]:
            for i in ix+([3] if inc else []):
                yield from capacity(name,e,i,c,inc)
def run(D,inc,v,m,a,b,c,k):
    t0=clock()
    params=(D,inc,(1-v)/3,m,a,b,c,k)
    P=(wt.info(gram(*params)),)
    solver,free,sc=compact.build(P)
    print('built',clock()-t0,flush=True)
    X,y,S,f,g,err,it=solver.solve(verbose=True,itmax=int(os.getenv("IT",62)),tol=float(os.getenv("TOL",1.e-8)))
    z=free(X)
    errors=compact.result(P,z,X)
    print('est',z[-1],'residuals',errors,'time',clock()-t0,flush=True)
    if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),z=z,x=X[:-1]*sc,errors=errors,params=params)
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
