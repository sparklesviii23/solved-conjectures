"""Numerical proposals for exact Hesse single-ray replacements."""
import json, sys, gzip
from pathlib import Path
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent.parent/'variational'))
from landscape import setup, np
from math import sqrt
DEN=10**9
def frame(v):
    omega=(-1+1j*sqrt(3))/2
    rays=np.array([np.roll([0,1,-omega**j],i) for i in range(3) for j in range(3)])/sqrt(2)
    r=np.array([x+1j*sqrt(3)*y for x,y in v]); r=r/np.linalg.norm(r)
    b=(4*abs(rays.conj()@r)**2-1)/3
    a=1/(3*b.max())
    c=np.maximum(0,1/3-a*b);keep=np.where(c>1e-10)[0].tolist()
    f=np.vstack([np.sqrt(c[keep])[:,None]*rays[keep],sqrt(a)*r])
    return f,keep
def matrix(m):
    return np.stack((np.rint(m.real*DEN),np.rint(m.imag*DEN/sqrt(3))),axis=-1).astype(int).tolist()
def main(cases=None,filename="mixtures.json.gz"):
    if cases is None: cases=[[(1,0),(2,1),(3,0)],[(1,1),(3,0),(-2,0)],[(0,0),(1,0),(1,0)],[(1,0),(4,0),(-4,0)],[(0,0),(3,0),(-3,1)]]
    data=[]; models={}
    for r in cases:
        f,keep=frame(r)
        if len(f) not in models:models[len(f)]=setup(len(f),False,True)
        w,W,atoms=models[len(f)](f)
        print(r,keep,w,flush=True)
        data.append(dict(ray=r,kept=keep,nominal=round(w*DEN),atoms=[[ids,round(m*DEN),[matrix(x) for x in aa]] for ids,m,aa in atoms if m>1e-8]))
        (base/filename).write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':main()
