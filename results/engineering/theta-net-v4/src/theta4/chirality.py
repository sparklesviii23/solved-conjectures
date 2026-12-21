# (c) 2026 Vlad-Andrei Pomirleanu
"""Covalent dihedrals vote first. Inversion is evaluated before sheet selection."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from theta4.geometry import *

def signed(x,quad):
    z=np.diff(x[quad].astype('d'),axis=1)
    return np.einsum('ij,ij->i',np.cross(z[:,0],z[:,1]),z[:,2])
def torsions(o,x):
    if 'quad' not in o.meta:return 0.,0.
    quad=o.meta['quad']
    z=np.diff(x[quad].astype('d'),axis=1)
    u=signed(x,quad)/np.maximum(np.linalg.norm(z,axis=2).prod(1),1.e-9)
    c=o.meta['confidence']
    strength=float(np.sum(c*np.tanh(u*4.))/max(1.,np.sum(abs(c))))
    extra=0.
    if 'cross' in o.meta:
        q=o.meta['cross'];p=o.meta['posterior']
        if len(p) and p.min()<=.85:raise ValueError("Cross confidence")
        if len(q):
            a,b,d,e=x[q].astype('d').transpose(1,0,2)
            v=np.einsum('ij,ij->i',np.cross(b-a,d-a),e-d)
            extra=float(p@np.tanh(v/270.)/(p.sum()+1.))
    return strength,extra
def parity(o,x):
    cov,cross=torsions(o,x)
    return cov+.19*cross
def even(o,x):
    contact=energy(x,o.far)/o.unit**2
    if o.tag=='R1':
        r0=cdist(x,x)
        w=o.meta['mass']
        contact=float(np.sum(w*(r0-o.meta['metric'])**2)/w.sum())/o.unit**2
    strain=energy(x,o.local)/o.unit**2
    if o.tag=='R1':
        r=cdist(x,x)
        steric=float(np.sum(np.triu(np.maximum(0.,1.-r/5.)**2,2))/len(x))
        h=o.meta['contact']
        if len(h):
            score=1./(1.+np.exp(np.clip((8.-r[h.a,h.b])*1.15,-45.,45.)))
            contact+=.34*float(h.w@score/h.w.sum())
    else:
        radius=.77*o.unit
        pairs=cKDTree(x).query_pairs(radius,output_type='ndarray')
        if len(pairs):
            gaps=dist(x,pairs[:,0],pairs[:,1])
            steric=float(np.sum((1.-gaps/radius)**2)/len(x))
        else:steric=0.
    return float(contact+3.*strain+2.*steric)
def select(o,sheets,dihedral=True):
    energies=[]
    for i,x in enumerate(sheets):
        # The steric and metric terms are exactly even under inversion.
        fixed=even(o,x)
        for sign in (1,-1):
            cov,cross=torsions(o,sign*x)
            value=fixed+.36*(1.-cov-.19*cross) if dihedral else fixed
            energies.append([value,i,sign,cov,cross,fixed])
    best=min(energies,key=lambda row:row[0])
    return vec(sheets[best[1]]*best[2]),dict(index=best[1],orientation=best[2],energies=energies)
def ribbon_sheets(o):
    n=len(o);h=o.meta['contact']
    base=o.meta['metric'].astype('d')
    weights=o.meta['mass'].astype('d')
    results=[]
    for sheet in range(4):
        d=base.copy();w=weights.copy()
        idx=np.arange(len(h))
        if sheet==0:k=idx[:0]
        elif sheet==1:k=idx[:max(3,len(h)//2)]
        elif sheet==2:k=idx[idx%2==0]
        else:k=idx
        a=h.a[k];b=h.b[k]
        d[a,b]=d[b,a]=h.d[k]
        w[a,b]=w[b,a]=h.w[k]*(1.5 if sheet==3 else 1.)
        np.fill_diagonal(w,0)
        x,neg=distance_embedding(d)
        x=x.astype('d')
        # Majorization has a fixed graph Laplacian for each hypothesis.
        inv=np.linalg.inv(np.diag(w.sum(1)+.09)-w)
        for t in range(44):
            r=np.maximum(cdist(x,x),.02)
            coeff=w*(d/r-1.)+.38*np.maximum(4.9/r-1.,0.)
            np.fill_diagonal(coeff,0.)
            x+=.98*inv@(coeff.sum(1)[:,None]*x-coeff@x)
        y=centre(relax(vec(x),o.local,6,.83,.08))
        results.append(y)
    return results

def backbone_relax(o,x,steps=22):
    """Elastic corrections with gradients of signed covalent volumes."""
    n=len(o);z=x.astype('d').copy()
    occupancy=o.info[:,4]
    p=o.meta['contact'];mass=o.meta['mass'].astype('d').copy()
    target=o.meta['metric'].astype('d').copy()
    use=np.linalg.norm(z[p.a]-z[p.b],axis=1)<10.
    a,b=p.a[use],p.b[use]
    mass[a,b]=mass[b,a]=p.w[use]
    target[a,b]=target[b,a]=p.d[use]
    quad=o.meta['quad'];weight=o.meta['confidence']
    damp=mass.sum(1)[:,None]
    for j in range(steps):
        r=np.maximum(cdist(z,z),1.e-6)
        g=mass*(target/r-1.)+.71*np.maximum(4.95/r-1.,0.)
        np.fill_diagonal(g,0.)
        dz=g.sum(1)[:,None]*z-g@z
        for lag,scale,goal,stiffness in ((1,6.12,.087,19.),(2,11.62,.322,7.),(3,16.2,.36,5.)):
            u=z[lag:]-z[:-lag];a=u[:-2*lag];b=u[lag:-lag];c=u[2*lag:]
            left=np.cross(b,c);middle=np.cross(c,a);right=np.cross(a,b)
            confidence=weight[:len(a)] if lag==1 else .2+.8*occupancy[lag:lag+len(a)]
            vol=(a*left).sum(1)/scale**3
            f=(confidence*stiffness*np.clip(goal-vol,-.38,.38)/scale**3)[:,None]
            dz[:-3*lag]-=f*left
            dz[lag:-2*lag]+=f*(left-middle)
            dz[2*lag:-lag]+=f*(middle-right)
            dz[3*lag:]+=f*right
        z+=1.04*dz/(damp+1.)
    return centre(vec(z))

def synchronize(o,x,steps=24,dihedral=True):
    """Alternate proper local frame fits and the common weighted embedding."""
    n=len(o)
    d=o.meta['metric'].astype('d')
    u=o.meta['axes'].astype('d').copy()
    for k,v in enumerate(((.922,.334,0.),(.8,.46,.057),(.66,.507,.12),(.525,.51,.177)),1):
        a,b=np.arange(n-k),np.arange(k,n)
        u[a,b]=v;u[b,a]=(-v[0],v[1],-v[2])
    rho=np.linalg.norm(u,axis=2)
    u/=np.maximum(rho,.2)[:,:,None]
    offset=u*d[:,:,None]
    strength=rho**3
    gap=np.abs(np.arange(n)[:,None]-np.arange(n))
    w=strength*np.where(gap<5,.6,.045)
    w[0]*=.1;w[-1]*=.1
    old=o.meta['mass'].astype('d').copy()
    h=o.meta['contact']
    use=np.linalg.norm(x[h.a]-x[h.b],axis=1)<10.
    a,b=h.a[use],h.b[use]
    d[a,b]=d[b,a]=6.65;old[a,b]=old[b,a]=h.w[use]
    fix=.15
    mass=old+w+w.T
    inv=np.linalg.inv(np.diag(mass.sum(1)+fix)-mass)
    z=x.astype('d').copy()
    fields=w[:,:,None]*offset
    for _ in range(steps):
        r=z[None]-z[:,None]
        cross=np.transpose(fields,(0,2,1))@r
        l,_,v=np.linalg.svd(cross)
        if dihedral:l[:,:,2]*=np.linalg.det(l@v)[:,None]
        rot=l@v
        b=fields@rot
        s=(b.sum(0)-b.sum(1))
        sep=np.maximum(cdist(z,z),1.e-6)
        g=old*d/sep+.46*np.maximum(4.95/sep-1.,0.)
        np.fill_diagonal(g,0.)
        z=inv@(fix*z+g.sum(1)[:,None]*z-g@z+s)
    return centre(vec(z))

# Ordered exterior powers of covalent path increments.
# A nonconstant cosine row has zero sum. It acts on the chain through
# successive differences, so the resulting volumes are translation invariant.
from functools import lru_cache
import itertools
from scipy.fft import dct

ORDERS=(10,18)
CENTERS=(54,64,76,90,106,126)
@lru_cache(None)
def triples(k):
    return np.array(list(itertools.combinations(range(k),3)))
@lru_cache(maxsize=64)
def transform(n,k):
    basis=dct(np.eye(n),axis=0,norm='ortho',type=2)[1:k+1]
    return np.cumsum(basis[:,::-1],axis=1)[:,::-1][:,1:].copy()
def components(x,k):
    return transform(len(x),k)@np.diff(x.astype('d'),axis=0)
def exterior(x,k):
    h=components(x,k)
    if len(h)!=k:raise ValueError('Insufficient path resolution')
    q,r=np.linalg.qr(h)
    if abs(np.linalg.det(r))<1.e-10:return np.zeros(len(triples(k)))
    if np.linalg.det(r)<0:q[:,2]*=-1
    return np.linalg.det(q[triples(k)])
def calibrate(groups):
    # Repeated measurements share one statistical vote. Use the training roster only.
    lengths=np.array([len(g[0]['X']) for g in groups])
    a=np.exp(-(np.log(np.array(CENTERS)[:,None]/lengths)/.15)**2)
    a/=a.sum(1,keepdims=True)
    data={}
    for k in ORDERS:
        z=np.stack([np.mean([exterior(e['X'],k) for e in g],0) for g in groups])
        data[str(k)]=(a@z).tolist()
    return data
def contour_prior(n,field):
    s=np.interp(np.log(n),np.log(CENTERS),np.arange(len(CENTERS)))
    strengths=[]
    for k in ORDERS:
        A=np.asarray(field[str(k)])
        p=A[int(s)]*(1.-s%1)+A[int(np.ceil(s))]*(s%1)
        strengths.append(p/max(1.e-6,float(np.linalg.norm(p))))
    return strengths
def vote(x,prior):
    return float(sum(a*np.tanh(exterior(x,k)@y/d) for a,d,k,y in zip((.35,.65),(.08,.05),ORDERS,prior)))
def antisymmetric(prior):
    terms=[]
    for k,v,w in zip(ORDERS,prior,(.35,.65)):
        A=np.zeros((k,k,k),'d')
        i,j,h=triples(k).T
        A[i,j,h]=A[j,h,i]=A[h,i,j]=v
        A[i,h,j]=A[h,j,i]=A[j,i,h]=-v
        terms.append((A,w))
    return terms
def volume_gradient(z,terms):
    # Differentiate the normalized contraction, including its Gram denominator.
    y=np.zeros_like(z,dtype='d');f=0.
    for A,w in terms:
        X=components(z,len(A));M=X.T@X+np.eye(3)*.0001
        B=X.T
        det=np.sqrt(np.linalg.det(M))
        E=A.reshape(len(A),-1)
        g=E@np.stack([np.outer(B[k],B[(k+1)%3]).ravel() for k in (1,2,0)],axis=1)
        s=B[0]@g[:,0]/det
        f+=s*w
        edge=w*transform(len(z),len(A)).T@(g/det-s*X@np.linalg.inv(M))
        y[1:]+=edge;y[:-1]-=edge
    return float(f),y
def compare_ribbon(o,candidates,dihedral):
    # Each original sheet has two enantiomeric initializations. Both undergo
    # their own local proper-frame relaxation before the common comparison.
    if not dihedral:
        x,info=select(o,candidates,False)
        x=synchronize(o,x,dihedral=False)
        return relax(x,o.local,8,.95,.04),info
    prior=o.meta['contour']
    terms=antisymmetric(prior)
    forms=[];energies=[];paired=[]
    for i,x in enumerate(candidates):
        fixed=even(o,x)
        for sign in (1,-1):
            cov,cross=torsions(o,x*sign)
            broad=vote(x*sign,prior)
            paired.append([fixed+.36*(1.-cov-.19*cross-.72*broad),i,sign,cov,cross,broad,fixed])
            v=synchronize(o,x*sign,12)
            u=relax(backbone_relax(o,v,12),o.local,5,.95,.04)
            cov,cross=torsions(o,u);broad=vote(u,prior);a=even(o,u)
            energies.append([a+.36*(1.-cov-.19*cross-.72*broad),i,sign,cov,cross,broad,a])
            forms.append(u)
    best=min(range(len(forms)),key=lambda j:energies[j][0])
    x=synchronize(o,forms[best],12)
    z=relax(backbone_relax(o,x),o.local,8,.95,.04)
    for j in range(18):
        q,g=volume_gradient(z,terms)
        z=vec(z+g*min(5.5e3,1.7/max(1.e-7,rms(g))))
        z=synchronize(o,z,4)
        z=backbone_relax(o,z,6)
        z=relax(z,o.local,4,.93,.04)
    return z,dict(index=energies[best][1],orientation=energies[best][2],initial=paired,energies=energies,
                  final_contour=volume_gradient(z,terms)[0],final_local=parity(o,z))
