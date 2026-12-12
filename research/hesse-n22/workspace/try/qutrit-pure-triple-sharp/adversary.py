"""Search for min over pure cost sets with a hull state of purity 1/2 of max score."""
from itertools import combinations
import numpy as np
from scipy.optimize import minimize
import sys
n,it=map(int,sys.argv[1:3])
rng=np.random.default_rng(763)
T=np.array(list(combinations(range(n),3)))
i,j,k=T.T
c=2*(np.sqrt(2)-1)
def unpack(y):
    P=y[:6*n].reshape((n,3,2)).view(complex).reshape(n,3)
    p=y[6*n:-1]
    return P,p,y[-1]
def eq(y):
    P,p,t=unpack(y)
    X=abs(P@P.conj().T)**2
    return np.r_[X.diagonal()-1,X@p-.5,p.sum()-1]
def inequality(y):
    P,p,t=unpack(y)
    X=abs(P@P.conj().T)**2
    det=abs(np.linalg.det(P[T]))
    return t-(3-X[i,j]-X[i,k]-X[j,k]+c*det)
def trial(h):
    A=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
    if h%3==0:
        A[:,2]*=.06
    if h%3==1:
        A[:,0]=2
    A/=np.linalg.norm(A,axis=1,keepdims=True)
    y=np.r_[A.view(float).ravel(),np.ones(n)/n,3.]
    b=minimize(lambda y:y[-1],y,method='SLSQP',constraints=[dict(type='eq',fun=eq),dict(type='ineq',fun=inequality)],
              bounds=[(None,None)]*(6*n)+[(.0001,1)]*n+[(0,5)],options=dict(ftol=5.e-9,maxiter=180))
    P,p,t=unpack(b.x)
    D=max(abs(eq(b.x)).max(),-inequality(b.x).min())
    return t+D,p,np.linalg.eigvalsh(P.conj().T@(P*p[:,None])),D,P
best=10
for h in range(it):
    t,p,s,D,P=trial(h)
    if t<best:np.savez("n%d.npz"%n,P=P,p=p);best=t
    print(h,t,np.round(s,5),np.round(p,4),'error',round(D,8),flush=True)
