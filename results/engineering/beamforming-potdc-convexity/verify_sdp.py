"""Independent floating-point check: run the source's Algorithm 1 with a general SDP solver (cvxpy + Clarabel).
array_case.npz is draw 266 (counted from 0) of survey.cases("array", 2, 300); it is not part of the survey table."""
import numpy as np, cvxpy as cp, sys
from global_solve import Curve
def potdc(A, G, eta, t1, t2, a, iters=400):
    n=len(A); sc=np.trace(A).real/n; W=cp.Variable((n,n),hermitian=True); al=cp.Variable(); r=cp.Parameter(pos=True); ir=cp.Parameter(pos=True)
    p=cp.Problem(cp.Minimize(cp.real(cp.trace(A@W))/sc),[cp.real(cp.trace(G@W))==al,eta**2*cp.real(cp.trace(W))+r-1+al*(ir-1)<=0,W>>0,al>=t1,al<=t2])
    for i in range(iters):
        r.value=a**.5; ir.value=a**-.5; p.solve(solver=cp.CLARABEL); b=float(al.value)
        if abs(b-a)<1e-8*a: break
        a=b
    return a,p.value*sc,i+1
D=np.diag; z=np.load('array_case.npz')
P={'two':(D([.5,5.]),D([1.,4.]),.5),'full':(np.array([[.5,.01],[.01,5]]),D([1.,4.]),.5),'end':(D([1,25/16/99**2]),D([4,(100/99)**2]),1.),'three':(D([1,4/121,2/529]),D([4,144/121,576/529]),1.),'array':(z['A'],z['G'],float(z['eta']))}
for name in (sys.argv[1:] or P):
    A,G,e=P[name]; c=Curve(A,G,e); v,ao,low,_=c.solve(1e-7); t1=c.t1; t2=c.t2
    print(f'{name}: theta1={t1:.4f} theta2={t2:.4f}; lower bound {low:.6f}, best feasible value {v:.6f} at alpha={ao:.4f}')
    starts={'end':[(t1+t2)/2],'two':[1.8,2.0,2.5,2.6,3.,4.2],'full':[1.9,2.4,2.9,3.5],'three':[5.,20.,(t1+t2)/2,220.],'array':[t1+.1*(t2-t1),(t1+t2)/2,t1+.9*(t2-t1)]}[name]
    for a in starts:
        b,val,n=potdc(A,G,e,t1,t2,a); print(f'   start {a:9.4f} -> alpha {b:9.4f}, value {val:.6f}, ratio {val/v:.5f}, {n} steps')
