"""Generate proposals for the planar vertices of the double-flag net."""
import double_solve as d
import numpy as np
import clarabel
import scipy.sparse as sp
from itertools import combinations
import json
# In cyclic order the three arc lengths are positive and strictly below pi.
keys=[(a,b,52-a-b) for a in range(1,26) for b in range(a,26)
      if b<=52-a-b<26]
out=[]
for key in keys:
    angles=np.array((0,key[0],sum(key[:2])))*np.pi/26
    n=np.column_stack((np.cos(angles),np.sin(angles)))
    c=np.linalg.solve(np.vstack((np.ones(3),n.T)),[2,0,0])
    dim=13
    eye=np.eye(dim)
    mu=eye[-1]
    rows=np.zeros((6,dim))
    A=[];rhs=[];cones=[]
    for k,(i,j) in enumerate(combinations(range(3),2)):
        w=1-c[3-i-j]
        ui=eye[4*k:4*k+2];uj=eye[4*k+2:4*k+4]
        rows[2*i:2*i+2]+=ui;rows[2*j:2*j+2]+=uj
        for p,vec in [(1-d.q,ui),(1-d.q,uj),(2*d.q,ui+uj)]:
            A.extend([mu,*vec]);rhs.extend([p*w,0.,0.]);cones.append(clarabel.SecondOrderConeT(3))
    A.extend(rows);rhs.extend((d.b*c[:,None]*n).ravel());cones.append(clarabel.ZeroConeT(6))
    settings=clarabel.DefaultSettings();settings.verbose=False
    sol=clarabel.DefaultSolver(sp.csc_matrix((dim,dim)),-mu,sp.csc_matrix(A),np.array(rhs),cones,settings).solve()
    assert sol.x[-1]>1e-7,(key,sol.x[-1])
    out.append([key,np.rint(np.array(sol.x[:-1])*1e9).astype(int).tolist()])
(d.root/'double_planar.json').write_text(json.dumps(out))
print(len(out))
