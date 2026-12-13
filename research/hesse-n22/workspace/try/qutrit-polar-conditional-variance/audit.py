"""Direct floating-point audit against actual polar projectors."""
from reduce import co
from sample import T,a0,b0
import numpy as np
rng=np.random.default_rng(413)
def star(A):return A.conj().swapaxes(-2,-1)
def projector(r):return r[...,None]*r.conj()[...,None,:]
def trace(M):return np.trace(M,axis1=-2,axis2=-1).real
def tf(Q,Z):return Z-trace(Z)[...,None,None]*Q/2
def audit(V):
    V=V/np.linalg.norm(V,axis=1,keepdims=True)
    u,d,v=np.linalg.svd(V)
    polar=u@v
    U=d.sum(1)**2;D=d.prod(1)**2;w=np.sqrt(D/U)
    score=0;over=[]
    for i in range(3):
        x,y,z=np.roll(V,i,axis=2).transpose(2,0,1)
        P=projector(x);Q=np.eye(3)-P
        B=Q@(projector(y)+projector(z))@Q
        C=Q@projector(y)@P@projector(z)@Q
        C=C+star(C)
        R=projector(np.roll(polar,i,axis=2)[:,:,0])
        compressed=Q@R@Q
        H=tf(Q,D[:,None,None]*compressed-a0*C-(a0/4-b0)*B)
        price=D*(trace(compressed)-(1-T/9))
        score+=(2*trace(H@H)+price**2)/3
        over.append(trace(projector(y)@projector(z)))
    X=np.stack(over)
    t=X-X.mean(0)
    var=(t*t).mean(0);skew=t.prod(0)
    a,b,c,g=co(U,w)
    calc=a+b*var+c*skew+g*var**2
    err=abs(calc-score)
    s=X.sum(0)-.75
    rem=D*(U-T)-T*(T-6)/(3*(T-2))*(D-3/8)+s/(T-2)+s*s/25
    slack=.023*((X-.25)**2).sum(0)+.18*rem-score
    print(len(V),'max error',err.max(),'min slack',slack.min())
    assert err.max()<1.e-10 and slack.min()>-1.e-10
for t in (0,1.e-6,.2,1.):
    N=10000
    V=rng.normal(size=(N,3,3))+1j*t*rng.normal(size=(N,3,3))
    audit(V)
    V[:,2]*=1.e-5
    audit(V)
