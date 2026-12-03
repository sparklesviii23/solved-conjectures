"""Find a qutrit simulator for the unequal-weight benchmark using all labeled triples."""
from itertools import combinations
from pathlib import Path
import os
import gzip
import json
import cvxpy as cp
import numpy as np

triples = list(combinations(range(9),3))
flux = [.48,.35,.63]
c,ps = [],[]
for g in range(3):
    i,j=(g+1)%3,(g+2)%3
    a,b=flux[i],1-flux[j]
    for k in range(3):
        ray=np.zeros(3,complex)
        ray[i],ray[j]=np.sqrt(a/(a+b)),np.sqrt(b/(a+b))*np.exp(2j*np.pi*k/3)
        ps.append(np.outer(ray,ray.conj()))
        c.append((a+b)/3)
h=cp.Variable()
weights=cp.Variable(84)
constraints=[weights>=float(os.environ.get("B3_MIN_MASS","1e-6"))]
slots=[[] for _ in range(9)]
blocks=[]
for idx,(i,j,k) in enumerate(triples):
    m=weights[idx]
    x,y=[cp.Variable((3,3),hermitian=True) for _ in range(2)]
    z=m*np.eye(3)-x-y
    constraints += [cp.real(cp.trace(x))==m,cp.real(cp.trace(y))==m,x>>0,y>>0,z>>0]
    for label,eff in zip((i,j,k),(x,y,z)):
        slots[label].append(eff)
    blocks.append((x,y,z))
constraints += [sum(row)==c[i]*(h*ps[i]+(1-h)*np.eye(3)/3) for i,row in enumerate(slots)]
prob=cp.Problem(cp.Maximize(h),constraints)
prob.solve(solver='SCS',eps=2e-8,max_iters=25000)
den=10**12
def encode(q):
    data=list(q.diagonal().real[:2])
    for i,j in combinations(range(3),2):
        data.extend([q[i,j].real,q[i,j].imag])
    return np.rint(den*np.array(data)).astype('int64').tolist()
rows=[]
for m,block in zip(weights.value,blocks):
    q=[x.value/m for x in block]
    shrink=min(1,1e-8+4*max(0,-np.linalg.eigvalsh(q).min()))
    rows.append([encode((1-shrink)*z+shrink*np.eye(3)/3) for z in q[:2]])
tag=os.environ.get('B3_PROPOSAL_SUFFIX','')
out=Path(__file__).with_name('shared_primal'+tag+'.json.gz')
with gzip.open(out,'wt') as fp:
    json.dump(dict(lower=808755,h=int(round(den*h.value)),den=den,m=np.rint(den*weights.value).astype('int64').tolist(),q=rows),fp)
print(h.value)

# The duals of the nine target rows propose an unrestricted support witness.
w=np.array([con.dual_value for con in constraints[-9:]])
w-=w[-1].copy()
slope=sum(c[i]*np.trace(w[i]@(ps[i]-np.eye(3)/3)).real for i in range(9))
w/=slope
baseline=sum(c[i]*np.trace(w[i]).real/3 for i in range(9))
print("repeated assignments upper candidate",max(np.trace(w[i]).real + np.linalg.eigvalsh(w[j]-w[i])[-1] for i in range(9) for j in range(9))-baseline)
np.savez(Path(__file__).with_name('shared_witness_proposal'+tag+'.npz'),w=w)
