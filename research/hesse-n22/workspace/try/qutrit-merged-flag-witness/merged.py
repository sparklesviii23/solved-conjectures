"""True projective simulation of a threefold planar family with a merged flag. Floating only."""
import numpy as np
from itertools import combinations_with_replacement
import cvxpy as cp
def model():
    v=cp.Variable()
    N=4
    trip=list(combinations_with_replacement(range(N),3))
    W=cp.Variable(len(trip),nonneg=True)
    b=cp.Variable((3*len(trip),4))
    t=cp.Parameter(N)
    m=cp.Parameter((N,4))
    u=cp.Parameter((N,4))
    H=np.eye(N)[np.ravel(trip)].T
    G=np.kron(np.eye(len(trip)),np.ones((1,3)))
    A=np.bincount(np.ravel(trip))
    cons=[cp.SOC(b[:,0],b[:,1:],axis=1), b[:,0]<=G.T@W,G@b[:,0]==2*W,G@b[:,1:]==0,H@G.T@W==t,H@b==u+v*m]
    p=cp.Problem(cp.Maximize(v),cons)
    def solve(s):
        x=1/s
        tm=np.array([3-s]+[s/3]*3)
        vec=np.array([[2-s,0,0,s-2]]+[[s/3,s/3*2*np.sqrt(x*(1-x))*np.cos(k*2*np.pi/3),
                   s/3*2*np.sqrt(x*(1-x))*np.sin(k*2*np.pi/3),s/3*(2*x-1)] for k in range(3)])
        blank=tm[:,None]*np.array([[2/3,0,0,0]])
        t.value=tm;m.value=vec-blank;u.value=blank
        return p.solve(solver="CLARABEL",tol_gap_abs=1.e-10,tol_gap_rel=1.e-10,tol_feas=1.e-10)
    return solve
if __name__=="__main__":
    from scipy.optimize import minimize_scalar
    f=model()
    for s in np.linspace(1.05,2,20):print(float(s),f(s))
    print(minimize_scalar(f,bounds=(1.1,1.98),method="bounded"))
