"""Propose the 165 rational roofs for the .821 comparison on the (0,4,5) orbit."""
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys
import warnings

import cvxpy as cp
import numpy as np

from propose import frame,packed,HERE,ARCHIVE

sys.path.insert(0,str(ARCHIVE/"variational"))
from landscape import setup

den=10**8
n=9
raw=frame("wh:4,5")
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    v,W=setup(n,False)(raw)
W=(W+W.conj().transpose(0,2,1))/2
W/=max(np.linalg.norm(w,2) for w in W)
W=np.rint(den*W.real)+1j*np.rint(den*W.imag)
Y=cp.Variable((3,3),hermitian=True)
t=cp.Variable(3)
params=[cp.Parameter((3,3),hermitian=True) for _ in range(3)]
constraints=[cp.trace(Y)==0]+[Y+t[i]*np.eye(3)>>params[i] for i in range(3)]
prob=cp.Problem(cp.Minimize(cp.sum(t)),constraints)
records=[]
for S in combinations_with_replacement(range(n),3):
    for k,p in enumerate(params):
        p.value=W[S[k]]/den
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        prob.solve(solver="CLARABEL",max_threads=1)
    y=np.rint(den*Y.value.real)+1j*np.rint(den*Y.value.imag)
    rr=[]
    for i in S:
        rr.append(int(np.ceil(np.linalg.eigvalsh(W[i]-y)[-1]))+8)
    records.append({"S":S,"Y":packed(y),"t":rr})
file=HERE/"comparison.json"
file.write_text(json.dumps({"scale":den,"W":[packed(w) for w in W],"roofs":records},separators=(",",":"))+"\n")
print("Numerical direct input optimizer",v,"file",file.name)
