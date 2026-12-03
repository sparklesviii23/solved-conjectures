"""Diagnostic for a fixed-angle subfamily: all pair orientations, shifts and radii."""
import os
for k in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[k]='1'
import numpy as np
from scipy.optimize import minimize
from itertools import combinations_with_replacement
import json
from pathlib import Path
ids=np.array(list(combinations_with_replacement(range(4),2)));i,j=ids.T
q=(1-.79313)/3;k=np.sqrt(1-2*q)
def sphere(y):
    # Contact directions determined by three vectors; fourth closes weighted chain.
    u=y[:12].reshape(4,3);u=u-u.mean(0)
    n=u/np.maximum(np.linalg.norm(u,axis=1)[:,None],1e-14)
    r=y[12:16];r=r/r.sum();d=n*r[:,None]+y[16:19]
    p=d[i]+d[j];l=d[i]-d[j]
    val=q*q*(p*p).sum(1)+k*k*(l*l).sum(1)+2*q*k*np.linalg.norm(np.cross(p,l),axis=1)
    return np.sqrt(val)/(r[i]+r[j]),n,r,np.linalg.norm(u,axis=1),d
if __name__=='__main__':
    rng=np.random.default_rng(619)
    bounds=[(-1.5,1.5)]*12+[(.001,1)]*4+[(-1,1)]*3+[(0,2)]
    best=2
    for it in range(36):
        z=rng.normal(size=12);x=np.r_[z,rng.uniform(.2,1,4),rng.normal(0,.09,3),1.]
        res=minimize(lambda y:y[-1],x,method='SLSQP',bounds=bounds,constraints=[dict(type='ineq',fun=lambda y:y[-1]-sphere(y)[0])],options={'ftol':1e-10,'maxiter':160})
        val,n,r,m,d=sphere(res.x)
        if val.max()<best:
            best=val.max();Path(__file__).with_name('pair_scout.json').write_text(json.dumps(dict(value=best,n=n.tolist(),r=r.tolist(),p=(m/m.sum()).tolist(),d=d.tolist())))
            print(it,best,flush=True)
