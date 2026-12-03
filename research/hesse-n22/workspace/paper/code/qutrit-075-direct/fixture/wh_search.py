"""Targeted floating-point search over Weyl covariant nine-ray contact costs at 3/4."""
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution

I=np.eye(3)
clock=np.diag(np.exp(2j*np.pi*np.arange(3)/3))
shift=np.roll(I,1,axis=0)
ops=np.array([np.linalg.matrix_power(shift,a)@np.linalg.matrix_power(clock,b) for a in range(3) for b in range(3)])
triples=np.array(list(combinations(range(9),3)))


def value(theta,save=False):
    a,b,t,u,f,g,e=theta
    phase=np.exp(1j*np.array([0,t,u]))
    psi=np.array([np.cos(a),np.sin(a)*np.cos(b),np.sin(a)*np.sin(b)])*phase
    mu=np.array([-np.sin(a),np.cos(a)*np.cos(b),np.cos(a)*np.sin(b)])*phase
    nu=np.array([0,-np.sin(b),np.cos(b)])*phase
    w=np.cos(f)*mu+np.exp(1j*g)*np.sin(f)*nu
    rays=ops@psi
    proj=rays[:,:,None]*rays[:,None,:].conj()
    costs=ops@(e*(I-proj[0])+(1-2*e)*np.outer(w,w.conj()))@ops.conj().transpose(0,2,1)
    tmat=rays[triples].transpose(0,2,1)
    u,sv,vh=np.linalg.svd(tmat)
    pol=(u@vh).transpose(0,2,1)
    loss=np.einsum('abi,abij,abj->ab',pol.conj(),costs[triples],pol).real
    b1=.25-np.sum(np.prod(sv,axis=1)**2*loss.sum(axis=1))/27
    x=np.minimum(1,np.abs(rays@psi.conj())**2)
    forward=np.einsum('ai,ij,aj->a',rays.conj(),costs[0],rays).real
    reverse=np.einsum('i,aij,j->a',psi.conj(),costs,psi).real
    both=forward+reverse
    charge=(both-np.sqrt(np.maximum(0,(1-x)*both**2+x*(forward-reverse)**2)))/2
    b2=1/12-5/12+max(reverse)/2+sum((1-x)/12-charge)/6
    if save:
        pack=lambda x: np.stack([x.real,x.imag],axis=-1).tolist()
        return dict(frame=pack(rays/np.sqrt(3)),cost=pack(costs),theta=theta.tolist(),b1=b1,b2=b2)
    return max(b1,b2)


if __name__=='__main__':
    path=Path(__file__).with_name('wh_diagnostic.json')
    best=float('inf')
    for seed in (2810,2811,2812):
        res=differential_evolution(value,[(0,np.pi/2),(0,np.pi/2),(0,2*np.pi),(0,2*np.pi),(0,np.pi/2),(0,2*np.pi),(.045,.479)],popsize=5,maxiter=65,polish=True,seed=seed)
        d=value(res.x,True)
        print(seed,res.nfev,d['b1'],d['b2'],flush=True)
        if res.fun<best:
            best=res.fun
            path.write_text(json.dumps(d,separators=(',',':'))+'\n')
