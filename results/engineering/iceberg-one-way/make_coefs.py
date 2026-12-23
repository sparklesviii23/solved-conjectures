"""Turns the floating-point optima (search/miss_*.npz) into short decimal coefficients, coefs.json.
v = sum c[n,m] * s^m * (d/dz)^m P_n(z) * cos(m phi),  z=cos(theta), s=sin(theta).  Coefficients are exact decimals."""
import json,sys,numpy as np
from scipy.special import lpmv
src=sys.argv[1]; out={}
for name,bad in (('general',0),('no4',4),('no5',5),('no6',6),('no7',7)):
    d=np.load(f'{src}/miss_{bad}.npz'); L=[]
    for (n,m),c in zip(d['nm'].tolist(),d['c']):
        k=1/np.abs(lpmv(m,n,np.linspace(-1,1,4001))).max()
        if abs(c)<2e-4: continue
        L.append([n,m,'%.3e'%(c*k)])
    out[name]=L
json.dump(out,open('coefs.json','w'),indent=0); print({k:len(v) for k,v in out.items()})
