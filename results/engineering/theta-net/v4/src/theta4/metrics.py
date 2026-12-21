# (c) 2026 Vlad-Andrei Pomirleanu
"""Rigid and metrical scores. References enter here, after the coordinate map."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from theta4.geometry import *
from theta4 import chromatin
def shell(x,y=None,chain=None,mode=0):
    require(x,(len(x),3),np.float32)
    if mode:require(chain,(len(x),),np.int32)
    if mode==1:require(y,x.shape,np.float32)
    z=np.zeros(162,'uint64')
    if library().shell4(len(x),ptr(x),ptr(y),ptr(chain),mode,ptr(z)):raise ArithmeticError("Radial histogram")
    return z.astype('int64')
def separation(x,y):
    n=len(x)
    require(x,(n,3),np.float32);require(y,x.shape,np.float32)
    s=np.empty(n,'f');lib=library()
    lib.pair_error4.restype=C.c_char_p
    if lib.separation4(n,ptr(x),ptr(y),ptr(s)):raise ValueError(lib.pair_error4().decode())
    return float(np.sqrt(np.sum(s,dtype='d')/(n*(n-1)//2)))
def collision(x,limit,adjacent=False,edges=None):
    # A site counts once when any nonbonded site is inside the exclusion ball.
    tree=cKDTree(x)
    if edges is None:k=4 if adjacent else 2
    else:
        degree=np.bincount(np.r_[edges.a,edges.b],minlength=len(x))
        k=min(len(x),int(degree.max())+2)
        bond=np.sort(np.minimum(edges.a,edges.b).astype('int64')*len(x)+np.maximum(edges.a,edges.b))
    hits=0
    for start in range(0,len(x),65536):
        y=x[start:start+65536]
        d,index=tree.query(y,k=k,distance_upper_bound=limit,workers=6)
        row=np.arange(start,start+len(y))[:,None]
        valid=(d<limit)&(index!=row)
        if adjacent:valid&=abs(index-row)>1
        if edges is not None:
            code=np.minimum(row,index)*len(x)+np.maximum(row,index)
            valid[valid]=~np.isin(code[valid],bond)
        hits+=int(np.count_nonzero(valid.any(axis=1)))
    return hits/len(x)
def rigid(x,y):
    z,flip=proper(x,y)
    return z,dict(rmsd=rms(z-y),reflected=bool(flip))
def bond_mae(x,y,p):
    return float(np.mean(np.abs(dist(x,p.a,p.b)-dist(y,p.a,p.b)),dtype='d'))
def count_table(calls,truth):
    n=len(calls)
    eligible=max(n-11,0)*max(n-12,0)//2
    labels=int(truth.sum());pred=int(calls.sum());hits=int((calls&truth).sum())
    expectation=pred*labels/max(1,eligible)
    return dict(calls=pred,pairs=labels,hits=hits,eligible=eligible,uniform=expectation,
        f1=2.*hits/max(1,pred+labels),excess=hits-expectation)
def chain_scores(x,refs):
    c=np.triu(cdist(x,x)<8.,12)
    truth=np.logical_or.reduce([np.triu(cdist(r.x,r.x)<8.,12) for r in refs])
    return count_table(c,truth)
def rdf(hist,volume,n):
    shell_volume=(4.*np.pi/3.)*np.diff(np.linspace(0,15,151)**3)
    return hist[:150]*volume/((n*(n-1)//2)*shell_volume)
def strain(x,y):
    n=len(x)
    rng=np.random.default_rng(814)
    count=min(1600000,48*n)
    a=rng.integers(0,n,count,dtype='i');b=rng.integers(0,n,count,dtype='i')
    d=dist(y,a,b)
    use=d>=15.
    t=(dist(x,a[use],b[use])-d[use])/d[use]
    if not len(t):raise ValueError("Strain support")
    cell=((y-y.min(0))/10.).astype('i')
    key=np.ravel_multi_index(cell.T,tuple(cell.max(0)+1))[a[use]]
    size=np.bincount(key)
    mean=np.bincount(key,weights=t)/np.maximum(size,1)
    return dict(strain=float(np.sqrt(np.average(mean**2,weights=size))),
             axial_rms=float(np.sqrt(np.mean(t*t,dtype='d'))),spans=int(len(t)),cells=int(np.sum(size>0)))
def score(o,x,ref,split='test'):
    require(x,(len(o),3),np.float32)
    if not np.isfinite(x).all():raise ArithmeticError('Nonfinite coordinate')
    if o.tag=='M2':
        s=chromatin.score(o,x,split)
        s['clash']=collision(x,.45*o.unit,adjacent=True)
        return s
    y=ref.x
    z,s=rigid(x,y)
    if o.tag!='M4':s.update(bond_mae=bond_mae(x,y,o.local))
    if o.tag.startswith('M1'):
        a=shell(y,x,o.chain,1);p=shell(x,None,o.chain,2)
        vals=[int(v) for v in a[153:157]]
        s.update(agreement=sum(vals)/max(1,4*int(a[152])),band_hits=vals,band_pairs=int(a[152]),
                 interface_f1=2.*int(a[151])/max(1,int(a[150]+p[150])),
                 interface_pairs=int(a[150]),interface_calls=int(p[150]),interface_hits=int(a[151]),
                 clash=collision(x,1. if o.tag=='M1-AllAtom' else 3.,edges=o.local),
                 assembly=o.meta['assembly'],bonds=len(o.local))
    if o.tag=='M3':
        if 'hist' not in ref.meta:ref.meta['hist']=shell(y)
        volume=float(np.prod(np.ptp(y,axis=0).astype('d')+o.unit))
        truth=rdf(ref.meta['hist'],volume,len(o));estimate=rdf(shell(x),volume,len(o))
        s.update(rdf_l1=float(.1*np.abs(estimate-truth).sum()),
            rdf_relative=float(np.abs(estimate-truth).sum()/truth.sum()),g=estimate.tolist(),reference_g=truth.tolist())
        s.update(strain(x,y))
    if o.tag=='M4':
        f=o.meta['faces']
        if 'normals' not in ref.meta:ref.meta['normals']=normals(y,f)
        normal=normals(z,f)
        valid=np.linalg.norm(ref.meta['normals'],axis=1)>.9
        cosine=np.einsum('ij,ij->i',normal,ref.meta['normals'])
        s.update(normal_cosine=float(np.mean(cosine[valid],dtype='d')),normal_sites=int(valid.sum()),
                drmsd=separation(x,y),pairs=len(x)*(len(x)-1)//2,reference_radius=rms(centre(y)))
    if o.tag=='R1':s.update(chain_scores(x,[ref]))
    return s
