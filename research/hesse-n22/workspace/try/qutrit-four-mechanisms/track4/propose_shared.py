"""Find trial bases for the exact B3 signed partition-score checker."""
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from scipy.linalg import polar

rng = np.random.default_rng(1163)
rays, costs = [], []
flux = [.48,.35,.63]
s = [.63] + [1187/1150]*8
for g in range(3):
    i,j = (g+1)%3,(g+2)%3
    a,b = flux[i],1-flux[j]
    for k in range(3):
        row = np.zeros(3, complex)
        row[i],row[j] = (np.sqrt(a/(a+b)),np.exp(2j*np.pi*k/3)*np.sqrt(b/(a+b)))
        p = np.outer(row,row.conj())
        axis = np.diag(np.arange(3) == g)
        e = [.48,.50,.49][g]
        costs.append(s[3*g+k]*(e*(np.eye(3)-p)+(1-2*e)*axis))
        rays.append(row)
out = []
for t in combinations(range(9),3):
    c = np.array(costs)[list(t)]
    best = 10
    for restart in range(3):
        if restart == 0:
            u = polar(np.array(rays)[list(t)].T)[0]
        else:
            u = np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        for _ in range(25):
            for i,j in ((0,1),(1,2),(0,2)):
                span = u[:,[i,j]]
                u[:,[i,j]] = span @ np.linalg.eigh(span.conj().T @ (c[i]-c[j]) @ span)[1]
        val = sum(np.vdot(u[:,i],c[i]@u[:,i]).real for i in range(3))
        if val < best:
            best, winner = val,u.copy()
    out.append(np.rint(1e9*np.stack([winner.real,winner.imag],axis=-1)).astype('int64').reshape(-1,2).tolist())
Path(__file__).with_name('shared_refined.json').write_text(json.dumps(out))
