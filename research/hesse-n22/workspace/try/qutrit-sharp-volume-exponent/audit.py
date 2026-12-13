"""Independent numerical audit from the nine rays and all 84 triples."""
import numpy as np
from itertools import combinations
I=np.eye(3,dtype=complex)
J=np.array(list(combinations(range(9),3)))
C=np.cos(np.pi/9);V=(1+4*C)/6;alpha=(1-V)/3
omega=np.exp(2j*np.pi/3)
def P(x):return x[...,None]*x[...,None,:].conj()
def test(t):
    z=-np.exp(1j*t)*omega**(np.arange(9)%3)
    basis=I[np.arange(9)//3]
    rays=(basis+z[:,None]*np.roll(basis,1,axis=1))/np.sqrt(2)
    d=np.abs(np.linalg.det(rays[J]))**2
    L,sv,R=np.linalg.svd(rays[J])
    U=L@R
    g=J//3
    cyclic=np.array([len(set(h))==3 for h in g])
    double=np.array([len(set(h))==2 for h in g])
    assert cyclic.sum()==27 and double.sum()==54
    assert np.max(abs(d[double]-.375))<1.e-12
    np.testing.assert_allclose(np.sum(P(rays),axis=0),3*I,atol=1.e-12)
    z0=np.angle(-np.exp(-3j*t)*omega**(-np.arange(3)))/3
    x=(2/3)*(1+np.cos(3*z0))
    sigma=np.sin(4.5*t)**2
    Vp=V+(3/2000)*sigma
    mu=(9/500)*sigma
    G=np.sum(x*x*np.exp(1j*z0))/2
    factor=(4.5*Vp-(1-mu)*G)/(4.5*V-C)
    assert abs(factor)<=1+1.e-12
    for power in [1,1.3184474046985,1.5,2,2.1]:
        weights=d**power;weights/=weights.sum()
        p=np.bincount(J.ravel(),weights=weights.repeat(3))
        np.testing.assert_allclose(p,1/3,atol=1.e-12)
        agg=np.zeros((9,3,3),complex)
        np.add.at(agg,J.ravel(),(weights[:,None,None,None]*P(U)).reshape(-1,3,3))
        perp=np.stack([np.roll(basis,-1,axis=1),rays*np.where(basis==1,1,-1)],axis=-1)
        K=perp.conj().transpose(0,2,1)@(3*agg)@perp
        b=1/9-alpha
        S=sum(x**power)
        H=sum(x**power*(alpha-(4/9)*(1-np.cos(z0))))
        target=np.diag([alpha+b*(S-2)/(6+S),alpha+(2*b-H)/(6+S)])
        np.testing.assert_allclose(K,np.tile(target,(9,1,1)),atol=1.e-12)
        if power==1.5:assert np.max(np.linalg.eigvalsh(K))<=alpha-.00039*sigma+1.e-12
    # Construct and sum actual projectors. All three labels on a sampled
    # triple have one basis column per trial. No compression is taken here.
    agg=np.zeros((9,3,3),complex)
    for k,j in enumerate(J):
        if not cyclic[k] and not double[k]:continue
        def add(m,W):
            assert m>=-1.e-12
            np.testing.assert_allclose(W@W.conj().T,I,atol=1.e-12)
            agg[j]+=m*d[k]**2/(d@d)*P(W)
        if cyclic[k]:
            add(1-mu,U[k])
            add(mu/2,I)
            add(mu/2,np.roll(I,1,axis=1))
        else:
            for sign in [1,-1]:
                phi=sign*factor/abs(factor)
                ratios=np.array([phi if i in g[k] else phi**-2 for i in range(3)])
                D=np.array([1,ratios[0],ratios[0]*ratios[1]])
                add((1+sign*abs(factor))/2,U[k]*D[None,:])
    return np.max(abs(agg-(Vp*P(rays)+(1-Vp)*I/3)/3))
if __name__=="__main__":
    ts=np.linspace(-2*np.pi/3,2*np.pi/3,73)
    residual=max(test(t) for t in ts)
    print("phases",len(ts),"full matrix residual",residual)
    assert residual<1.e-12
