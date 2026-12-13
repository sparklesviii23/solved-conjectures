import numpy as np
import clarabel as cl
import scipy.sparse as sp
from itertools import product
def settings():
    s=cl.DefaultSettings();s.verbose=False
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=1.e-10
    return s
def circle(p):
    p=np.asarray(p,dtype=float)
    a,b,c=p; assert abs(a+b+c-1)<1.e-10 and max(p)<.5
    x=(c*c-a*a-b*b)/(2*a*b)
    y=b*(x+1j*np.sqrt(max(0,1-x*x)))
    return np.array([a,y,-a-y])
def solve(p,t,pr=False,full=False):
    # t = a/b, pair endpoints at angles +/- phi
    y=circle(p)
    w=1-2*np.roll(np.array(p),-2)
    h=np.eye(19);k=h[-1]
    M=np.zeros((3,19),complex);blocks=[];rhs=[];cones=[]
    for i in range(3):
        l=i*6
        blocks.append(h[l:l+3]);blocks.append(h[l+3:l+6])
        rhs.extend([0.]*6)
        cones.extend([cl.SecondOrderConeT(3)]*2)
        A=h[l+1]+1j*h[l+2];B=h[l+4]+1j*h[l+5]
        M[i]+=(t-1j)*A+(t+1j)*B
        M[(i+1)%3]+=(t+1j)*A+(t-1j)*B
        blocks.append(h[[l]]+h[[l+3]])
        rhs.append(w[i]);cones.append(cl.NonnegativeConeT(1))
        blocks[-1]=-blocks[-1]
    M-=2*y[:,None]*k
    blocks.extend([M.real,M.imag])
    cones.append(cl.ZeroConeT(6));rhs.extend([0.]*6)
    r=cl.DefaultSolver(sp.csc_matrix((19,19)),-k,-sp.csc_matrix(np.vstack(blocks)),np.array(rhs),cones,settings()).solve()
    if pr:
        print("p",p,"t",t,"factor",r.x[-1],"ratio",r.x[-1]/((t+np.sqrt(3))/2),r.status)
        if full:
            print("weights",w,"couplings",np.round(np.array(r.x[:-1]).reshape(3,6),6))
            print("dual",np.array(r.z[-6:]).reshape(2,3))
    return r.x[-1]/((t+np.sqrt(3))/2)
if __name__=="__main__":
    for t in (0.,.025495,.1,.2,.3,.4,.5,.577):
        for a in (.333334,.335,.34,.36,.38,.4,.42,.46,.49,.499):
            p=[a,(1-a)/2,(1-a)/2];solve(p,t,True)
        p=[.38,.33,.29];solve(p,t,True)
    solve([.36,.32,.32],.025495,True,True)
