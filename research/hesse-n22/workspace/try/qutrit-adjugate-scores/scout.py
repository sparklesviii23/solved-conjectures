"""Numerical LP for a two-eigenvalue majorant."""
import numpy as np
from scipy.optimize import linprog
V=(1+4*np.cos(np.pi/9))/6
y=np.linspace(-1,1,101)[:,None]+np.zeros((1,61));x=y*y+(1-y*y)*np.linspace(0,1,61)
x=x.ravel();y=y.ravel()
M=np.stack([x,y,x*x,y*y,x*y,x*x*y,y**3,x**3,x*y**2],axis=0)
B=np.array([.5,0,1/3,.25,0,0,0,.25,.125])
def test(h,p=1/8,n=7,c=0):
    u=4*h*h;v=(1-h)**2
    a=(1-h)/(1+3*h); f=a*a+(1-a)**2/2; N=h*h+v/2
    R=V+(1-V)*f
    D=(1-N)**2*R*3/8
    G=2/27*(2-x-y)*(3*V*V-u*(1-x)-v*(1-y))**2
    X=M[:n];rhs=B[:n]-p
    if c: G-=c*(x+y-.5)**2
    sol=linprog(-G,A_ub=-X[2:],b_ub=-rhs[2:],A_eq=np.vstack([np.ones(len(x)),X[:2]]),b_eq=np.r_[1-p,rhs[:2]],method='highs')
    return D+sol.fun-(c*(.5-2.25*p) if c else 0),D,sol
if __name__=='__main__':
    for h in np.arange(0,.801,.025):
        val,D,sol=test(h)
        mask=sol.x>1e-4
        print(round(h,3),round(val,6),round(D,5),'E',np.round(M[2:5]@sol.x+.125,3),'support',np.round(np.stack([x,y])[:,mask],2).ravel()[:12])
