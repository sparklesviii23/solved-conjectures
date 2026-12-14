import numpy as np
from scipy.optimize import linprog
from itertools import combinations_with_replacement
x=np.array(list(combinations_with_replacement(np.linspace(.106,1,65),3)))
s=x.sum(1);d=3-s
r=2*np.sqrt(x.prod(1));D=np.minimum(1-s+r,((s-.9906)/.812)**2)
q=1+x-s[:,None]/3; L=1-((q-1)**2).sum(1)/7; K=2.0094+.04*((q-1)**2).sum(1); d2=(np.roll(q,1,1)*np.roll(q,2,1)*(1-x)).sum(1); D=np.minimum(D,((K-d2)/.812)**2/L/q.prod(1))
ok=(s>=.9906)&(K>=d2)&(D>=0)
x=x[ok];D=D[ok];d=d[ok];s=s[ok]
D=np.r_[D,np.zeros_like(D)];d=np.tile(d,2);x=np.tile(x,(2,1));s=np.tile(s,2)
for k in [4]:
 F=[np.ones(len(d)),d]+[np.sum((s[:,None]-x-1)*x**j,axis=1) for j in range(1,k+1)]
 B=[1,1.5]+[0]*k
 res=linprog(-D,A_ub=[D*(1.74074-d),.326-(x*x).mean(1)],b_ub=[0,0],A_eq=F,b_eq=B,method="highs-ipm")
 print(k,-res.fun/6)
 print(res.eqlin.marginals,res.ineqlin.marginals)
