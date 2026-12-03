"""Diagnostic trust-region LP in ray tangents and all Hermitian witnesses."""
import argparse
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import eye, kron, hstack, csr_matrix, vstack
from optimize import adv, dagger, deform


def tangent_arrays(rays, basis, U, eig, left, s, right_star, pairs):
    dx = np.zeros((len(pairs), 9, 3), complex)
    for n, (a,b) in enumerate(pairs):
        z = np.vdot(rays[a], rays[b])
        dx[n,a] = 2j*z.conj()*rays[b]
        dx[n,b] = 2j*z*rays[a]
    dP = dx[..., :,None]*rays.conj()[None,:,None,:]
    dP += dagger(dP).copy()
    dC = np.einsum("pbjmn,j->pbmn", dP[:,adv.TRIPLES],
                   [1,adv.OMEGA**2,adv.OMEGA])
    C1 = dagger(left) @ dC @ dagger(right_star)
    K = (C1 - dagger(C1)) / (s[:,:,None] + s[:,None,:])
    R = right_star @ basis
    sep = eig[:,None,:] - eig[:,:,None]
    j = np.arange(3)
    sep[:,j,j] = 1
    coef = eig[:,:,None] / sep
    coef[:,j,j] = 0
    dB = basis @ ((dagger(R) @ K @ R) * coef)
    delta = dB.swapaxes(-1,-2)[..., :,None]*basis.transpose(0,2,1).conj()[None,:,:,None,:]
    return dP, delta + dagger(delta)


def step(rays, pairs, radius):
    P = adv.outer(rays)
    C = (P[adv.TRIPLES] * np.array([1,adv.OMEGA**2,adv.OMEGA])[None,:,None,None]).sum(1)
    left,s,rs = np.linalg.svd(C)
    U = left @ rs
    eig,B = np.linalg.eig(U)
    Q = adv.outer(B.transpose(0,2,1))
    v,W,_ = adv.lp(P,B)
    dP,dQ = tangent_arrays(rays,B,U,eig,left,s,rs,pairs)
    T = v*P/3 + (1-v)*np.eye(3)/9
    score = np.einsum("amn,bjnm->bja",W,Q).real
    target = np.einsum("amn,anm->",W,T).real
    ds = np.einsum("amn,pbjnm->bjap",W,dQ).real.reshape(2268,-1)
    dt = (v/3)*np.einsum("amn,panm->p",W,dP).real
    q = adv.coords(Q).reshape(252,9)
    # dW ordered by coordinate then label, with label 8 fixed at zero.
    score_cost = kron(csr_matrix(q), eye(9,8), format="csr")
    top = hstack((csr_matrix(ds),score_cost,-kron(eye(252),np.ones((9,1))),csr_matrix((2268,1))))
    zd = np.r_[-dt,-adv.coords(T[:8]).T.ravel()]
    bottom = hstack((csr_matrix(np.tile(zd,(84,1))),kron(eye(84),np.ones((1,3))),-np.ones((84,1))))
    slope = adv.coords((P/3-np.eye(3)/9)[:8]).T.ravel()
    eq = csr_matrix(np.r_[np.zeros(len(pairs)),slope,np.zeros(253)][None,:])
    cost = np.r_[np.zeros(len(pairs)+72+252),1.]
    res=linprog(cost,A_ub=vstack((top,bottom),format="csc"),b_ub=np.r_[-score.ravel(),np.full(84,target)],
                A_eq=eq,b_eq=[0.],bounds=[(-radius,radius)]*len(pairs)+
                [(-min(.25,40*radius),min(.25,40*radius))]*72+[(None,None)]*253,
                method="highs")
    if not res.success: raise RuntimeError(res.message)
    return v,-res.fun,res.x[:len(pairs)]


def main():
    p=argparse.ArgumentParser()
    p.add_argument("seed",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--steps",type=int,default=65)
    args=p.parse_args()
    cfg=json.loads(args.seed.read_text())
    rays=np.array(cfg["rays"])@np.array([1,1j])
    rng=np.random.default_rng(839)
    radius=.005
    for k in range(args.steps):
        pairs=adv.PAIRS[rng.permutation(36)]
        v,model,delta=step(rays,pairs,radius)
        if delta is None or model < 1e-11:break
        for a in [.8,.4,.2,.1,.05]:
            trial=deform(rays,a*delta,pairs)
            projectors=adv.outer(trial)
            score=adv.lp(projectors,adv.clock_bases(projectors)[0])[0]
            if score < v - 1e-10:
                rays=trial
                radius=min(.012,radius*(1.2 if a>=.4 else .8))
                print(k,score,"radius",radius,"linear prediction",model,flush=True)
                args.output.write_text(json.dumps({"rays":adv.complex_data(trial),"clock":score}))
                break
        else:
            radius*=.28
            if radius < 1e-8:break


if __name__=='__main__':
    main()
