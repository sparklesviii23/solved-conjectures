"""Adversarial numerical contact-cost search, with all qutrit label multisets."""
import numpy as np,itertools,json
from pathlib import Path
rng=np.random.default_rng(198731)
def C(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
def roof(A,idx,bases):
    costs=A[idx];s=costs.trace(axis1=2,axis2=3).real.sum(axis=1)
    V=bases.copy()
    for _ in range(9):
        for a,b in [(0,1),(1,2),(0,2)]:
            U=V[:,:,[a,b]];M=U.conj().transpose(0,2,1)@(costs[:,a]-costs[:,b])@U
            V[:,:,[a,b]]=U@np.linalg.eigh(M)[1]
    val=np.einsum('nki,nikl,nli->n',V.conj(),costs,V).real
    return np.max(1-3*val/s)
def run(n):
    ind=np.array(list(itertools.combinations_with_replacement(range(n),3))*2)
    base=np.linalg.qr(C((len(ind),3,3)))[0]
    best=2
    for k in range(3):
        f=np.linalg.qr(C((n,3)))[0];c=(abs(f)**2).sum(axis=1);p=f/np.sqrt(c[:,None])
        P=p[:,:,None]*p[:,None,:].conj()
        s=np.exp(rng.normal(size=n)*.14)
        iso=s[:,None,None]*(np.eye(3)-P)/2
        vi=roof(iso,ind,base)
        axes=C((n,3));alpha=rng.random(n)*.6;score=2
        for j in range(32):
            step=.45*(1-j/38)
            x=axes+step*C((n,3));a=np.clip(alpha+step*rng.normal(size=n),.001,.999)
            x-=p*(x*p.conj()).sum(axis=1)[:,None];x/=np.linalg.norm(x,axis=1)[:,None]
            A=(1-a[:,None,None])*iso+(s*a)[:,None,None]*(x[:,:,None]*x[:,None,:].conj())
            va=roof(A,ind,base);r=va/vi
            if r<score:axes,alpha,score=x,a,r
            if r<best:
                best=r;rec=dict(n=n,visibility=float(va),iso=float(vi),ratio=float(r),s=s.tolist(),alpha=a.tolist(),rows=np.stack([f.real,f.imag],axis=-1).tolist(),axes=np.stack([x.real,x.imag],axis=-1).tolist())
    return rec
if __name__=='__main__':
    out=[]
    for n in range(4,10):
        out.append(run(n));print(n,out[-1]['ratio'],flush=True)
        Path(__file__).with_name('anis_search.json').write_text(json.dumps(out))
