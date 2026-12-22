# (c) 2026 Vlad-Andrei Pomirleanu
"""Discrete blocks, conditional pivots and binary64 initial inverse matrices."""
from dataclasses import dataclass, fields
from collections import namedtuple
import numpy as np
from scipy.spatial import cKDTree
from schur.runtime import fp,ix
from schur.observations import Input
from schur import guards
from seal import ensure

MAIN='SchurOp-v3-16'
WIDE='SchurOp-v3-32'
BF='SchurOp-v3-BF16'
DET='SchurOp-v3-Det16'
DIRECT='DirectForce-v3-16'
TWO='TwoLevelNoMeso-v3-16'
VARIANTS=MAIN,WIDE,BF,DET,DIRECT,TWO
LENGTHS=(2.,5.,12.5,25.,50.)
RADII=(1.,1.75,3.,5.,8.5,14.,24.,40.)
B=64
NMAX=1048576
def sizes(name):
    ensure(name in VARIANTS,'Model identity')
    return (12,12,8) if name==WIDE else (12,0,4) if name==TWO else (6,6,4)
def allowed(o):
    ensure(type(o)==Input and tuple(vars(o))==tuple(k.name for k in fields(Input))
           and o.task=='N2' and o.x.shape==(len(o),3) and np.isfinite(o.x).all(),'Observation fields')
    ensure(16<=len(o)<=NMAX and all(v.shape==(len(o),) and np.isfinite(v).all() for v in o.fields()[1:]),
           'Observation shape')
    ensure(np.all(o.k>=0) and np.all(o.chain==0) and np.array_equal(o.index,np.arange(len(o))),'Observation identities')
def shape(n,*axes):
    ensure(16<=n<=NMAX and axes.count('site')<=1 and axes.count(n)<=1,'Site pair allocation')
    ensure(all(a=='site' or type(a)==int and 0<=a<=4096 for a in axes),'Unbounded dimension')
    return tuple(n if a=='site' else a for a in axes)
def spread(x):
    v=np.asarray(x,dtype=np.uint64)&0x1fffff
    for s,k in ((32,0x1f00000000ffff),(16,0x1f0000ff0000ff),(8,0x100f00f00f00f00f),
                (4,0x10c30c30c30c30c3),(2,0x1249249249249249)):
        v=(v|(v<<s))&k
    return v
def canonical(o):
    # Only the ordering uses the directions below. The operator stays in the input axes.
    x=o.x.astype('d')
    root=np.lexsort((o.q,o.z,o.k))[0]
    x-=x[root].copy()
    center=x.mean(0)
    y=x-center
    rem=y.copy();cols=[]
    for j in range(3):
        d=np.einsum('ij,ij->i',rem,rem)
        v=d.max()
        if v<1.e-19:
            cols.append(np.zeros(len(o),'d'))
            continue
        ids=np.flatnonzero(d>=v-max(1.,v)*1.e-11)
        k=ids[np.lexsort((o.q[ids],o.z[ids],o.k[ids]))[0]]
        axis=rem[k].copy()/np.sqrt(d[k])
        a=y@axis
        cols.append(a);rem-=a[:,None]*axis
    local=np.round(np.stack(cols,1),8);local-=local.min(0)
    u=np.rint(local*((2**21-1)/max(1.e-15,local.max()))).astype('uint64')
    code=spread(u[:,0])|(spread(u[:,1])<<1)|(spread(u[:,2])<<2)
    order=ix(np.argsort(code,kind='stable'))
    keys=code[order];dup=keys[1:]==keys[:-1]
    if np.any(dup):
        k=np.flatnonzero(np.r_[False,dup]|np.r_[dup,False])
        h=order[k];a=local[h]
        order[k]=h[np.lexsort((o.q[h],o.z[h],o.k[h],a[:,2],a[:,1],a[:,0],keys[k]))]
    # Choose one fixed relative origin for the binary32 chart.
    x=x[order]
    x-=x[len(x)//2].copy()
    x=np.round(x,10);x[x==0]=0.
    return order,x
def neighbors(x):
    n=len(x);k=min(n,24)
    tree=cKDTree(x)
    out=np.empty(shape(n,'site',16),'i')
    tile=min(n-1,32768)
    for s in range(0,n,tile):
        end=min(s+tile,n)
        d,j=tree.query(x[s:end],k,workers=6)
        ids=np.arange(s,end)
        d[j==ids[:,None]]=np.inf
        # The secondary key is the invariant spatial rank.
        d=np.round(d,8)
        f=np.lexsort((j,d),axis=1)
        out[s:end]=np.take_along_axis(j,f[:,:16],1)
        if k<n:
            boundary=np.flatnonzero(np.take_along_axis(d,f[:,15:16],1)[:,0]>=np.partition(d,-2,axis=1)[:,-2])
            for i in boundary:
                a=s+i
                r=d[i,f[i,15]]
                cand=np.array(tree.query_ball_point(x[a],r+2.e-8))
                cand=cand[cand!=a]
                dist=np.round(np.linalg.norm(x[cand]-x[a],axis=1),8)
                out[a]=cand[np.lexsort((cand,dist))[:16]]
    return out

def radial(x,z,i,j):
    # Batch of short rectangular kernel panels. No graph-wide pair table.
    dx=x[i][:,:,None,:]-x[j][:,None,:,:]
    d=np.sqrt(.16+np.einsum('...k,...k->...',dx,dx))-.4
    s=.96+.04*(z[i][:,:,None]==z[j][:,None,:])
    a=(i[:,:,None]==j[:,None,:])*.01
    val=(i[:,:,None]>=0)&(j[:,None,:]>=0)
    return (np.exp(-d[:,None]/np.array(LENGTHS)[None,:,None,None])*s[:,None]+a[:,None])*val[:,None]
def invblock(x,z,p):
    return np.linalg.inv(radial(x,z,p,p)+(p<0)[:,None,:,None]*np.eye(p.shape[1]))
def pivots(x,z,rows,coarse,wc,count):
    m,r=rows.shape
    valid=rows>=0
    if coarse.shape[1]:
        cross=radial(x,z,rows,coarse)
        u=cross@wc
        diag=1.01-np.sum(cross*u,axis=3)
        valid&=~(rows[:,:,None]==coarse[:,None,:]).any(axis=2)
    else:diag=np.full((m,5,r),1.01)
    ids=np.arange(m);p=np.full((m,count),-1,'i')
    L=np.empty((m,5,r,count),'d')
    for k in range(count):
        score=np.where(valid,np.round(diag.sum(1),10),-1.)
        sel=score.argmax(1);live=score[ids,sel]>0
        p[live,k]=rows[ids[live],sel[live]]
        col=radial(x,z,rows,p[:,k:k+1])[:,:,:,0]
        if coarse.shape[1]:
            col-=np.einsum('msrc,msc->msr',u,cross[ids,:,sel,:])
        if k:col-=np.einsum('msrc,msc->msr',L[:,:,:,:k],L[ids,:,sel,:k])
        col/=np.sqrt(np.maximum(diag[ids,:,sel],1.e-12))[:,:,None]
        col[~live]=0.
        L[:,:,:,k]=col
        diag-=col**2
        valid[ids,sel]=False
    kp=radial(x,z,p,p)
    if coarse.shape[1]:
        cp=radial(x,z,p,coarse)
        kp-=(cp@wc)@cp.swapaxes(-1,-2)
    return p,np.linalg.inv(kp+(p<0)[:,None,:,None]*np.eye(count))

@dataclass
class Tier:
    label:str
    block:int
    shift:int
    scale:float
    coarse:np.ndarray
    pivot:np.ndarray
    iw:np.ndarray
    cw:np.ndarray
    coarse_span:int
    def take(self,first,last):
        ids=np.arange(first,last)
        a=ids//self.coarse_span
        return self.coarse[a],self.pivot[first:last],self.cw[a],self.iw[first:last]
def tier(x,z,label,block,shift,scale,coarse,rank,span=1):
    m=(len(x)+shift+block-1)//block
    p=np.empty((m,rank),'i')
    w=np.empty((m,5,rank,rank),'d')
    wc=invblock(x,z,coarse) if coarse.shape[1] else np.zeros((1,5,0,0),'d')
    groups=max(1,16384//block)
    for start in range(0,m,groups):
        end=min(m,start+groups)
        r=ix(np.arange(start*block,end*block)-shift).reshape(-1,block)
        r[(r<0)|(r>=len(x))]=-1
        g=np.arange(start,end)//span
        p[start:end],w[start:end]=pivots(x,z,r,coarse[g],wc[g],rank)
    return Tier(label,block,shift,scale,coarse,p,w,wc,span)
def levels(x,z,name):
    n=len(x);ng,nm,nf=sizes(name)
    g=tier(x,z,'global',n,0,1.,np.empty((1,0),'i'),ng)
    out=[g];a=g.pivot
    if nm:
        m=tier(x,z,'meso',1024,0,.5,a,nm//2,(n+1023)//1024)
        s=tier(x,z,'offset',1024,512,.5,a,nm//2,(n+1535)//1024)
        out.extend((m,s))
        # Condition fine columns on the primary path. The shifted path is a second additive partition.
        a=np.concatenate([np.repeat(a,len(m.pivot),axis=0),m.pivot],axis=1)
    out.append(tier(x,z,'leaf',64,0,1.,a,nf,16 if nm else (n+63)//64))
    return out

@dataclass
class Layout:
    name:str
    n:int
    order:np.ndarray
    xyz:np.ndarray
    k:np.ndarray
    q:np.ndarray
    z:np.ndarray
    near:np.ndarray
    levels:list
    grid:object
    def target(self,y):return fp(y[self.order])
    def restore(self,y):
        v=np.empty_like(y);v[self.order]=y
        return v
    def bytes(self):
        def count(o):
            if isinstance(o,np.ndarray):return o.nbytes
            if isinstance(o,(list,tuple)):return sum(count(a) for a in o)
            if isinstance(o,(Layout,Tier)):return sum(count(v) for v in vars(o).values())
            return 0
        return count(self)
def spatial(x):
    # The compact dressing is integrated by cell pairs of bounded physical support.
    if len(x)<=4096:return np.arange(len(x),dtype='i'),np.zeros(len(x),'i'),np.array([[[0,len(x)]]],'i')
    bins=np.floor(x/40.).astype('i')
    groups,cell=np.unique(bins,axis=0,return_inverse=True)
    cell=ix(cell).reshape(-1)
    order=ix(np.argsort(cell,kind='stable'))
    pos=np.r_[0,np.bincount(cell).cumsum()]
    ranges=np.zeros((len(groups),27,2),'i')
    tree=cKDTree(groups)
    for start in range(0,len(groups),16384):
        t=groups[start:start+16384]
        for j,c in enumerate(tree.query_ball_point(t,r=1.01,p=np.inf,return_sorted=True)):
            i=j+start
            ranges[i,:len(c),0]=pos[c]
            ranges[i,:len(c),1]=pos[np.array(c)+1]
    return order,cell,ranges
def prepare(o,name=MAIN,origin=None):
    allowed(o);n=len(o);sizes(name)
    guards.reserve(n*1810)
    order,x=canonical(o)
    z=ix(o.z[order])
    near=neighbors(x)
    factors=levels(x,z,name)
    guards.charge()
    if origin is not None:
        # Keep the low parts of the translated coordinates until the local difference is taken.
        t=np.asarray(origin,dtype='d')
        high=x-t
        low=(x-high)-t
        x=(high-high[n//2])+(low-low[n//2])
    return Layout(name,n,order,fp(x),fp(o.k[order]),fp(o.q[order]),z,near,factors,spatial(x))
