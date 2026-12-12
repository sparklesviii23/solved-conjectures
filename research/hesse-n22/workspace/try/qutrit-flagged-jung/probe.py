"""Minimize the tilted Jung pair ratio in symmetric and arbitrary tetrahedra."""
import numpy as np
from scipy.optimize import minimize
a=1/np.sqrt(3)
k=3+a;h=np.sqrt(2/3)
q=float(min(np.roots([k*k,4/3-2*k,1/3])))
p=np.sqrt(1-2*q)
v=1-3*q
pairs=np.triu_indices(4,1)
def fs(n,r,t):
    X=n*r[:,None]+t
    i,j=pairs
    D=np.linalg.norm(X[i]-X[j],axis=1)
    S=np.linalg.norm(X[i]+X[j],axis=1)
    H=np.linalg.norm(np.cross(X[i],X[j]),axis=1)
    return np.sqrt(p*p*D*D+q*q*S*S+4*p*q*H)/(r[i]+r[j])
def star(c,w,t):
    u=np.arange(3)*2*np.pi/3
    d=np.sqrt(1-c*c)
    n=np.vstack([[0,0,1.],np.stack([d*np.cos(u),d*np.sin(u),np.full(3,-c)],axis=1)])
    return fs(n,np.r_[w,1,1,1],np.array([0,0,t]))
def one(c):
    def fun(t):return t[2]-star(c,*t[:2])
    return minimize(lambda t:t[2],[1,0,v],method='SLSQP',constraints=[dict(type='ineq',fun=fun)],
         bounds=[(.05,10),(-5,5),(0,1)],options={'ftol':1.e-13,'maxiter':300})
if __name__=='__main__':
    print(q,p,v,p*h+q*a)
    for c in np.array([.15,.2,.26,.29,.31,.32,.33,1/3,.34,.35,.37,.4,.45,.5,.55]):
        z=one(c)
        print(c,z.success,*z.x,z.x[2]-v)
