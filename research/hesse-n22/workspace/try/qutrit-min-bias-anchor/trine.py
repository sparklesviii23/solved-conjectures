from marked import *
import numpy as np
from scipy.optimize import brentq
def family(a):
    x=1/(2-a)
    v=I[[2,1]]
    r=np.vstack([v,*[I[0]*np.sqrt(x)+np.exp(2j*np.pi*k/3)*np.sqrt(1-x)*I[2]for k in range(3)]])
    u=np.array([a,1.]+[(2-a)/3]*3)
    assert np.linalg.norm(r.T@(u[:,None]*r.conj())-I)<1.e-12
    return r,u
def val(a,d,verbose=False):
    r,u=family(a)
    v,g,A,Y=game(r,[0],d,grad=True)
    s=A.trace(axis1=-1,axis2=-2).real
    if verbose:
        print('anchor weight',a,'floor',d,'gap',v,'prices',s.round(6),'floors',(np.linalg.eigvalsh(A)[:,1]/s).round(6))
        print('diagonal',np.diagonal(A[:3],axis1=1,axis2=2).real.round(5))
        print('all triples gap',game(r,range(5),d,grad=True)[0])
    return v
if __name__=="__main__":
    for d in [.05,.08,.09,.1,.15,.2,.25,.3,.35,.4,.45,.5]:
        val(.001,d,True)
    for a in [0,.001,.01,.05,.1,.13,.15,.2,.3,.4]:
        x=np.linspace(0,.5,51)
        y=[val(a,d)for d in x]
        fun=lambda d:val(a,d)
        roots=[brentq(fun,t,w,xtol=1.e-7)for t,w,z,k in zip(x,x[1:],y,y[1:])if z*k<0]
        print('weight',a,'sign changes',roots,'peak',max(y),'at',x[np.argmax(y)],flush=True)
