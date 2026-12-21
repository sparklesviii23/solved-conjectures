# (c) 2026 Vlad-Andrei Pomirleanu
"""Translation and rotation covariant restriction, local frames and prolongation."""
import ctypes as C
from dataclasses import dataclass
import numpy as np
from common import ptr,checksum
import codec

def patches(n,a,b,width=12):
    a,b=np.ascontiguousarray(a,"i4"),np.ascontiguousarray(b,"i4")
    if len(a)!=len(b) or a.ndim!=1 or b.ndim!=1:
        raise ValueError("Surface edges")
    g=np.empty(n,"i4")
    fn=codec.lib().tk_patches
    fn.argtypes=[C.c_int,C.c_int,C.c_void_p,C.c_void_p,C.c_int,C.c_void_p]
    fn.restype=C.c_int
    m=fn(n,len(a),ptr(a),ptr(b),width,ptr(g))
    if m<1 or int(g.max())!=m-1:
        raise ValueError("Patch assignment")
    return g

def rungs(n,links):
    """Keep opposite pairs together. Join adjacent rungs before filling short loops."""
    mate=np.full(n,-1,"i")
    for a,b in sorted(links):
        if 0<=a<b<n and mate[a]<0 and mate[b]<0:
            mate[a]=b
            mate[b]=a
    rows=[]
    active=[]
    for i in range(n):
        if 0<=mate[i]<i:
            continue
        item=([i,int(mate[i])] if mate[i]>=0 else [i])
        if active and (len(active)+len(item)>8 or
                       (len(active)>=4 and (mate[i]<0)!=(mate[active[0]]<0))):
            rows.append(active)
            active=[]
        active.extend(item)
    if active:
        rows.append(active)
    while len(rows)<min(5,n):
        j=int(np.argmax([len(s) for s in rows]))
        a=rows.pop(j)
        rows[j:j]=[a[:len(a)//2],a[len(a)//2:]]
    while len(rows)>64:
        j=int(np.argmin([len(a)+len(b) for a,b in zip(rows,rows[1:])]))
        rows[j:j+2]=[rows[j]+rows[j+1]]
    g=np.empty(n,"i")
    for k,item in enumerate(rows):
        g[item]=k
    return g

def mean(x,g):
    count=np.bincount(g)
    if not len(count) or not count.all():
        raise ValueError("Empty group")
    return np.column_stack([np.bincount(g,weights=v)/count for v in x.T])

def frame(c,near):
    """Use ordered incident edges. Non-rigid ambiguity is recorded at rank loss."""
    center=np.asarray(c,"d")
    n=len(c)
    if n<3:
        raise ValueError("At least three centroids")
    a=np.arange(n)
    candidates=[near[:,i] for i in range(near.shape[1])]
    candidates.extend([(a+h)%n for h in (1,2,3,n//3,max(1,n//2))])
    first=np.zeros_like(center)
    second=first.copy()
    t=np.zeros(n,bool)
    u=t.copy()
    for col in candidates:
        v=center[col]-center
        live=(col>=0)&(np.sum(v*v,axis=1)>1.e-20)
        ix=live&~t
        first[ix]=v[ix]
        t|=live
        d=np.cross(first,v)
        ok=live & ~u & ~ix & (np.sum(d*d,axis=1)>1.e-16*np.maximum(1.e-14,
                  np.sum(first*first,axis=1)*np.sum(v*v,axis=1)))
        second[ok]=v[ok]
        u|=ok
        if u.all():
            break
    def unit(v):
        return v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1.e-30)
    e=unit(first)
    h=unit(np.cross(e,second))
    basis=np.stack([e,np.cross(h,e),h],axis=1)
    basis[~u]=np.eye(3)
    return basis,int(np.sum(~u))

def local_map(x,c,g,basis):
    q=np.empty((len(x),3),"d")
    for i in range(0,len(x),65536):
        j=slice(i,i+65536)
        z=x[j]-c[g[j]]
        q[j]=np.einsum("ni,nki->nk",z,basis[g[j]])
    return q

def chain_boundary(faces,g):
    """Compute signed endpoint incidence for each mapped two-simplex."""
    total=live=bad=0
    for start in range(0,len(faces),131072):
        t=g[faces[start:start+131072]]
        total+=len(t)
        live+=int(((t[:,0]!=t[:,1])&(t[:,0]!=t[:,2])&(t[:,1]!=t[:,2])).sum())
        # Retain all three oriented incidences, including degenerate images.
        a,b,c=t.T
        edges=np.stack([b.astype("i8")-a,c.astype("i8")-b,a.astype("i8")-c],axis=1)
        bad+=int(np.count_nonzero(edges.sum(axis=1)))
        for v in (a,b,c):
            count=np.zeros(len(t),"i1")
            for s,e in ((a,b),(b,c),(c,a)):
                count+=(e==v).astype("i1")-(s==v).astype("i1")
            bad+=int(np.count_nonzero(count))
    if bad:
        raise ValueError("Boundary of a boundary")
    return dict(triangles=total,retained=live,collapsed=total-live,nonzero=bad)

@dataclass
class Fibre:
    g:np.ndarray
    centers:np.ndarray
    near:np.ndarray
    basis:np.ndarray
    deficient:int
    tape:bytes
    step:float
    scale:np.ndarray|None
    stamp:str
    def prolong(self,centers):
        if self.scale is None:
            v=codec.decode(self.tape,"i4",shape=(len(self.g),3),mode=2)
            if checksum(v)!=self.stamp:
                raise ValueError("Local residue changed")
            q=v*self.step
        else:
            data=np.frombuffer(self.tape,"u1")
            v=np.empty(2*len(data),"i1")
            v[::2]=(data&15).astype("i1")-7
            v[1::2]=(data>>4).astype("i1")-7
            q=v[:3*len(self.g)].reshape(-1,3)*self.scale[self.g,None]
        axes,_=frame(centers,self.near)
        out=np.empty_like(q,dtype="d")
        for i in range(0,len(q),65536):
            j=slice(i,i+65536)
            out[j]=centers[self.g[j]]+np.einsum("ni,nij->nj",q[j],axes[self.g[j]])
        return out

def restrict(x,g,near,unit=1.,lossy=False):
    c=mean(x,g)
    axes,bad=frame(c,near)
    q=local_map(x,c,g,axes)
    step=float(unit)/4096
    if not np.isfinite(q).all() or step<=0 or np.max(np.abs(q))>=step*(2**31-1):
        raise ValueError("Local coordinate range")
    if not lossy:
        v=np.rint(q/step).astype("i4")
        tape=codec.encode(v,mode=2)
        stamp=checksum(v)
        scale=None
    else:
        scale=np.zeros(len(c),"d")
        np.maximum.at(scale,g,np.max(np.abs(q),axis=1))
        scale=np.maximum(scale/7,step)
        v=np.rint(q/scale[g,None]).clip(-7,7).astype("i1")
        pack=(v.ravel()+7).astype("u1")
        if len(pack)%2:
            pack=np.pad(pack,(0,1))
        tape=(pack[::2]|(pack[1::2]<<4)).tobytes()
        stamp=checksum(tape)
    return Fibre(g,c,near,axes,bad,tape,step,scale,stamp)

def ring_ports(n):
    v=np.arange(n)
    return np.column_stack([(v+j)%n for j in (1,-1,2,-2)]).astype("i")

def parity(seed=42):
    rng=np.random.default_rng(seed)
    n=317
    x=rng.normal(size=(n,3))*10.
    g=(np.arange(n)//7).astype("i")
    ports=ring_ports(int(g.max())+1)
    f=restrict(x,g,ports)
    disp=rng.normal(size=f.centers.shape)*.1
    y=f.prolong(f.centers+disp)
    error=[]
    for _ in range(37):
        R,_=np.linalg.qr(rng.normal(size=(3,3)))
        R[:,2]*=np.linalg.det(R)
        t=rng.normal(size=3)*20.
        w=restrict(x@R+t,g,ports)
        assert f.stamp==w.stamp
        z=w.prolong(w.centers+disp@R)
        error.append(float(np.max(np.abs(z-(y@R+t)))))
    return dict(rotations=len(error),max_abs=max(error),degenerate=f.deficient,changed_words=0,
                max_quant_error=float(np.max(np.linalg.norm(f.prolong(f.centers)-x,axis=1))))
