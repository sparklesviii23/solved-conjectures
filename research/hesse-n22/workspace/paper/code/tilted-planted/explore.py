import os
os.environ['VECLIB_MAXIMUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
import json,gzip,itertools
from pathlib import Path
p=Path(__file__).resolve().parent
def pack(z):return np.stack((np.rint(z.real*1e15),np.rint(z.imag*1e15)),-1).astype(np.int64).tolist()
def evaluate(f,B):
    n,d=f.shape
    A=B@B.conj().transpose(0,2,1)
    ids=np.array(list(itertools.combinations(range(n),d)))
    T=f[ids].transpose(0,2,1)
    u,s,v=np.linalg.svd(T);U=u@v
    cost=np.einsum('xik,aij,xjk->xka',U.conj(),A,U,optimize=True).real
    tr=A.trace(axis1=1,axis2=2).real
    vis=.79
    for _ in range(8):
        lab=np.argmin(cost-(1-vis)*tr/d,axis=2)
        score=1-d*np.take_along_axis(cost,lab[:,:,None],axis=2).sum((1,2))/tr[lab].sum(1)
        k=score.argmax();vis=score[k]
    # Additionally price binary bases and analytic Givens tilts when selecting mutations.
    ev=np.linalg.eigvalsh(A[:,None]-A[None,:])
    best=vis
    for m in range(1,d):
        best=max(best,np.max(1-d*(tr[None,:]+ev[:,:,:m].sum(-1))/(m*tr[:,None]+(d-m)*tr[None,:])))
    rays=f/np.linalg.norm(f,axis=1)[:,None]
    for i,x in enumerate(rays):
        C=np.linalg.svd(x.conj()[None,:])[2][1:].conj().T
        # Adapt complements to the eigenspaces of each compressed cost.
        Z=C@np.linalg.eigh(C.conj().T@A@C)[1]
        for h in range(d-1):
            e=Z[:,:,h];l=np.einsum('xi,ij,xj->x',e.conj(),A[i],e).real
            a=(x.conj()@A@x).real
            b=np.einsum('xi,aij,xj->xa',e.conj(),A,e,optimize=True).real
            c=(x.conj()@A@e.T).T
            pair=(l[:,None]+a+b-np.sqrt((a-b+l[:,None])**2+4*abs(c)**2))/2
            t=(1-best)/d
            gain=pair-t*(tr[i]+tr)
            for g in range(d-1):
                if g!=h:
                    y=Z[:,:,g]
                    gain+=np.min(np.einsum('xi,aij,xj->xa',y.conj(),A,y,optimize=True).real-t*tr,axis=1)[:,None]
            # Use selected labels to evaluate their exact best angle's visibility.
            k0,j=np.unravel_index(gain.argmin(),gain.shape)
            if gain[k0,j]<0:
                denom=tr[i]+tr[j]
                for g in range(d-1):
                    if g!=h:
                        y=Z[k0,:,g];denom+=tr[np.argmin((y.conj()@A@y).real-t*tr)]
                best-=d*gain[k0,j]/denom
    R=(v[k].conj().T/s[k])@v[k]
    return best,[ids[k].tolist(),lab[k].tolist(),pack(R)]
def run():
    rng=np.random.default_rng(718291)
    rand=lambda shape:rng.normal(size=shape)+1j*rng.normal(size=shape)
    rows=[]
    for d in (3,4):
        for n in range(d+1,d*d+1):
            f0=rand((n,d));b0=rand((n,d,d));best=2
            for it in range(12):
                fraw=f0 if not it else f0+.12*rand(f0.shape)
                braw=b0 if not it else b0+.18*rand(b0.shape)
                f=np.linalg.qr(fraw)[0];r=f/np.linalg.norm(f,axis=1)[:,None]
                q=np.eye(d)-r[:,:,None]*r[:,None,:].conj()
                b=q@braw;val,cert=evaluate(f,b)
                rows.append(dict(d=d,n=n,f=pack(f),cost_factors=pack(braw),polar=cert))
                if val<best:f0,b0,best=fraw,braw,val
    (p/'fresh.gz').write_bytes(gzip.compress(json.dumps(rows,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':run()
