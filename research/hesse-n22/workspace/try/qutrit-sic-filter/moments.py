"""NumPy cross-check on distorted frames and unrelated optimal filters."""
import numpy as np
from itertools import combinations
from pathlib import Path
rng=np.random.default_rng(2026121494);I=np.eye(3);w=np.exp(2j*np.pi/3)
def mat(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
def freeze():
    t=rng.uniform(0,np.pi/9)
    X=np.array([np.roll(np.array([0,1,-np.exp(1j*t)*w**a])/np.sqrt(2),k)
        for k in range(3) for a in range(3)])@np.linalg.qr(mat(3,3))[0]
    D=mat(9,3)
    def frame(s):
        U,_,V=np.linalg.svd(X+s*D,full_matrices=False)
        B=U@V
        p=(abs(B)**2).sum(1)/3
        F=B/np.sqrt(3*p[:,None])
        v=p@abs(F@F.conj().T)**4@p-1/6
        return F,p,v
    lo=0;hi=.2; target=rng.random()**.5*1.e-4
    for _ in range(20):
        s=(lo+hi)/2
        if frame(s)[2]>target:hi=s
        else:lo=s
    return frame(lo)
mesh={}
for line in Path(__file__).with_name('mesh64.txt').read_text().splitlines():
    i,j,*nums=map(int,line.split())
    mesh[i,j]=np.array(nums)/1.e11
xs=np.array([min(4*i*i/64**2,i/64) for i in range(65)])
def calc(F,p,nu,t,r):
    i=xs.searchsorted(t)-1;j=int(64*r)
    l=(t-xs[i])/(xs[i+1]-xs[i]);m=64*r-j
    b=sum(x*y*mesh[i+h,j+k] for h,x in enumerate([1-l,l]) for k,y in enumerate([1-m,m]))
    s=np.array([1,t,t*r]);s/=s.sum()
    R=b.sum()/(1+t+t*r)
    H=np.array([t*r,r,1]);H/=H.sum()
    beta=(1-R)/(1-s@s);n=H@H
    J=np.asarray(list(combinations(range(9),3)))
    U=F[J];D=abs(np.linalg.det(U))**2
    P=27*np.prod(p[J],axis=1)*D
    W=abs(F)**2
    S=U.transpose(0,2,1)@U.conj()
    L=(W@s)[J].sum(1);B=((1-W@H)/2-beta*(W@s))[J].sum(1)
    A=(abs(np.cross(U,np.roll(U,1,axis=1)))**2@(H*H)).sum(1)
    E=(1-n)*np.sqrt(R*L*D)+A-B*B
    score=np.linalg.svd(U*s,compute_uv=False).sum(1)**2/L
    bad=(score<R-1.e-8)&(E>=0)
    assert not bad.any() and score.max()>R-1.e-9
    # Conditional square-volume identity by compression to each perpendicular plane.
    er=max(abs(P.sum()-1),np.max(abs((S*P[:,None,None]).sum(0)-I)))
    for l in range(9):
        V=np.linalg.svd(F[l].conj()[None,:],full_matrices=True)[2][1:].conj().T
        X=F@V.conj();L0=np.stack([X[:,0]**2,np.sqrt(2)*X[:,0]*X[:,1],X[:,1]**2],axis=1)
        M=(L0.T*p)@L0.conj()
        G=M-I/6
        Z=G[::-1,::-1].conj().copy();Z[:,1]*=-1;Z[1]*=-1
        z=.375+1.5*np.trace(G).real+4.5*np.trace(G@Z).real
        keep=(J==l).any(1)
        er=max(er,abs(P[keep]@D[keep]/(3*p[l])-z))
    mu=(P*np.sqrt(D))@np.sqrt(L)
    V=(P@(L-1)**2)
    assert mu>=.5986549-.5*(3*np.sqrt(1/12+.00822)*np.sqrt(s@s-1/3))*.014-.155*V-1.e-9
    return er,nu,max(score)-R,mu
if __name__=='__main__':
    data=[]
    for j in range(500):
        t=rng.uniform(.0001,.999999) if j%4 else rng.uniform(.000001,.005)
        r=rng.uniform(.0868,.999999)
        data.append(calc(*freeze(),t,r))
    er,nu,gap,mu=np.array(data).T
    print(len(data),'filters, defect range',nu.min(),nu.max())
    print('max moment error',er.max(),'min score margin',gap.min(),'min tilted height',mu.min())
    assert er.max()<1.e-10
    print('PASS')
