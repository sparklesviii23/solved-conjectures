"""Find local cost lower bounds for the B3 fixed-partition signed test."""
from pathlib import Path
import json
import warnings
import numpy as np
import cvxpy as cp
from itertools import combinations
from propose_shared import costs

h = cp.Variable((3,3),hermitian=True)
d = cp.Variable(3)
c = [cp.Parameter((3,3),hermitian=True) for _ in range(3)]
problem = cp.Problem(cp.Maximize(cp.real(cp.trace(h))+cp.sum(d)),
                     [d[2]==0]+[h+d[i]*np.eye(3)<<c[i] for i in range(3)])
def encode(mat):
    coords = list(mat.diagonal().real)
    for i,j in combinations(range(3),2):
        coords.extend((mat[i,j].real,mat[i,j].imag))
    return np.rint(1e10*np.array(coords)).astype('int64').tolist()
out = []
for t in combinations(range(9),3):
    for i,j in enumerate(t):
        c[i].value = costs[j]
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        problem.solve(solver='CLARABEL',tol_gap_abs=1e-9,tol_feas=1e-9)
    H = h.value
    margin = min(np.linalg.eigvalsh(costs[j]-H-d.value[i]*np.eye(3)).min() for i,j in enumerate(t))
    H -= (1e-7 + max(0,-margin))*np.eye(3)
    out.append([encode(H),np.rint(1e10*d.value).astype('int64').tolist()])
Path(__file__).with_name('shared_roofs.json').write_text(json.dumps(out))
