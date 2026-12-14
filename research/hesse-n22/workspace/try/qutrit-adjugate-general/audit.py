"""Numerical cross-check of the invariant identities on complex frames.
The exact inequalities are in Result.md and verify.py.
"""
import numpy as np
from itertools import product
from scipy.optimize import linprog
from numpy.linalg import eigvalsh
rng=np.random.default_rng(20261214)
I=np.eye(3)
def traceless():
    yield np.diag([1,-1,0])/np.sqrt(2)
    yield np.diag([1,1,-2])/np.sqrt(6)
    for i,j in [(0,1),(0,2),(1,2)]:
        for c in [1,1j]:
            t=np.zeros((3,3),complex);t[i,j]=c;t[j,i]=np.conj(c);yield t/np.sqrt(2)
def herm(a):return a.conj().swapaxes(-1,-2)
T=np.stack(list(traceless()))
def frame(s):
    f=s@s; b=s*s-f*s; b/=np.linalg.norm(b)
    W=np.cross(b,np.ones(3))/np.sqrt(3)
    lo=max(-1/(3*w) for w in W if w>1.e-12)
    hi=min(-1/(3*w) for w in W if w<-1.e-12)
    for _ in range(10):
        w=rng.uniform(lo,hi,80)
        U=np.exp(2j*np.pi*rng.random((80,3)))*np.sqrt((1/3+w[:,None]*W).clip(0))
        P=U[:,:,None]*U[:,None,:].conj()
        A=np.einsum('iab,kba->ki',P,T).real
        sol=linprog(rng.standard_normal(80),A_eq=np.vstack([np.ones(80),A]),b_eq=np.r_[1,np.zeros(8)],bounds=(0,None),method='highs')
        if sol.success:
            d=sol.x>1e-10
            return U[d],sol.x[d],W
    raise RuntimeError('frame generation failed')
err={}
def check(k,x,y):
    e=abs(np.array(x)-np.array(y)).max()
    err[k]=max(err.get(k,0),e)
    assert e<2.e-8,(k,e,x,y)
def tri(r):
    a=herm(r)
    return np.trace(a,axis1=-2,axis2=-1).real
def adj(A):
    return A@A-tri(A)[...,None,None]*A+((tri(A)**2-tri(A@A))/2)[...,None,None]*I
def test(s,U,p,W):
    n=len(p);P=U[:,:,None]*U[:,None,:].conj()
    check('tight',np.einsum('i,iab->ab',p,P),I/3)
    check('active',abs(U)**2@(s*s-(s@s)*s),0)
    A=np.einsum('iab,kba->ik',P,T).real
    C=(A.T*p)@A
    M=np.einsum('ia,ib->iab',U,U).reshape(n,9)
    M=(M.T*p)@M.conj()
    nu=np.trace(C@C)-1/18
    check('purity',np.trace(M@M),1/6+nu)
    sig=np.diag(s);f=s@s;size=(1-f)/2
    H=adj(sig)/size;n2=tri(H@H)
    k=abs(U)**2@W
    q=p@(k*k);w=W@np.diag(H)
    l=abs(U)**2@s
    check('lengths',l,1/3-w*k/2)
    check('det normalization',1-n2,2*np.prod(s)/size**2)
    idx=np.array(list(product(range(n),repeat=3)))
    S=P[idx].sum(1)
    D=np.linalg.det(S).real
    L=l[idx].sum(1)
    F=tri(H@H@adj(S))
    r=np.prod(p[idx],axis=1)
    law=D*r*4.5
    check('volume',law.sum(),1)
    W2=np.einsum('ab,aij,bjk->ik',(C-np.eye(8)/12)@(C-np.eye(8)/12),T,T)
    check('volume adjugate',np.einsum('i,ijk->jk',law,adj(S)),.75*I+4.5*(nu*I-2*W2))
    check('determinant square',law@D,4.5*(2*(np.trace(M@M@M)+1/27+np.trace(C@C@C))-1/18-nu))
    check('trace length',law@L,1)
    check('length variance',law@((L-1)**2),w*w*(3*q-9*np.linalg.norm(A.T@(p*k))**2)/4)
    B=sig@S@sig
    check('trace',tri(B),f*L)
    check('adjugate scaling',tri(adj(B)),size**2*F)
    for i in range(3):
        vec=np.einsum('j,kj->k',np.eye(3)[i],T.diagonal(axis1=1,axis2=2)).real*np.sqrt(1.5)
        c0=vec@C@vec
        assert c0<=q+1.e-9
        assert 2*W2[i,i].real-nu<=c0/18+1/432-(c0-1/12)**2/27+1.e-9
    x=np.sqrt(max(0,6*n2-2));y=6*q-1
    assert law@F>=max(.75*n2+(.5-x)*nu,(151-8*y+y*y)/216*n2)-1.e-9
    assert law@D>=931/2376-1.e-9
    v=1587/2000
    d=F+(1-n2)*np.sqrt((v+(1-v)*f)*L*D.clip(0))-v*v*L**2
    assert law@d>0
    return law@d
results=[]
for s in [[.5,.3,.2],[.4,.4,.2],[.5,.25,.25],[.5,.49999,.00001],[.999,.0009,.0001],[.33331,.33333,.33336],*rng.dirichlet([.7,.7,.7],size=180)]:
    s=np.array(s)
    results.append(test(s,*frame(s)))
for k,v in err.items():print(k,'max abs',v)
print('FLOAT diagnostics',len(results),'smallest determinant-weighted surplus',min(results))
negative=[]
for a,b in rng.uniform(.02,3,(70,2)):
    s=np.array([1+a+b,-a,-b])
    negative.append(test(s,*frame(s)))
print('FLOAT indefinite diagnostics',len(negative),'smallest determinant-weighted surplus',min(negative))
