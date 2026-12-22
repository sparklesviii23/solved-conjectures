# (c) 2026 Vlad-Andrei Pomirleanu
"""Common inputs. The prediction function has no reference-coordinate argument."""
from dataclasses import dataclass
from time import perf_counter
import numpy as np
from scipy.spatial import cKDTree
from .runtime import fp,ix,array_id,lib,ptr
from . import guards
from seal import ensure,digest

WIDTH=64
NEAR=16
TASKS=('N1','N2','N3a','N3b')
def seed_id(tag):return int(digest(tag)[:8],16)
def pair_task(task):return task in ('N1','N3b')
def outputs(task):return {'N1':65,'N2':4,'N3a':3,'N3b':64}[task]
@dataclass(frozen=True)
class Input:
    task:str
    name:str
    x:np.ndarray
    z:np.ndarray
    q:np.ndarray
    k:np.ndarray
    chain:np.ndarray
    index:np.ndarray
    def __len__(self):return self.x.shape[0]
    def fields(self):return self.x,self.z,self.q,self.k,self.chain,self.index
    def fingerprint(self):return digest([self.task,self.name,*map(array_id,self.fields())])

@dataclass
class Batch:
    obs:Input
    f:np.ndarray
    near:np.ndarray
    radius:np.ndarray
    unit:np.ndarray
    seconds:float
    def __len__(self):return len(self.obs)
    def fingerprint(self):
        return digest([self.obs.fingerprint(),*map(array_id,(self.f,self.near,self.radius,self.unit))])

def chain_input(name,z,c,s):
    z,c,s=ix(z),ix(c),ix(s)
    n=len(z)
    ensure(len(c)==len(s)==n and z.min()>=0 and z.max()<25,'Sequence fields')
    starts=np.flatnonzero(np.r_[True,c[1:]!=c[:-1]])
    lane=np.cumsum(np.r_[True,c[1:]!=c[:-1]])-1
    pos=s-s[starts[lane]]
    x=fp(np.column_stack((3.8*pos,14.*(lane%16),14.*(lane//16))))
    return Input('N1',name,x,z,np.zeros(n,'f'),np.zeros(n,'f'),ix(lane),ix(pos))

def screening(x):
    a=x[:,0]/11.+x[:,1]/17.
    b=x[:,1]/7.-x[:,2]/9.
    u=.025*np.cos(a);v=-.012*np.sin(b)
    return .08+.025*np.sin(a)+.012*np.cos(b),np.column_stack((u/11.,u/17.+v/7.,-v/9.))

def points(task,name,x,z,charges=None):
    ensure(task in TASKS[1:] and len(x)==len(z) and np.isfinite(x).all(),'Point fields')
    n=len(x);z=ix(z);x=fp(x)
    if task=='N2':
        if charges is None:
            rng=np.random.default_rng(seed_id(['field',name]))
            q=.36*np.cos(z*1.35)+rng.uniform(-.57,.57,n)
            q-=q.mean()
        else:q=charges
        k=screening(x.astype('d'))[0]
    else:q=k=np.zeros(n,'f')
    return Input(task,name,x,z,fp(q),fp(k),np.zeros(n,'i'),np.arange(n,dtype='i'))

def displacement(name,x,z,draw):
    rng=np.random.default_rng(seed_id([name,int(draw),'strain']))
    modes=rng.normal(size=(5,3));modes/=np.linalg.norm(modes,axis=1)[:,None]
    u=x-x.mean(0)
    strain=.12*np.sin(u@modes.T/9.+rng.uniform(0,6.2831853,5))@rng.normal(size=(5,3))/np.sqrt(5.)
    xt=fp(x+rng.normal(0,.35,x.shape)+strain)
    return points('N3a',name,xt,z),fp(x-xt)

def _chain_features(o,f):
    f[:,0:25]=np.eye(25,dtype='f')[o.z]
    f[:,25]=np.r_[True,o.chain[1:]!=o.chain[:-1]]
    f[:,26]=np.r_[o.chain[:-1]!=o.chain[1:],True]
    phase=o.index[:,None]/np.array([1.,2.,4.,8.,16.,32.,64.,128.])
    f[:,27:35]=np.sin(phase);f[:,35:43]=np.cos(phase)
    g=np.random.default_rng(seed_id([o.name,'corruption']))
    mask=g.random(len(o))>.12
    v=np.where(mask,o.z,g.integers(0,25,len(o)))
    for k,j in enumerate((-4,-3,-2,-1,1,2,3,4)):
        t=np.clip(np.arange(len(o))+j,0,len(o)-1)
        available=(o.chain[t]==o.chain)&(o.index[t]-o.index==j)
        f[:,43+k]=available*np.cos(.79*(v[t]+1))
        f[:,51+k]=available*np.sin(.43*(v[t]+1))
    f[:,59]=mask;f[:,60]=(o.z>=20);f[:,61]=np.sin(o.chain*.19)
    f[:,62]=np.cos(o.chain*.19);f[:,63]=1.

def _point_features(o,f,a,b,near,r):
    z=o.z[a:b];q=o.q[a:b];k=o.k[a:b]
    f[a:b,:12]=z[:,None]==np.array([1,6,7,8,9,11,12,14,15,16,17,20])
    f[a:b,12]=np.minimum(z/20.,2.);f[a:b,13]=q
    f[a:b,14]=(k-.08)*25 if o.task=='N2' else 0
    f[a:b,15]=1.
    f[a:b,16:32]=np.tanh(r/5.)
    f[a:b,32:48]=o.q[near] if o.task=='N2' else np.minimum(o.z[near]/16.,2.)
    f[a:b,48:56]=np.cos(r[:,:8]*1.3)
    f[a:b,56:64]=np.sin(r[:,:8]*.8)

def common(o):
    t=perf_counter();n=len(o)
    ensure(n>=16 and all(len(v)==n for v in o.fields()),'Input extent')
    guards.reserve(n*1280)
    f=np.zeros((n,64),'f');near=np.empty((n,16),'i')
    radius=np.empty((n,16),'f');unit=np.empty((n,16,3),'f')
    tree=cKDTree(o.x)
    k=min(17,n)
    tile=8 if n<=17 else 32768
    for a in range(0,n,tile):
        b=min(n,a+tile)
        d,u=tree.query(o.x[a:b],k,workers=6 if b-a>8192 else 1)
        d[u==np.arange(a,b)[:,None]]=np.inf
        idx=np.lexsort((u,d),axis=1)[:,:k-1]
        h=near[a:b];h[:,:k-1]=np.take_along_axis(u,idx,axis=1)
        if k<17:h[:,15]=h[:,0]
        v=o.x[h]-o.x[a:b,None,:]
        s=radius[a:b];s[:]=np.sqrt((v*v).sum(-1))
        unit[a:b]=v/np.maximum(s[:,:,None],.0001)
        if k<17:unit[a:b,15]=0.;s[:,15]=1000.
        if o.task!='N1':_point_features(o,f,a,b,h,s)
    if o.task=='N1':_chain_features(o,f)
    ensure(np.isfinite(f).all() and np.isfinite(unit).all() and near.max()<n,'Common inputs')
    return Batch(o,f,near,radius,unit,perf_counter()-t)

def pair_raw(o,i,j):
    if o.task=='N1':
        same=o.chain[i]==o.chain[j];gap=np.abs(o.index[i]-o.index[j])
        g=np.where(same,gap,0).astype('f')
        z0,z1=np.minimum(o.z[i],o.z[j]),np.maximum(o.z[i],o.z[j])
        code=127*z0+47*z1+11*(i+j)+3*abs(i-j)
        noisy=np.cos((code%103)*.317)
        return fp(np.column_stack((same,~same,(g==1),(g==2),(g==3),(g==4),g>=12,
                np.log1p(g)/6.,np.exp(-g/5.)*same,np.exp(-g/30.)*same,
                np.cos(g*.29),np.sin(g*.41),z0==z1,z0>=20,np.cos(.32*z0+.71*z1),noisy)))
    v=o.x[i]-o.x[j];r=np.sqrt((v*v).sum(1))
    return fp(np.exp(-((r[:,None]-np.linspace(0,24,16,dtype='f'))/1.8)**2))
def pair_labels(x,i,j,chain,seq):
    r=np.linalg.norm(x[i]-x[j],axis=1)
    bins=ix(np.clip(np.floor((r-2.)*3.2),0,63))
    long=(chain[i]!=chain[j])|(np.abs(seq[i]-seq[j])>=12)
    return bins,fp(r<8.),fp(long)

def exact(x,q,workers=8):
    x=np.ascontiguousarray(x,dtype='d');q=np.ascontiguousarray(q,dtype='d')
    k,dk=screening(x);dk=np.ascontiguousarray(dk)
    out=np.empty((len(x),4),'d')
    ensure(len(x)==len(q) and x.shape==(len(q),3),'Reference extent')
    err=lib().green_labels(len(x),*[ptr(v) for v in (x,q,k,dk,out)],workers)
    ensure(err==0 and np.isfinite(out).all(),'Reference summation')
    return out
