"""Numerically propose row planes, then verify each full cell exactly."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'moments'),str(HERE.parents[1]/'qutrit-075/verify_qutrit_075.pyz')]
from weight_band import verify
from pairs import polynomials

def fit(n,v,delta):
    l,h=max(F(0),F(1,n)-delta),min(F(1,3),F(1,n)+delta)
    knots=[l+(h-l)*k/8 for k in range(9)]
    raw,same,bx,by,U,V=polynomials(v)
    x=np.linspace(0,1,501)
    X=np.tile(x,4);Y=np.tile(np.r_[0*x,1-x],2)
    W=np.repeat([float(l),float(h)],2*len(x))
    e=lambda p: np.polynomial.polynomial.polyval(X,np.array(p,dtype=float))
    matrix=np.c_[1+0*X,X,Y,W,-W]
    tab=[]
    for t_ in knots:
        t=float(t_)
        vector=[1-t,1/3-t,1/3,(1-t)**2/(n-1),-((float(l+h))*(1-t)-(n-1)*float(l*h))]
        sol=linprog(-np.array(vector),A_ub=matrix,b_ub=W*(e(U)+e(by)*Y)+t*(e(V)-e(bx)*Y),
                    bounds=[(-10,10)]*3+[(0,10)]*2,method='highs')
        if not sol.success:return
        if float(raw-v+3*v*same*t_*t_)-3*sol.fun<1e-6:return
        row=[F(round(z*10**9),10**9) for z in sol.x]
        row[0]-=F(1,10**6)
        tab.append(list(map(str,row)))
    d=dict(n=n,v=str(v),knots=list(map(str,knots)),planes=tab)
    try: verify(d)
    except AssertionError:return
    return d

if __name__=='__main__':
    data=[]
    for v in map(F,['.715','.725','.735','.75']):
        for n in range(4,10):
            low,high=0,120
            best=None
            while high-low>1:
                mid=(low+high)//2
                d=fit(n,v,F(mid,1000))
                if d is None:high=mid
                else:low,best=mid,d
            if best is not None:data.append(best)
    (HERE/'weights.json').write_text(json.dumps(data,indent=1)+'\n')
