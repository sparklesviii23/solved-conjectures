"""Fit all distinct-triple support bounds for the unequal-weight B3 frame."""
import gzip
import json
from itertools import combinations
from pathlib import Path
import warnings
import cvxpy as cp
import numpy as np

here=Path(__file__).parent
w=np.load(here/'shared_witness_proposal.npz')['w']
w=(w+w.conj().swapaxes(-1,-2))/2
den=10**9
def encode(mat):
    a=list(mat.diagonal().real)
    for i,j in combinations(range(3),2):
        a.extend([mat[i,j].real,mat[i,j].imag])
    return np.rint(den*np.array(a)).astype('int64').tolist()
h=cp.Variable((3,3),hermitian=True)
d=cp.Variable(3)
pars=[cp.Parameter((3,3),hermitian=True) for _ in range(3)]
problem=cp.Problem(cp.Minimize(cp.real(cp.trace(h))+cp.sum(d)),
                   [d[2]==0]+[h+d[i]*np.eye(3)>>pars[i] for i in range(3)])
roofs=[]
for t in combinations(range(9),3):
    for i,j in enumerate(t):
        pars[i].value=w[j]
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        problem.solve(solver='CLARABEL',tol_gap_abs=1e-8,tol_feas=1e-8)
    H=h.value
    gap=min(np.linalg.eigvalsh(H+d.value[i]*np.eye(3)-w[j]).min() for i,j in enumerate(t))
    H+=(1e-7+max(0,-gap))*np.eye(3)
    roofs.append([encode(H),np.rint(den*d.value).astype('int64').tolist()])
with gzip.open(here/'shared_dual.json.gz','wt') as fp:
    json.dump(dict(den=den,W=[encode(m) for m in w],roofs=roofs),fp)
