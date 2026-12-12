"""Floating search for large angular derivatives, never used for proof."""
import numpy as np
from gain import WL
from scipy.optimize import differential_evolution
def f(y):
    a,b,c,g=y
    x=np.cos(a)**2;u=np.cos(b)**2;z=abs(np.cos(a)*np.cos(b)+np.sin(a)*np.sin(b)*np.cos(c)*np.exp(1j*g))**2
    d=np.prod(np.sin([a,b,c]))**2
    return x,u,z,d
def compile(w):
    return eval("lambda x,y,z,d:"+"+".join(f"{float(t)}*x**{i}*y**{j}*z**{k}*d**{l}" for (i,j,k,l),t in w.items()))
F0=compile(WL);L,M,K=map(lambda i:compile(WL.grad(i)),[1,2,3])
def slope(p):
    x,y,z,d=f(p);s,t,u=L(x,y,z,d),M(x,y,z,d),K(x,y,z,d)
    n=s*s*y+t*t*z+s*t*(d+x+y+z-1)+u*u*(1-x)*d-(s*y+t*z+u*d)**2
    return -n
for method in [slope,lambda p:slope(p)+max(0,-F0(*f(p)))*1e3,lambda p:slope(p)+1e3*max(0.,max(f(p)[:3])-.476)]:
    r=differential_evolution(method,[(0,np.pi/2)]*3+[(0,np.pi)],tol=1e-6,maxiter=80,popsize=7,seed=672)
    print(np.sqrt(-4*r.fun),f(r.x),F0(*f(r.x)))
