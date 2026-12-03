"""Fit polar-start rotations for the symmetric pair of three-ray latitude orbits."""
from pathlib import Path
import itertools
import json
import numpy as np


ROOT = Path(__file__).resolve().parent
SCALE = 10**10


def pack(a):
    return np.stack((np.rint(SCALE*a.real),np.rint(SCALE*a.imag/np.sqrt(3))),axis=-1).astype('int64').tolist()


def fit(x):
    omega = np.exp(2j*np.pi/3)
    a, b = np.sqrt(x),np.sqrt(1-x)
    q = np.array([[a,b,0],[a,omega*b,0],[a,0,b]],complex).T
    n = np.array([[b,-a,0],[b,-omega*a,0],[b,0,-a]],complex)
    e = np.array([[0,0,1],[0,0,1],[0,1,0]],complex)
    l,s,r = np.linalg.svd(q)
    u = l@r
    H = (r.conj().T*s)@r
    endpoints = [np.array([np.outer(row,row.conj()) for row in z]) for z in [e,n]]
    best = None
    for i,j in itertools.combinations(range(3),2):
        plane = u[:,[i,j]]
        mat = [plane.conj().T@(C[i]-C[j])@plane for C in endpoints]
        fractions = np.linspace(0,1,401)
        _, rotations = np.linalg.eigh((1-fractions[:,None,None])*mat[0]+fractions[:,None,None]*mat[1])
        moved = np.repeat(u[None,:,:],len(fractions),axis=0)
        moved[:,:,[i,j]] = plane@rotations
        vals = np.array([.25-np.sum(abs(np.einsum('di,xdi->xi',z.T.conj(),moved))**2,axis=1) for z in (e,n)])
        idx = np.argmax(vals.min(axis=0))
        pay = min(vals[:,idx])
        if best is None or pay>best[0]:
            best=(pay,dict(pair=[i,j],R=pack(rotations[idx])))
    return dict(U=pack(u),H=pack(H),**best[1]),best[0]


if __name__ == '__main__':
    data=[]
    for j in range(150):
        rec,pay = fit((201+2*j)/1000)
        data.append((rec,pay))
    target=ROOT/'uniform_trines.json'
    target.write_text(json.dumps([r for r,_ in data],separators=(',',':')))
    print('float smallest closed-cell center payoff',min(v for _,v in data))
