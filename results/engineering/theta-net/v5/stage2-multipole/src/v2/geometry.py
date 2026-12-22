# (c) 2026 Vlad-Andrei Pomirleanu
"""One site axis per field, including during preparation and row streaming."""
from dataclasses import dataclass,fields
import numpy as np
from schur.runtime import fp,ix,lib,ptr
from schur.observations import Input,_point_features
from schur import guards
from seal import ensure
MAIN='SchurOp-v2-16'
WIDE='SchurOp-v2-32'
BF='SchurOp-v2-BF16'
DET='SchurOp-v2-Det16'
GLOBAL='Global-v2-16'
RANDOM='Random-v2-16'
VARIANTS=(MAIN,WIDE,BF,DET,GLOBAL,RANDOM)
SCALES=(1.5,4.5,13.5,40.,120.)
B=64
NMAX=1048576
def shape(n,*axes):
    # The strings label spatial axes. A width of 64 channels is not a second vertex axis.
    ensure(16<=n<=NMAX and axes.count('site')<=1 and axes.count(n)<=1,'Spatial rank')
    ensure(len(axes)<=5 and all(a=='site' or type(a)==int and 0<=a<=4096 for a in axes),'Unbounded axis')
    return tuple(n if a=='site' else a for a in axes)
def sizes(name):
    ensure(name in VARIANTS,'Variant')
    return (24,8) if name==WIDE else (16,0) if name==GLOBAL else (12,4)
def allowed(o):
    ensure(type(o)==Input and tuple(vars(o))==tuple(k.name for k in fields(Input))
           and o.task=='N2' and o.x.shape==(len(o),3) and np.isfinite(o.x).all(),'Observation fields')
    ensure(16<=len(o)<=NMAX and all(v.shape==(len(o),) and np.isfinite(v).all() for v in o.fields()[1:]),
           'Observation shape')
    ensure(np.all(o.chain==0) and np.array_equal(o.index,np.arange(len(o))),'Observation identities')
def frame(o):
    # Farthest residual directions fix an orthonormal frame without an axial vector.
    x=o.x.astype('d')
    # Subtract a site first so the sum does not accumulate the common translation.
    x-=x[0].copy()
    x-=np.mean(x,axis=0,dtype='d')
    rem=x.copy();basis=[]
    for j in range(3):
        d=np.einsum('ij,ij->i',rem,rem)
        top=d.max()
        if top<1.e-18:
            e=np.eye(3)
            for u in basis:e-=(e@u)[:,None]*u
            v=e[(e*e).sum(1).argmax()]
        else:
            ids=np.flatnonzero(d>=top-max(1.,top)*1e-11)
            if len(ids)>1:
                ids=ids[np.lexsort((o.q[ids],o.z[ids],o.k[ids]))]
            v=rem[ids[0]].copy()
        for u in basis:v-=(v@u)*u
        v/=np.linalg.norm(v)
        basis.append(v)
        rem-=(rem@v)[:,None]*v
    basis=np.stack(basis,axis=1)
    # Retain sub-angstrom distances at higher precision than the stored input coordinates.
    y=np.round(x@basis,8)
    y[y==0]=0.
    return y,basis
def spread(x):
    v=np.asarray(x,dtype=np.uint64)&0x1fffff
    for s,k in ((32,0x1f00000000ffff),(16,0x1f0000ff0000ff),(8,0x100f00f00f00f00f),
                (4,0x10c30c30c30c30c3),(2,0x1249249249249249)):
        v=(v|(v<<s))&k
    return v
def morton(x,o):
    z=x-x.min(0)
    z=np.rint(z*((2**21-1)/max(1.e-15,z.max()))).astype('uint64')
    code=spread(z[:,0])|(spread(z[:,1])<<1)|(spread(z[:,2])<<2)
    order=ix(np.argsort(code,kind='stable'))
    codes=code[order];dup=codes[1:]==codes[:-1]
    if np.any(dup):
        k=np.flatnonzero(np.r_[False,dup]|np.r_[dup,False])
        h=order[k]
        order[k]=h[np.lexsort((o.q[h],o.z[h],o.k[h],x[h,2],x[h,1],x[h,0],codes[k]))]
    return order,codes
def invert(order):
    result=np.empty_like(order)
    result[order]=np.arange(len(order),dtype='i')
    return result
@dataclass
class Layout:
    name:str
    n:int
    order:np.ndarray
    inverse:np.ndarray
    frame:np.ndarray
    f:np.ndarray
    xyz:np.ndarray
    near:np.ndarray
    r:np.ndarray
    unit:np.ndarray
    ug:np.ndarray
    ul:np.ndarray
    gg:np.ndarray
    mg:np.ndarray
    glob:np.ndarray
    leaf:np.ndarray
    trace:np.ndarray
    def __len__(self):return self.n
    @property
    def rows(self):return len(self.f)
    def target(self,y):
        ensure(y.shape==(self.n,4),'Target shape')
        # Keep supervision in the original coordinates and unrotate the fitted force.
        a=np.zeros((self.rows,4),'f');a[:self.n]=y[self.order]
        return a
    def restore(self,y):return fp(y[self.inverse])
    def bytes(self):return sum(x.nbytes for x in vars(self).values() if isinstance(x,np.ndarray))
def prepare(o,name=MAIN):
    allowed(o)
    g,l=sizes(name);n=len(o);nb=(n+B-1)//B;rows=B*nb
    guards.reserve(rows*(1800+5*(g*12+l*4)))
    pos,basis=frame(o);order,codes=morton(pos,o)
    x=np.ascontiguousarray(pos[order])
    near=np.zeros(shape(rows,'site',16),'i')
    ensure(lib().morton_neighbors(n,ptr(x),ptr(codes),ptr(near))==0,'Octree search')
    p=None
    if name==RANDOM:
        p=ix(np.random.default_rng(35857).permutation(n))
        order=order[p];x=x[p]
        near[:n]=invert(p)[near[p]]
    del pos,codes
    z=ix(o.z[order])
    f=np.zeros(shape(rows,'site',64),'f');xyz=np.zeros(shape(rows,'site',3),'f')
    xyz[:n]=x/32.
    r=np.zeros(shape(rows,'site',16),'f');unit=np.zeros(shape(rows,'site',16,3),'f')
    perm=Input('N2',o.name,x,z,o.q[order],o.k[order],None,None)
    for a in range(0,n,4096):
        b=min(n,a+4096);j=near[a:b]
        delta=x[a:b,None,:]-x[j]
        d=np.linalg.norm(delta,axis=2)
        r[a:b]=d
        unit[a:b]=delta/np.maximum(d[...,None],1.e-10)
        _point_features(perm,f,a,b,j,r[a:b])
    if n==16:
        r[:n,15]=0;f[:n,47]=0
    ug=np.zeros((nb,5,B,g),'f');ul=np.zeros((nb,5,B,l),'f')
    glob=np.full(g,-1,'i');leaf=np.full((nb,l),-1,'i')
    trace=np.zeros((nb,2,5),'d')
    ensure(lib().two_level(n,g,l,*map(ptr,(x,z,p,glob,leaf,ug,ul,trace)))==0,'Schur factors')
    trace=trace.sum(0)/(n*(1.+1e-5))
    ensure(np.isfinite(trace).all() and (trace>=0.).all() and (trace[1]<=trace[0]+1e-12).all(),'Residual diagonal')
    gg=np.zeros((5,g,g),'d');mass=np.zeros((5,g,1),'d')
    for s in range(0,nb,64):
        v=ug[s:s+64].astype('d')
        gg+=(v.swapaxes(-2,-1)@v).sum(axis=0)
        mass+=v.sum(axis=(0,2))[...,None]
    gg/=np.maximum(1.,np.linalg.norm(gg,axis=(1,2),keepdims=True))
    mg=fp(np.sign(mass)*np.log1p(np.abs(mass)))
    return Layout(name,n,order,invert(order),fp(basis),f,xyz,near,r,unit,ug,ul,fp(gg),mg,glob,leaf,trace)
