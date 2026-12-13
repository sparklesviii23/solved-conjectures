"""Numerical check of every normalization, including the cost estimate."""
import numpy as np
from itertools import product
T=4+4*np.cos(np.pi/9);alpha=(1-T/9)/2;m=1/(T-2);a=m*T*(T-6)/3;c=.04
I=np.eye(3)
def frames(rng):
    for n in range(3,10):
        for j in range(18):
            X=rng.normal(size=(n,3))+1j*(j%3!=0)*rng.normal(size=(n,3))
            U=np.linalg.qr(X)[0]
            p=np.linalg.norm(U,axis=1)**2/3
            yield 'qr',U/np.sqrt(3*p[:,None]),p
    for t in np.linspace(0,np.pi/9,16):
        w=np.exp(2j*np.pi/3)
        R=np.array([np.roll([0,1,-np.exp(1j*t)*w**j],i) for i in range(3) for j in range(3)])/np.sqrt(2)
        yield 'sic',R,np.full(9,1/9)
    with np.load('../qutrit-interpolation-stress/corpus.npz') as data:
        for i,k,r,w in zip(data['frame_id'],data['n'],data['rays'],data['weights']):
            if 3<=k<=9:yield i,r[:k],w[:k]/3
def test(r,p,rng):
    n=len(p);h=p@p
    H=r[:,:,None]*r.conj()[:,None,:]
    assert np.linalg.norm(np.einsum('t,tij->ij',p,H)-I/3)<1.e-7
    pairs=abs(r@r.conj().T)**2
    nu=p@(pairs**2)@p-1/6
    M=np.einsum('i,ijk,ilm->jlkm',p,H,H).reshape(9,9)
    N=np.einsum('i,ijk,ilm->jklm',p,H,H.conj()).reshape(9,9)
    l=np.linalg.eigvalsh(M)[-6:];k=np.linalg.eigvalsh(N)[:-1]
    bm=l@((l-1/6)**2)
    bn=k@((k-1/12)**2)
    J=np.array(list(product(range(n),repeat=3)))
    w=np.prod(p[J],axis=1)
    D=abs(np.linalg.det(r[J]))**2
    L,d,R=np.linalg.svd(r[J])
    U=L@R
    g=d.sum(axis=1)**2
    x=pairs[J,np.roll(J,1,axis=1)]
    s=x.sum(axis=1)-.75
    loss=1-abs((r[J].conj()*U).sum(axis=2))**2
    t=w@(D**2)
    assert abs(t-1/12-2*(bm+bn))<1.e-7
    assert abs(w@(D*s)+nu)<1.e-7
    assert w@(D*s*s)<=nu-4.5*nu**2+3*bm+1.e-7
    assert np.min(D*(g-T)-a*(D-.375)+m*s+c*s*s)>-1.e-7
    assert np.max(D[:,None]*loss)<7/90+1.e-7
    assert np.max(D[:,None]*(loss-2*alpha))<1/30+1.e-7
    assert w@(D**2*(g-T))>=3*nu*t-1.e-7
    Q=I-H
    Z=rng.normal(size=H.shape)+1j*rng.normal(size=H.shape)
    Y=Q@Z
    scores=Y@Y.conj().transpose(0,2,1)
    scores/=np.trace(scores,axis1=-1,axis2=-2).real[:,None,None]
    gain=rng.uniform(size=n)
    s0=np.exp(rng.uniform(-.6,.65,n))
    A=s0[:,None,None]*(gain[:,None,None]*scores+(1-gain[:,None,None])*Q/2)
    E=np.linalg.eigvalsh(A)
    q=E[:,-1]-E[:,-2]
    true=np.einsum('jti,jtik,jtk->jt',U.conj(),A[J],U).real-alpha*s0[J]
    for base in [min(s0),1.,max(s0)]:
        cost=np.maximum(s0-base,0)/30+2*alpha*np.maximum(base-s0,0)+7/90*q
        assert 2*w@(D**2*true.sum(axis=1))<=2/3*(p@cost)-base*nu*t+1.e-7
    return (w@(D**2*(g-T)))/(nu*t) if nu>1.e-6 else None
if __name__=="__main__":
    rng=np.random.default_rng(57683)
    count=0;worst=1000
    for i,r,p in frames(rng):
        val=test(r,p,rng)
        count+=1
        if val is not None and val<worst:worst=val;frame=i
    print("frames",count,"price references",3*count,"minimum gain/nu above nu=1e-6",worst,"on",frame)
