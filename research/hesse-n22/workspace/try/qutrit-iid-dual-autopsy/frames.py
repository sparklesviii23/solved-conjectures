from autopsy import get
from volume import stress,probs
from game import game,alpha
from hunt import pack,polar
from scipy.optimize import least_squares
from itertools import product
import numpy as np
import sys
def moments(w,x,D,s,eq):
    # symmetrized LP row law and price-corrected law
    cx=x.mean(1);cxx=(x*x).mean(1)
    f=s*s
    E=lambda z:w@z
    M=lambda z:E((f*z).mean(1))/E(f.mean(1))
    return np.array([E(cx),E(cxx)-1/6,E(eq.mean(1)),E(D),E(D**2),M(x*x)-1/6,M(eq),M(D[:,None]**2)])
def design(n):
    T=np.array(list(product(range(n),repeat=3)))
    j=np.roll(T,1,1);k=np.roll(T,-1,1)
    E=(j==k).astype(float)
    def obs(z,extra=False):
        X,_=polar(z[:6*n]);u=(abs(X)**2).sum(1)
        r=X/np.sqrt(u[:,None]);s=np.exp(z[6*n:])
        B=r.conj()@r.T
        b=B[j,k];x=abs(b)**2
        D=1-x.sum(1)+2*b.prod(1).real
        cost=s[T]
        S=cost.sum(1)
        w=u[T].prod(1)*S**2
        y=moments(w/w.sum(),x,D,cost/S[:,None],E)
        if extra:return y,r,u,s
        return y
    return obs
def run():
    a,active,m,pi,x,d,s,delta,J,r,C=get()
    target=moments(m,x,d,s,J)
    print("target",target,flush=True)
    for n in range(6,10):
        obs=design(n)
        best=None
        for seed in range(3):
            rng=np.random.default_rng(9456+n+100*seed)
            z0=np.r_[rng.normal(size=6*n),.45*rng.normal(size=n)]
            def resid(z):
                y,r,u,s0=obs(z,True)
                return np.r_[y-target,.4*np.minimum(0,u-(.13174 if n==6 else .05)),.04*np.maximum(0,(np.log(s0)-np.log(s0.min()))-2.52)]
            res=least_squares(resid,z0,max_nfev=44,ftol=1.e-10,gtol=1.e-9)
            x1,r,u,s0=obs(res.x,True)
            if best is None or res.cost<best[0]:best=res.cost,x1,r,u,s0
        cost,y,r,u,s0=best
        z,T,er,ed=game(r,range(n),alpha)
        v,A,w,h=stress(r,u,probs(r,u,2))
        np.savez('frame'+str(n)+'.npz',r=r,u=u,s=s0,moments=y,target=target,game=z,volume=v)
        print(n,'max error',abs(y-target).max(),'moments',y,'weights',u,flush=True)
        print('  all assignments at Hesse',z[-1],'residuals',er,ed,'D2 visibility',v,flush=True)
if __name__=="__main__":run()
