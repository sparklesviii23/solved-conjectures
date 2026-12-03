"""Construct SOCP proposals; verification only needs the standard library."""
import json
from pathlib import Path
import cvxpy as cp
import numpy as np

N = 256
visibility = 0.8775
signal = 0.877567
scale = 10**10
c = cp.Parameter(3)
bloch = cp.Parameter((3,2))
f = np.array([1.,0.,0.])
mu = cp.Variable(3)
line = cp.Variable(3)
vector = cp.Variable((3,2))
first_total = cp.Variable()
slack = cp.Variable()
lam = 1-cp.sum(mu)
allocation = [first_total, c[0]+1-lam-first_total, c[1]-lam-3*mu[0]+first_total]
remaining = [cp.hstack([visibility*c[i]+2*(1-visibility)*(c[i]+f[i])/3,
                        signal*bloch[i,:],visibility*f[i]+(1-visibility)*(c[i]+f[i])/3]) for i in range(3)]
constraints=[]
for m,(i,j) in enumerate(((0,1),(0,2),(1,2))):
    first = cp.hstack([allocation[m]-line[m],vector[m,:],line[m]])
    second = cp.hstack([2*mu[m],0,0,mu[m]])-first
    for effect in (first,second):
        constraints += [cp.SOC(effect[0]-slack,effect[1:3]),effect[3]>=slack]
    remaining[i] = remaining[i]-first
    remaining[j] = remaining[j]-second
for effect in remaining:
    constraints += [cp.SOC(effect[0]-slack,effect[1:3]),effect[3]>=slack]
problem=cp.Problem(cp.Maximize(slack),constraints)
records=[]
minimum=1
for a in range(1,N//2):
    for b in range(1,N//2):
        d=N-a-b
        if not a<=d<N//2: continue
        angles=np.array([0,a,a+b])*(2*np.pi/N)
        dirs=np.stack([np.cos(angles),np.sin(angles)],axis=1)
        c.value=np.linalg.solve(np.vstack([np.ones(3),dirs.T]),np.array([2.,0.,0.]))
        bloch.value=c.value[:,None]*dirs
        value=problem.solve(solver='CLARABEL')
        assert value>1e-7,(a,b,value)
        minimum=min(minimum,value)
        data=np.hstack([mu.value,[first_total.value],line.value,vector.value.ravel()])
        records.append([a,b,np.rint(scale*data).astype(int).tolist()])
Path(__file__).with_name('ternary_nodes.json').write_text(json.dumps(records,separators=(',',':'))+'\n')
print(len(records),'proposals; diagnostic minimum interior slack',minimum)
