# (c) 2026 Vlad-Andrei Pomirleanu
"""Sparse multigrid stress with a directly checkable Galerkin restriction."""
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from theta4.geometry import *

def restrict(x,g):
    count=np.bincount(g)
    return vec(np.column_stack([np.bincount(g,c)/np.maximum(count,1) for c in x.T]))
def compress(p,g,within=False):
    """Preserve the constant term as well as both distance moments."""
    n=int(g.max())+1
    a=g[p.a];b=g[p.b]
    keys=np.minimum(a,b).astype('int64')*n+np.maximum(a,b)
    idx=np.argsort(keys,kind='stable')
    keys=keys[idx]
    cut=np.r_[0,np.flatnonzero(np.diff(keys))+1]
    labels=keys[cut];a=ids(labels//n);b=ids(labels%n)
    w=p.w[idx].astype('d');d=p.d[idx].astype('d')
    h=np.add.reduceat(w,cut);u=np.add.reduceat(w*d,cut);s=np.add.reduceat(w*d*d,cut)
    length=u/np.maximum(h,1.e-14)
    intercept=float(np.sum(s-u*length))
    if not within:
        intercept+=float(np.sum((u*length)[a==b]))
        take=a!=b
        a,b,length,h=a[take],b[take],length[take],h[take]
    return edges(a,b,length,h),intercept
def energy64(x,p):
    z=x[p.a].astype('d')-x[p.b]
    return float(np.sum(p.w*(np.linalg.norm(z,axis=1)-p.d)**2))
def witness(x,p,g):
    q,c=compress(p,g)
    y=restrict(x,g)
    exact=energy64(y[g],p)
    bulk=energy64(y,q)+c
    ref=energy64(x,p)
    a=np.linalg.norm(x.astype('d')-y[g],axis=1)
    dz=a[p.a]+a[p.b]
    delta=np.abs(np.linalg.norm(x[p.a].astype('d')-x[p.b],axis=1)-p.d)
    bound=float(np.sum(p.w*dz*(2.*delta+dz)))
    issue=abs(exact-bulk)/max(1.,exact)
    if issue>4.e-6 or abs(exact-ref)>bound+1.e-6*max(1.,bound):raise ArithmeticError("Stress certificate")
    return dict(author=CREDIT,rows=len(x),groups=len(y),pairs=len(p),reduced_pairs=len(q),
        fine=ref,direct=exact,compressed=bulk,constant=c,relative=issue,
        field_change=abs(exact-ref),field_bound=bound,normalized_error=abs(exact-ref)/max(1.,ref))
def jump(n,p,k,seed=445):
    # Shortest measured upper envelope. Duplicate observations contribute their mean.
    valid=p.a!=p.b
    a=p.a[valid];b=p.b[valid];d=np.maximum(p.d[valid],1.e-4)
    shape=(n,n)
    def matrix(v):
        h=sparse.coo_matrix((v,(a,b)),shape=shape).tocsr()
        return h+h.T
    h=matrix(d);count=matrix(np.ones(len(a),'f'))
    h.data/=count.data
    piv=ids(np.random.default_rng(seed).choice(n,min(n,k),replace=False))
    z=dijkstra(h,indices=piv,directed=True).T
    # Finite components which touch no landmark are placed at the section centre.
    finite=np.isfinite(z)
    maxd=np.max(z[finite])
    if not maxd>0:raise ValueError("Null metric")
    z[~finite]=1.20*maxd
    y,neg=extend(vec(z),piv)
    r=dist(y,p.a,p.b)
    keep=r>1.e-4
    y*=np.clip(np.median(p.d[keep]/r[keep]),.15,3.)
    return y,dict(negative_trace=neg,missing=int((~finite).sum()),landmarks=len(piv))
def cycle(x,p,g,steps=12,mass=.65,robust=0.):
    y=restrict(x,g)
    q,_=compress(p,g)
    z=relax(y,q,steps,.88,.015,robust=robust)
    return vec(x+mass*(z-y)[g])
def coarse_assembly(obs):
    p=join(obs.local,obs.far)
    x,stats=jump(len(obs),p,36)
    # Chains have independent numbering. Split each into short consecutive units.
    breaks=np.cumsum(np.r_[0,np.diff(obs.chain)!=0])
    g=ids(np.cumsum(np.r_[0,(np.diff(breaks)!=0)|(np.arange(1,len(x))%4==0)]))
    x=cycle(x,p,g,36,.57,4.)
    x=relax(x,p,110,.97,0.,robust=4.)
    x=cycle(x,p,g,7,.28,2.)
    x=relax(x,p,140,.98,0.,robust=1.5)
    stats.update(parent_count=int(g[-1])+1,stress=energy(x,p))
    return centre(x),stats
def atom_assembly(obs):
    coarse=obs.meta['coarse'];idx=obs.meta['owner']
    centers,stats=coarse_assembly(coarse)
    rng=np.random.default_rng(53541)
    x=centers[idx]+rng.standard_normal((len(obs),3),dtype='f')*.87
    x[obs.meta['rep']]=centers
    p=join(obs.local,obs.far)
    x=relax(x,p,24,.98,0.,.9,.95)
    x=cycle(x,p,idx,5,.24,1.)
    x=relax(x,p,96,.98,0.,.6,.72)
    x=relax(x,obs.local,6,.86,.025)
    stats.update(coarse_count=len(centers),atom_stress=energy(x,p))
    return centre(x),stats
