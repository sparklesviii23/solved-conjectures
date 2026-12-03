"""Adversarial search along a stratum with exact zeros in the partition marginals."""
import numpy as np
import sys,json
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'search'))
from partition_sdp import PartitionSDP
def rays(x):
    def sph(t,p):
        return np.array([np.sin(t)*np.cos(p),np.sin(t)*np.sin(p),np.cos(t)])
    a,b=sph(*x[:2]),sph(*x[2:4])
    z=(.5+.5/(1+np.exp(-x[4])),0)
    z=(z[0],1.5-z[0])
    ns=[sph(*x[5+2*j:7+2*j]) for j in range(3)]
    want=-(sum(ns)+2*(1-z[0])*a+2*(1-z[1])*b)/2
    s=np.linalg.norm(want)
    if not 1e-8<s<1-1e-9:return None
    ax=np.eye(3)[np.argmin(abs(want))]
    ax=np.cross(want,ax);ax/=np.linalg.norm(ax)
    off=(ax*np.cos(x[11])+np.cross(want/s,ax)*np.sin(x[11]))*np.sqrt(1-s*s)
    ns=ns+[want+off,want-off]
    def state(n):
        return np.array([np.sqrt((1+n[2])/2),np.exp(1j*np.arctan2(n[1],n[0]))*np.sqrt(max(0,1-n[2])/2)])
    R=[np.r_[state(t),0] for t in ns]
    for j,t in enumerate((a,b)):
        for sign in (1,-1):R.append(np.r_[np.sqrt(1-z[j])*state(t),sign*np.exp(1j*x[12+j])*np.sqrt(z[j])])
    return np.array(R)
def run():
    rng=np.random.default_rng(44923)
    sol=PartitionSDP(tolerance=5e-7)
    best=1;count=0
    for i in range(14):
        x=rng.uniform(-np.pi,np.pi,14)
        v=1
        for step in range(65):
            y=x+rng.normal(size=14)*10**rng.uniform(-2,.2) if v<1 else rng.uniform(-np.pi,np.pi,14)
            R=rays(y)
            if R is None:continue
            vv=sol.solve(R)['v'];count+=1
            if vv<v:v=vv;x=y
            if vv<best:
                best=vv
                row=dict(visibility=vv,parameters=y.tolist(),rays=np.stack((R.real,R.imag),axis=-1).tolist())
        print(i,count,v,best,flush=True)
    row['evaluations']=count
    (here/'five_in_plane.json').write_text(json.dumps(row))
if __name__=='__main__':run()
