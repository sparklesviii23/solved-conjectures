"""Rationalize the full dual proposal at the irregular nine-ray saddle endpoint."""
import itertools,json,sys
import numpy as np
from scipy.linalg import polar
from propose import frame,formulate,TARGET,HERE,ARCHIVE,packed

sys.path.insert(0,str(ARCHIVE/"directional-selection"/"strict-gap"))
from propose_example import make_orthogonal

f=frame("saddle_planes9")
gamma,A=formulate(f,"full",TARGET,gradients="costs")
r=f/np.linalg.norm(f,axis=1)[:,None]
D=10**11
raw_r=[packed(np.rint(D*x.real)+1j*np.rint(D*x.imag)) for x in r]
factors=[]
for a in A:
    ev,h=np.linalg.eigh(a)
    b=h*np.sqrt(np.maximum(0,ev))[None,:]
    factors.append(packed(np.rint(D*b.real)+1j*np.rint(D*b.imag)))
best=0
for S in itertools.combinations(range(9),3):
    u=polar(r[list(S)].T)[0]
    cost=sum(np.vdot(b,A[i]@b).real for b,i in zip(u.T,S))
    trace=sum(A[i].trace().real for i in S)
    v=1-3*cost/trace
    if v>best:
        best=v;labels=list(S);basis=make_orthogonal(u)
print("Apparent gamma",gamma,"best polar passing",best)
assert best>TARGET
d={"rays":raw_r,"factors":factors,"factor_scale":D,"labels":labels,"basis":basis}
(HERE/"near_tie_dual.json").write_text(json.dumps(d,separators=(",",":"))+"\n")
