"""Fit supporting inequalities to the contact collision mass (proposal only)."""
from scipy.optimize import linprog
import numpy as np

def fit(v,lo,hi):
    alpha=(1-v)/3
    R=3/(1-v)-2
    p=np.linspace(0,1/3,601)
    p=np.unique(np.r_[np.linspace(0,1/3,2001),*((2-(1-v)/(v*z))/3-1e-13 for z in (lo,hi))])
    lower=np.maximum(lo,(1-v)/(v*(2-3*p)))
    upper=np.minimum.reduce([np.full_like(p,hi*R),(1+2*v)/(1-v+3*v*p),lo+(1-lo)/np.maximum(p,1e-15)])
    rows=[];bs=[]
    for distinguished in [True,False]:
        top=np.minimum(upper,hi) if distinguished else upper
        good=lower<=top
        x=np.tile(p[good],2);y=np.r_[lower[good],top[good]]
        # Global lambda,mu and independent count offsets for the one default and eight others.
        rows.append(np.c_[x*y,x,x*0+distinguished,x*0+int(not distinguished)])
        bs.append(x*x*y)
    res=linprog([-1,-1,-1,-8],A_ub=np.vstack(rows),b_ub=np.hstack(bs),bounds=[(None,None),(None,None),(None,0),(None,0)],method='highs',options={'threads':1})
    return -res.fun,res.x
if __name__=='__main__':
 import json
 from pathlib import Path
 results=[]
 for a,b in [(0.1873,.19),(.19,.193),(.193,.194),(.194,.195),(.195,.1953),(.1953,.1955)]:
    val,coeff=fit(.75,a,b)
    # Downward adjustment in both count terms absorbs the sampling error.
    coefficients=np.floor(coeff*10**8).astype(int)
    coefficients[2:]-=500
    coefficients[2]-=1500
    results.append([str(a),str(b),coefficients.tolist()])
    print(a,b,val,coeff)
 (Path(__file__).parent/'collision.json').write_text(json.dumps(results))
