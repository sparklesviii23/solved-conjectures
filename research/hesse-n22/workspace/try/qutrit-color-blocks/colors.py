"""Simultaneous weight variables with distinct coefficients on trace classes."""
from sdp import *
from verify3 import schemes
import solver,sdp,inspect,gc
from functools import lru_cache
def perm(e,r):
    a=[0]*3
    for i,k in enumerate(r):a[k]=e[i]
    return tuple(a)
def canon(e,c):
    return all(c[i]!=c[j] or e[i]>=e[j] for i,j in [(0,1),(0,2),(1,2)])
@lru_cache(None)
def im(c,q,e):
    return [(perm(e,r),r) for r in perms if tuple(c[i] for i in r)==q and canon(perm(e,r),c)]
def moments(c,terms,sel):
    out={}
    for e,i,H in terms:
        for r in sel:
            f=perm(e,r)
            if not canon(f,c):continue
            if f not in out:out[f]=box()
            Q=out[f]
            if i==3:Q[1]=Q[1]+H.c.perm(r)
            else:
                Y=Q[0][1];Y[r[i]]=Y[r[i]]+H.perm(r)
    return writefields(out)
def profile(c,D,inc,level=0):
    g=list(generate(D,inc));n=9*(D+1)+(2+inc)*(D+2);l=3+3*inc
    for a,b in itertools.product(range(2),repeat=2):
        sel=[r for r in perms if c[r[0]]==a and c[r[1]]==b]
        for j,t in enumerate(g[:4*n]):yield ('pair',a,b,j),0,[moments(c,t,sel)]
    for a in range(2):
        sel=[r for r in perms if c[r[0]]==a]
        for j,t in enumerate(g[4*n:4*n+2*l]):yield ('row',a,j),0,[moments(c,t,sel)]
    for j,t in enumerate(g[4*n+2*l:]):yield ('single',j),0,[moments(c,t,perms)]
def project(c,q,H,e,mode,i,j,alpha,bounds,inc):
    pair=box()
    items=im(c,q,e)
    if not items:return {}
    ratio={(a,b):max(alpha/(1-2*alpha),bounds[c[a]][0]/bounds[c[b]][1]) for a in base for b in base}
    for h,r in items:
        op=H.perm(r);ii,jj=r[i],r[j]
        if mode in 'TBSR':
            apply(pair[0],(0,1,2),mode,ii,jj,op,ratio,alpha)
        elif mode in 'LH':
            sg=1 if mode=='L' else -1
            g=bounds[c[ii]][0 if mode=='L' else 1]
            Y=pair[0][1];Y[ii]=Y[ii]+op*sg
            pair[1]=pair[1]+op.c*(-sg*g)
    return {(h,0,*key):v for key,v in parts(pair) if v}
def local(c,q,name,axes_,co,poly,D,alpha,bounds,inc):
    for mode,i,j in list(orbits(axes_))+[(md,i,j) for md in 'LH' for kind,i,j in orbits(axes_) if kind=='S' and inc]:
        for bi,n,ops in wt.raw(D,mode in 'RLH'):
            norms={}
            def groupmat(x,y):
                out=[]
                for b,g in co:
                    e=add(add(x,y),g)
                    if e not in norms:norms[e]=[project(c,q,H,e,mode,i,j,alpha,bounds,inc) for H in ops]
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
                    for g,G in lookup[i1,i2]:
                        for key,w in G[k].items():col[key]=col.get(key,0)+w*(mul*g)
                    cols.append(col)
            yield (name,mode,i,j,bi),N,cols
def cap(c,q,e,ix,D):
    sel=[r for r in perms if tuple(c[i] for i in r)==q]
    for bi,n,ops in wt.raw(D,False):
        vals=[]
        for H in ops:
            terms=[(e,ix,I*(H.tr()*3))]
            for i,t in enumerate([U,V,W]):
                v=H.c+sum((m*G[j,i]*G[i,k] for (k,j),m in H.B.items()),P())
                terms.append((add(e,t),ix,I*(v*(-1))))
            vals.append(moments(c,terms,sel))
        yield ('cap',e,q,ix,bi),n,vals
def patches(c,g):
    for q in sorted(set(itertools.permutations(c))):
        if canon(q,g):yield q,tuple(zip(g,q))
def gramcolor(c,D,inc,alpha,bounds,a,b,t,k=2):
    yield from profile(c,D,inc)
    for nf,(colors,co,poly,d) in enumerate(schemes(a,b,t,k)):
        if nf==8:colors=(0,0,1)
        if os.getenv('LIGHT') and nf in [4,5,6,7,8]:continue
        for q,joint in patches(c,colors):
            yield from local(c,q,(nf,q),joint,co,poly,d,alpha,bounds,inc)
    if k>=2:
        for e in [U,UV]:
            for q,joint in patches(c,e):
                ids=[i for kind,i,j in orbits(joint) if kind=='S']
                for i in ids+([3] if inc else []):yield from cap(c,q,e,i,t)
def runclr(v,lo,cut,hi,a,b,t,inc=1,D=2):
    alpha=(1-v)/3
    bounds=[(lo,cut),(cut,hi)]
    P=[]
    for n in range(4):
        if os.getenv('SUBSET') and str(n) not in os.getenv('SUBSET'):continue
        c=(0,)*(3-n)+(1,)*n
        print('pattern',c,flush=True)
        P.append(wt.info(gramcolor(c,D,inc,alpha,bounds,a,b,t,2)))
        gc.collect()
    solver.solve(P,int(os.getenv('IT',90)))
if __name__=='__main__':runclr(*map(float,sys.argv[1:5]),*map(int,sys.argv[5:]))
