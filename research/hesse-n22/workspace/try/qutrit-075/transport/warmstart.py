from fractions import Fraction as F
import json
from pathlib import Path
from itertools import product
import numpy as np

def initial(P,S,nodes,ml,mh):
    root=Path(__file__).resolve().parent/'verified'
    options=[]
    for f in [*root.glob('*.json'),*(root.parent/'slope_verified').glob('*.json')]:
        d=json.loads(f.read_text());a=float(F(d['ml']));b=float(F(d['mh']))
        options.append((abs(a-ml)+abs(b-mh),-float(F(d['v'])),f.name,d))
    d=min(options)[3]
    X=np.array([float(F(x)) for x in d['P']]);Y=np.array([float(F(x)) for x in d['S']])
    table={tuple(k):np.array(r)/d['scale'] for k,r in zip(d['nodes'],d['values'])}
    def lookup(i,j):
        if (i,j) in table:return table[i,j]
        return table[min(table,key=lambda u:(u[0]-i)**2+(u[1]-j)**2)]
    rows=[]
    for i,j in nodes:
        p,s=P[i],S[j]
        k=max(0,min(len(X)-2,np.searchsorted(X,p)-1));l=max(0,min(len(Y)-2,np.searchsorted(Y,s)-1))
        q=np.clip((p-X[k])/(X[k+1]-X[k]),0,1);t=np.clip((s-Y[l])/(Y[l+1]-Y[l]),0,1)
        weights=[(1-q)*(1-t),(1-q)*t,q*(1-t),q*t]
        rows.extend(sum(z*lookup(k+a,l+b) for z,(a,b) in zip(weights,product(range(2),repeat=2))))
    mu,nu,h=[float(F(k)) for k in d['multipliers']]
    return np.r_[rows,h,mu,nu,0.]
