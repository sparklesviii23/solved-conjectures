"""Cyclic five-points with an additional pure label. Numerical check."""
import sys
import numpy as np
import cvxpy as cp
from itertools import combinations_with_replacement
def opt(V,r,f=0.5,full=False,phase=2):
    # first label is pure Z. remaining rows of frame include characters 1,phase
    alpha=(1-V)/3
    I=np.eye(3)
    v=np.sqrt([1,r*f,r*(1-f)])/np.sqrt(1+r)
    w=np.exp(2j*np.pi/5)
    b=np.eye(3)[:,1:];b[0,:]=-v[1:]/v[0]
    A=cp.Variable((2,2),hermitian=True)
    U=[np.diag([1,w**j,w**(j*phase)]) for j in range(5)]
    Y=[np.diag([1.,0,0])]+[m@b@A@b.conj().T@m.conj().T for m in U]
    S=[1]+[cp.real(cp.trace(b@A@b.T))]*5
    gap=cp.Variable()
    c=[A>>0]
    T=[(0,0,0),(0,0,1),(0,1,1),(0,1,2),(0,1,3),(1,1,1),(1,1,2),(1,1,3),(1,1,4),(1,1,5)]
    if full:T += [(1,2,3),(1,2,4)]
    for J in T:
        X=cp.Variable((3,3),hermitian=True)
        a=cp.Variable(3)
        c.extend([Y[i]-X-(alpha*S[i]+a[j])*I>>0 for j,i in enumerate(J)])
        c.append(cp.real(cp.trace(X))+cp.sum(a)>=gap)
    p=cp.Problem(cp.Maximize(gap),c)
    h=p.solve(solver='CLARABEL')
    return h,b@A.value@b.T
if __name__=="__main__":
    v=.79313
    for s in [1.57,1.7,1.8,1.9,2,2.1,2.2,2.3,2.4,2.5,2.6,2.7,2.8,2.9,3]:
        m=[]
        for f in [0.5, min(1.,1/(s-1))]:
            for phase in [2,-2,-1]:
                h,A=opt(v,s-1,f,phase=phase)
                m.append((h,f,phase,np.round(np.trace(A).real,6)))
        h,f,phase,t=max(m)
        gain,_=opt(v,s-1,f,True,phase)
        print(s,'pairs',round(h,8),'full',round(gain,8),'parameters',f,phase,t,flush=True)
