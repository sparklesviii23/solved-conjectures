"""Full physical ternary support optimization and fractional Helstrom updates."""
import argparse
import json
import sys
import warnings

import numpy as np
from scipy.linalg import polar
from propose import ARCHIVE,HERE

sys.path.insert(0,str(ARCHIVE/"variational"))
from landscape import setup
from alternate import helstrom


def seed(name):
    if name=="singer7":
        phases=np.exp(2j*np.pi*np.outer(np.arange(7),[0,1,3])/7)
        raw=phases/np.sqrt(7)
    elif name=="planes9":
        rows=[]
        omega=np.exp(2j*np.pi/3)
        for i,(p,theta) in enumerate(zip((.33,.52,.73),(-2.92,1.24,-.42))):
            for j in range(3):
                x=np.array([0,np.sqrt(p),np.sqrt(1-p)*np.exp(1j*theta)*omega**j])
                rows.append(np.roll(x,i))
        raw=polar(np.array(rows).T)[0].T
    elif name=="mixed8":
        e=np.exp(2j*np.pi/8)
        x=np.array([[e**(a*b) for b in [0,1,3,4]] for a in range(8)])/np.sqrt(8)
        # A generic three-plane in four different frequency modes.
        h=np.array([[1,2j,-.5,-1j],[.5,1.5j,2,-1],[.7j,-1,1,.2j]])
        raw=x@polar(h.T)[0]
    else:
        raise ValueError(name)
    rng=np.random.default_rng(181993+len(raw))
    z=rng.normal(size=raw.shape)+1j*rng.normal(size=raw.shape)
    return polar((raw+.11*z/np.linalg.norm(z)).T)[0].T


def run(name,iterations):
    f=seed(name)
    solve=setup(len(f),False)
    follow=helstrom(len(f),False)
    values=[]
    best=2.
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for _ in range(iterations):
            v,W=solve(f)
            if v<best:
                best=v
                data={"seed":name,"visibilities":values+[v],"frame_real":f.real.tolist(),"frame_imag":f.imag.tolist()}
                (HERE/("saddle_"+name+".json")).write_text(json.dumps(data,separators=(",",":"))+"\n")
            values.append(v);print(name,len(values),v,flush=True)
            white=np.sum(W.trace(axis1=1,axis2=2).real*(abs(f)**2).sum(1)/3)
            sharp=sum(np.vdot(x,w@x).real for x,w in zip(f,W))
            B=white+v*(sharp-white)
            trial=follow(W,B)
            if trial is None or min((abs(trial)**2).sum(1))<1e-8 or v<.793129:
                break
            if len(values)>3 and abs(v-values[-3])<2e-7:
                break
            f=trial


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("name");a.add_argument("--iterations",type=int,default=20)
    opts=a.parse_args()
    run(opts.name,opts.iterations)
