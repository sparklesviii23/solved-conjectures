"""Generate a proposal for the independent exact replay."""
import gzip, json, sys
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
import numpy as np
from scipy.linalg import qr
from verify_joined import here, verify
sys.path.insert(0,str(here.parent/'qutrit-clock-84-test'/'search'))
from generate_sub_hesse import refine_rays, primal as g
from generate_rescue import simplex

def build():
    d=json.loads((here/'joined-0.json').read_text())
    def decode(key):
        a=np.array(d[key])
        return a[...,0]+1j*a[...,1]
    g.DENOM=10**16
    rays,den,R=refine_rays(decode('rays'))
    P=np.array([np.outer(x,x.conj()) for x in R])
    lib=g.clocks(P,0,False)
    for i,j in combinations(range(9),2):
        vals,B=np.linalg.eigh(P[i]-P[j])
        lib.append(dict(pair=[i,j],vectors=g.quantize(B.T[:2]),eigenvalues=np.rint(vals*g.DENOM).astype(np.int64).tolist(),
                        stability=min(np.diff(vals)),cols=[g.coords(np.outer(x,x.conj())) for x in B.T]))
    rows=[{k:v for k,v in a.items() if k not in ('stability','cols')} for a in lib]
    value,weights=g.fit(P,lib)
    eligible=[(i,j,q) for i,row in enumerate(lib) if row['stability']>.02 for j,q in enumerate(row['cols'])]
    _,_,piv=qr(np.array([q for i,j,q in eligible]).T,pivoting=True)
    reserve=[eligible[n][:2] for n in piv[:9]]
    inds=[i for i,row in enumerate(weights) if row[0]>1e-13 or any(b==i for b,j in reserve)]
    priors=simplex(weights[inds,0],g.DENOM)
    fit=dict(real=False,denom=g.DENOM,visibility=str(F(int(value*10**10),10**10)),reserve=[[inds.index(b),j] for b,j in reserve],
             clocks=[dict(rows[i], weight=p,responses=[simplex(np.maximum(row,0),g.DENOM) for row in weights[i,1:].reshape(3,9)]) for i,p in zip(inds,priors)])
    data=dict(denom=g.DENOM,rays=rays,rays_denom=den,center_radius='1e-25',library=rows,dual_cost=g.quantize(decode('dual_cost')),primal=fit)
    verify(data)
    (here/'joined-certificate.json.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__': build()
