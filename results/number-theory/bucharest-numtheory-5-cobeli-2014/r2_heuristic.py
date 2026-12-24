# r2_heuristic.py : heuristic leading constant (NOT a proof).  If the gap after a/Q is ~ 3tQ/pi^2
# (t = distance to the next unit mod Q), then N(D) ~ kappa D with kappa = (pi^4/9) sum_t u_t/t^2,
# u_t = mean over Q of #{a: next unit after a is a+t}/Q, and C(r) ~ (kappa/6) r^3.
# Replay: python -I r2_heuristic.py X
import sys, numpy as np
from math import pi
X=int(sys.argv[1]); acc={}
for Q in range(2,X+1):
    a=np.arange(1,Q+1); u=a[np.gcd(a,Q)==1]
    t=np.diff(np.concatenate([u,[u[0]+Q]]))
    for v,c in zip(*np.unique(t,return_counts=True)): acc[int(v)]=acc.get(int(v),0)+int(c)
norm=X*X/2
S=sum(c/norm/t**2 for t,c in acc.items())
print('u_1=%.4f u_2=%.4f'%(acc[1]/norm,acc.get(2,0)/norm),'kappa_heur=%.4f c_heur=%.4f'%(pi**4/9*S,pi**4/9*S/6))
