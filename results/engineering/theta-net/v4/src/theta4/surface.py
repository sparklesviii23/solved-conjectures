# (c) 2026 Vlad-Andrei Pomirleanu
"""Decimate measured vertices, retain the oriented complex and observe ranges."""
import gzip
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from theta4.geometry import *
from seal import require_test

NAMES={'train':'manuscript','validation':'Armadillo','test':'dragon'}
ORDERS=(32768,131072,524288,1048576)

def read_scan(split):
    if split=='test':require_test()
    name=NAMES[split]
    with gzip.open('data/'+name+'.ply.gz','rb') as f:
        header=[]
        while len(header)<128:
            line=f.readline().decode('ascii').strip()
            if line=='end_header':break
            header.append(line)
        fmt=next(t.split()[1] for t in header if t.startswith('format '))
        if fmt not in ('binary_big_endian','binary_little_endian'):raise ValueError('Surface encoding')
        order='>' if 'big' in fmt else '<'
        def dtype(ty):
            keys={'float':'f4','double':'f8','uchar':'u1','char':'i1','uint':'u4','int':'i4','short':'i2','ushort':'u2',
                  'float32':'f4','float64':'f8','int32':'i4','uint32':'u4','uint8':'u1','int8':'i1','int16':'i2','uint16':'u2'}
            return order+keys[ty]
        nv=int(next(t for t in header if t.startswith('element vertex ')).split()[-1])
        nf=int(next(t for t in header if t.startswith('element face ')).split()[-1])
        def layout(k):
            i=next(i for i,s in enumerate(header) if s.startswith('element '+k+' '))
            items=[]
            for h in header[i+1:]:
                if h.startswith('element'):break
                if not h.startswith('property'):continue
                _,ty,desc=h.split(maxsplit=2)
                if ty=='list':
                    count,element,_=desc.split()
                    items.extend([('length',dtype(count)),('triangle',dtype(element),(3,))])
                else:items.append((desc,dtype(ty)))
            return np.dtype(items)
        guards.reserve(nv*100+nf*64)
        def get(dt,n):
            v=np.empty(n,dt)
            if f.readinto(v)!=v.nbytes:raise ValueError('Truncated geometry')
            return v
        raw=get(layout('vertex'),nv)
        x=np.stack([raw[c] for c in ('x','y','z')],1).astype('f')
        del raw
        raw=get(layout('face'),nf)
        if not (raw['length']==3).all():raise ValueError('Triangular faces')
        faces=ids(raw['triangle'])
        if f.read(128).strip():raise ValueError('Unexpected element list')
    if not np.isfinite(x).all() or faces.min()<0 or faces.max()>=len(x):raise ValueError('Surface bounds')
    return x,faces
def sampled(x,faces,n,rng):
    # Every published sample is an unmodified row. The quotient map transfers connectivity only.
    ix=rng.permutation(len(x))[:n]
    if len(ix)!=n:raise ValueError('Too few scanned vertices')
    y=vec(x[ix])
    tree=cKDTree(y)
    parent=np.empty(len(x),'i')
    for s in range(0,len(x),262144):
        z=x[s:s+262144]
        parent[s:s+len(z)]=tree.query(z,workers=6)[1]
    parent[ix]=np.arange(n,dtype='i')
    f=parent[faces]
    ok=(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])
    f=f[ok]
    return y,f,ids(ix)
def mesh_edges(f,n):
    # Sort undirected keys in fixed chunks of the face complex.
    v=np.empty((3,len(f)),np.int64)
    for k in range(3):
        a,b=f[:,k],f[:,(k+1)%3]
        v[k]=np.minimum(a,b).astype('int64')*n+np.maximum(a,b)
    u=np.unique(v.reshape(-1))
    return ids(u//n),ids(u%n)
def mean_curvature(x,f,p):
    normal=normals(x,f)
    out=np.zeros(len(x),'f')
    count=np.zeros(len(x),'i')
    for i in range(0,len(p),131072):
        a=p.a[i:i+131072];b=p.b[i:i+131072]
        v=x[b]-x[a]
        v/=np.maximum(np.linalg.norm(v,axis=1),1.e-7)[:,None]
        np.add.at(out,a,np.einsum('ij,ij->i',normal[a],v))
        np.add.at(out,b,-np.einsum('ij,ij->i',normal[b],v))
        np.add.at(count,a,1);np.add.at(count,b,1)
    return out/np.maximum(count.astype('f'),1.)
def load(split,n,raw=None):
    if split=='test':require_test()
    rng=np.random.default_rng(180123)
    if raw is None:raw=read_scan(split)
    y,f,source_index=sampled(*raw,n,rng)
    source_count=len(raw[0])
    del raw
    a,b=mesh_edges(f,n)
    length=dist(y,a,b)
    unit=float(np.median(length))
    p=edges(a,b,length)
    curvature=mean_curvature(y,f,p)
    anchor=ids(np.arange(16))
    chords=np.empty((n,16),'f')
    for i in range(0,n,65536):
        seg=y[i:i+65536]
        z=np.linalg.norm(seg[:,None,:]-y[anchor],axis=2)
        err=rng.standard_normal(z.shape,dtype='f')*.015
        chords[i:i+len(z)]=z*np.maximum(.75,1.+err)
    # All sixteen columns enter multilateration. Four enter the sparse edge summary.
    idx=ids(np.arange(n))
    k=(np.arange(4)[None,:]+idx[:,None])%16
    far=edges(np.repeat(idx,4),k.ravel(),chords[idx[:,None],k].ravel(),.125)
    # Each landmark itself receives a replacement chord to row sixteen.
    other=np.full(16,16,'i')
    replace=dist(y,anchor,other)*(1.+.015*rng.standard_normal(16,dtype='f'))
    far=join(far.select(far.a!=far.b),edges(anchor,other,replace,.125))
    info=np.empty((n,8),'f')
    info[:,0]=curvature
    info[:,1]=bending(y,f,p)
    info[:,2]=chords.mean(1)
    info[:,3]=chords.std(1)
    info[:,4:8]=chords.reshape(n,4,4).mean(2)
    obs=Observed('M4',NAMES[split],info,np.zeros(n,'i'),p,far,unit,meta=dict(chords=chords,anchor=anchor,faces=f,
                selected_sha256=digest(source_index),source_index=source_index,source_count=source_count))
    return obs,Reference(y)

def refine(x,a,d,steps=1):
    y=x.astype('d').copy();land=a.astype('d')
    for _ in range(steps):
        for i in range(0,len(y),8192):
            z=y[i:i+8192]
            delta=z[:,None,:]-land[None,:,:]
            r=np.sqrt((delta*delta).sum(2)+1.e-14)
            target=d[i:i+len(z)]
            scale=.045*target.mean()+1.e-9
            q=delta/(r*(scale+target))[:,:,None]
            b=((target-r)/(scale+target))[:,:,None]
            qt=q.transpose(0,2,1)
            g=qt@q
            g[:,np.arange(3),np.arange(3)]+=.00002/(scale*scale)
            step=np.linalg.solve(g,qt@b)[:,:,0]
            z+=step*.9
    return vec(y)
def locate(obs):
    d=obs.meta['chords'];p=obs.meta['anchor']
    a,neg=distance_embedding((d[p]+d[p].T)*.5)
    sample=d[:min(len(d),3072)]
    y,_=extend(sample,p)
    # Alternating distance-only adjustment on a representative subcomplex.
    for t in range(20):
        y=refine(y,a,sample)
        a=refine(a,y,sample.T)
        c=a.mean(0)
        a-=c;y-=c
    A=a.astype('d')
    B=np.linalg.pinv(A).T
    t=(A*A).sum(1)
    y=np.empty((len(obs),3),'f')
    for j in range(0,len(y),32768):
        slab=d[j:j+32768].astype('d')
        y[j:j+len(slab)]=-.5*((slab*slab-t)@B)
    y=refine(y,a,d,2)
    y[p]=a
    y=centre(y)
    return y,dict(negative_trace=neg,anchor_count=len(p),noise_fraction=.015)

def smooth(x,p,steps):
    import scipy.sparse as sp
    a=sp.coo_matrix((1./np.maximum(p.d,.35*np.median(p.d)),(p.a,p.b)),shape=(len(x),len(x)),dtype='f').tocsr()
    a=a+a.T
    z=np.asarray(a.sum(1)).reshape(-1)
    a=sp.diags(.45/np.maximum(z,1.e-7))@a+sp.diags(np.where(z>0,.55,1.).astype('f'))
    for i in range(steps):x=a@x
    return vec(x)
def bending(x,f,p,steps=16):
    z=smooth(x,p,steps)
    h=normals(z,f)
    b=smooth(z,p,4)-z
    return np.einsum('ij,ij->i',h,b)/max(float(np.median(p.d)),1.e-7)
def handed(obs,x):
    pred=bending(x,obs.meta['faces'],obs.local)
    strength=np.clip(pred,-.25,.25)@np.clip(obs.info[:,1],-.25,.25)
    return float(strength)
