import numpy as np
from scipy.optimize import linprog
from itertools import product
def bound(v):
    R=4/(1-v)-3;rows=[]
    for p in (1.,R):
        for k in (0,1,2,3):
            a=np.linspace(0,1,2001) if 0<k<3 else np.array([k/3])
            b=np.sqrt(1-a*a)
            M=p+R; N=p+1
            L=(M*(a*a+a*np.sqrt(k))+N*(b*b+b*np.sqrt(3-k)))/2
            q=a*a*R+b*b
            rows.append(np.column_stack([np.ones(len(a))*p,q,L]))
    A=np.vstack(rows)
    sol=linprog([1,1],A_ub=-A[:,:2],b_ub=-A[:,2])
    return v,sol.fun,sol.x,np.max(A[:,2]/A[:,:2].sum(1))
for v in (.6,.61,.62,.625,.63,.64,.65):print(bound(v))
