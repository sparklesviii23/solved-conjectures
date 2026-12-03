"""Numerical plane proposals. Only verify_cell admits a certificate."""
from pathlib import Path
import sys,json
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here.parents[2]/'qutrit-075/verify_qutrit_075.pyz'),str(here.parents[2]/'qutrit-moment-profile/moments')]
from outlier import verify_cell
from pairs import polynomials
from itertools import product
def fit(l,r,eta):
    v=F(143,200);raw,same,bx,by,U,V=polynomials(v)
    ranges=[tuple(map(float,((1-r)/8-eta,(1-l)/8+eta))),tuple(map(float,(l,r)))]
    xs=np.linspace(0,1,101);x=np.tile(xs,2);y=np.r_[0*xs,1-xs]
    fx=lambda p:np.polynomial.polynomial.polyval(x,np.array(p,float))
    baseU,baseV=fx(U)+y*fx(by),fx(V)-y*fx(bx)
    planes=[]
    for pivot in range(2):
        matrix=[];rhs=[]
        for label in (range(2) if pivot==0 else [0]):
            for wi,wj in product(ranges[pivot],ranges[label]):
                matrix.extend(np.column_stack([x*0+(label==0),x*0+(label==1),x,y,x*0]))
                rhs.extend(wj*baseU+wi*baseV)
        for wi,t in product(ranges[pivot],ranges[1] if pivot==0 else [0]):
            matrix.append([wi+t-1,-t,wi-1/3,-1/3,1/3])
            rhs.append((float(raw)-float(v))/3+float(v*same)*wi**2)
        sol=linprog([0,0,0,0,-1],A_ub=matrix,b_ub=rhs,bounds=[(-10,10),(-10,10) if pivot==0 else (0,0),(-10,10),(-10,10),(-10,10)],options={'threads':1})
        assert sol.success
        q=[F(round(z*10**9),10**9) for z in sol.x[:4]]
        q[0]-=F(1,50000);q[1]-=F(1,50000);planes.append(list(map(str,q)))
    data=dict(range=[str(l),str(r),str(eta)],planes=planes)
    return data,verify_cell(data)
if __name__=='__main__':
    for eta in [F(1,1000),F(1,300)]:
        cert=[]
        for k in range(1,333):
            d,margin=fit(F(k,1000),F(k+1,1000),eta)
            if margin:cert.append(d)
        print('thickness',eta,'accepted',len(cert),flush=True)
        (here/('eta-'+str(eta.denominator)+'.json')).write_text(json.dumps(cert))
