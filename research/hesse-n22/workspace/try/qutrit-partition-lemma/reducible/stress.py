"""Seeded exploratory lower-envelope search of the exact reducible SOCP."""
import json
from pathlib import Path
import numpy as np
from plane import cone,sym

def gen(rng,old=None):
    b=rng.standard_normal((4,3)) if old is None else old[:4]+10**rng.uniform(-2,-0.2)*rng.standard_normal((4,3))
    b/=np.linalg.norm(b,axis=1)[:,None]
    s=-b.sum(axis=0)/2
    h=np.linalg.norm(s)
    if h>=1 or h<1e-10: return None
    transverse=rng.standard_normal(3) if old is None else old[4]-old[5]+rng.normal(0,.1,3)
    transverse-=s*(transverse@s)/h**2
    transverse*=np.sqrt(1-h**2)/np.linalg.norm(transverse)
    return np.vstack((b,s+transverse,s-transverse))

def run():
    rng=np.random.default_rng(89417)
    solve=cone(False)
    records=[]
    count=0
    for i in range(32):
        if i==0:
            n=sym(.368,np.pi/2)
        else:
            n=None
            while n is None: n=gen(rng)
        v=solve(n)
        for k in range(100):
            q=gen(rng,n)
            if q is None:continue
            vv=solve(q);count+=1
            if vv<v:n,v=q,vv
        records.append((v,n))
    v,n=min(records,key=lambda x:x[0])
    sample={'count':count+len(records),'lowest':v,'rays_bloch':n.tolist(),'alpha_half':solve(n,.5),'alpha_two':solve(n,2),'adaptive':cone(True)(n)}
    (Path(__file__).parent/'sample.json').write_text(json.dumps(sample))
    print(sample)
if __name__=='__main__':run()
