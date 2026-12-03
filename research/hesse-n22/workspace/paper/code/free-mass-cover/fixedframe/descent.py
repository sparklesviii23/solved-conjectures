"""Adversarial diagnostic. Every accepted move is reevaluated by the full slot SDP."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import polar
from propose import frame,formulate,TARGET,HERE


def align(frame_rows):
    return polar(frame_rows.T)[0].T


def search(name,steps,angle):
    original=align(frame(name))
    if angle:
        rng=np.random.default_rng(89217)
        noise=rng.normal(size=original.shape)+1j*rng.normal(size=original.shape)
        current=align(original+angle*noise/np.linalg.norm(noise))
    else:
        current=original
    gamma,grad=formulate(current,"full",TARGET,gradients=True)
    scores=[gamma]
    for _ in range(steps):
        v=current.T
        g=grad.T
        tangent=g-(g@v.conj().T+v@g.conj().T)@v/2
        norm=np.linalg.norm(tangent)
        if norm<1e-8:
            break
        accepted=False
        for step in (0.09,0.025,0.006):
            trial=align(current-step*tangent.T/norm)
            margin,newgrad=formulate(trial,"full",TARGET,gradients=True)
            if margin<gamma-1e-8:
                current,gamma,grad=trial,margin,newgrad
                scores.append(gamma)
                accepted=True
                break
        if not accepted:
            break
    return {"seed":name,"angle":angle,"full_signed_slacks":scores,
            "frame_real":current.real.tolist(),"frame_imag":current.imag.tolist()}


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("seed")
    parser.add_argument("--steps",type=int,default=4)
    parser.add_argument("--angle",type=float,default=0.)
    args=parser.parse_args()
    data=search(args.seed,args.steps,args.angle)
    destination=HERE/("descent_"+args.seed.replace(":","_").replace(",","_")+".json")
    destination.write_text(json.dumps(data,separators=(",",":"))+"\n")
    print("Accepted signed slacks",data["full_signed_slacks"],flush=True)
