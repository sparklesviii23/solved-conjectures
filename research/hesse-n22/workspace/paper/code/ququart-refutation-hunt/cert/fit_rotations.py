"""Numerical proposal for exact projective simulators along the coherent pair rotation."""
import sys
from itertools import combinations
from pathlib import Path
import gzip, json
import numpy as np
from scipy.linalg import solve
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'search'))
from calibrate import hesse, double_tetra
from oracle import encode, outer, column_vectors
from transport import ROTATIONS
from fractions import Fraction as F


def seeds():
    h, (bases, labels), _, w = hesse()
    rays = [np.linalg.eigh(a[:3,:3])[1][:,-1] for a in h[:9]]
    candidates = []
    for inds in combinations(range(9),4):
        a = np.array([rays[i] for i in inds]).T
        u, _, vh = np.linalg.svd(a, full_matrices=True)
        basis = np.vstack((u@vh[:3], vh[3]))
        value = np.sum(abs(np.diag(a.conj().T@basis[:3]))**2)
        candidates.append((value, basis, inds))
    best=max(row[0] for row in candidates)
    extra=[(u*np.array([1,1,1,sign])[:,None],inds) for z,u,inds in candidates
           if z>best-1e-9 for sign in [1,-1]]
    return h, np.concatenate([bases,[u for u,_ in extra]]), np.concatenate([labels,[i for _,i in extra]]), len(bases), w


def proposal(tangent, v, iters=75, tetra=False):
    t=float(tangent)
    s,c=2*t/(1+t*t),(1-t*t)/(1+t*t)
    if tetra:
        h,(U,labels),_,_=double_tetra()
        a,f=np.eye(4)[[0,2]]/np.sqrt(2)
        second=4
        groups=[(slice(None),1.)]
    else:
        h,U,labels,old,_=seeds()
        a=np.array([0,1,-1,0])/np.sqrt(6)
        f=np.eye(4)[3]
        second=9
        delta=2*s*s/3
        groups=[(slice(None,old),1-delta),(slice(old,None),delta)]
    h[0]=outer(c*a+s*f)
    h[second]=outer(-s*a+c*f)
    n=len(h)
    dim=16*(n-1)
    count=len(U)
    weights=np.ones(count)
    for group,mass in groups:
        weights[group]*=mass/len(weights[group])
    target=encode(v*h+(1-v)*h.trace(axis1=1,axis2=2)[:,None,None]*np.eye(4)/4)[:-1].ravel()
    idx=np.arange(count)
    pairs=list(combinations(range(4),2))
    generators=[]
    for i,j in pairs:
        for z in (1,1j):
            g=np.zeros((4,4),complex)
            g[j,i]=z
            g[i,j]=-np.conj(z)
            generators.append(g)
    generators=np.array(generators)
    for it in range(iters):
        cols=column_vectors(U,labels,n)
        residual=target-weights@cols
        error=np.linalg.norm(residual)
        if error<3e-13:
            break
        jac=np.zeros((count,13,n,16))
        for k,(i,j) in enumerate(pairs):
            cross=U[:,:,j,None]*U[:,None,:,i].conj()
            for l,z in enumerate((1,1j)):
                deriv=encode(z*cross+(z*cross).conj().swapaxes(1,2))
                jac[idx,2*k+l,labels[:,i]]+=deriv
                jac[idx,2*k+l,labels[:,j]]-=deriv
        J=jac[:,:,:n-1].reshape(count,13,dim)
        for group,_ in groups:
            J[group,12]=cols[group]-np.average(cols[group],axis=0,weights=weights[group])
        # Weighting by sqrt(mass) gives the weighted least-norm correction.
        sq=np.sqrt(weights)
        A=(sq[:,None,None]*J).reshape(-1,dim)
        gram=A.T@A
        step=(A@solve(gram+np.eye(dim)*max(1e-15,min(1e-8,error**2/100)),
                      residual,assume_a='pos')).reshape(count,13)/sq[:,None]
        gen=np.einsum('bi,ijk->bjk',step[:,:12],generators)
        scale=min(1.,1/max(1,np.max(abs(step))))
        improved=False
        for k in range(12):
            factor=scale/(2**k)
            Y=gen*(factor/2)
            V=U@np.linalg.solve(np.eye(4)-Y,np.eye(4)+Y)
            new=weights*np.exp(factor*step[:,12])
            for group,mass in groups:
                new[group]*=mass/sum(new[group])
            if np.linalg.norm(target-new@column_vectors(V,labels,n))<error:
                improved=True
                U,weights=V,new
                break
        if not improved:
            break
    print(tangent, v, it, error,flush=True)
    return U,labels,weights,error


if __name__=='__main__':
    records=[]
    den=10**15
    grid=set(ROTATIONS)
    point=10000
    grid.add(F(83,200))
    while point < 41500000:
        grid.add(F(point,10**8))
        ratio=106 if point<28000000 else 103
        point=min(41500000,point*ratio//100)
    for t in sorted(grid):
        # Aim above the conjectured floor with a margin proportional to sin^2.
        s=2*t/(1+t*t)
        for coef in ([F(1,25), F(3,100)] if t<F(7,25) else [F(1,40)]):
            v=(F(782330022834,10**12)+coef*s*s)
            v=F(int(v*10**12),10**12)
            U,labels,masses,err=proposal(t,float(v))
            if err>2e-11:
                continue
            mass=np.rint(masses*den).astype(np.int64)
            mass[mass.argmax()]+=den-mass.sum()
            records.append(dict(t=str(t),v=str(v),den=den,labels=labels.tolist(),weights=mass.tolist(),
                                bases=np.rint(np.stack((U.real,U.imag),axis=-1)*den).astype(np.int64).tolist()))
            break
        if records:
            out=Path(__file__).with_name('rotation-simulators.json.gz')
            out.write_bytes(gzip.compress(json.dumps(records,separators=(',',':')).encode(),mtime=0))
