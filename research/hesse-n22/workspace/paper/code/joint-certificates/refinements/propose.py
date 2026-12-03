"""Generate numerical proposals for the common fixed portion of the simulators."""
import os
for key in ('VECLIB_MAXIMUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import cvxpy as cp
import numpy as np
import gzip,json
from itertools import combinations
from pathlib import Path
from frame import AMPLITUDES,PAIRS,rest_rays

def solve():
    n=9
    eye=np.eye(3)
    axis=[np.diag(row) for row in eye]
    v=cp.Variable()
    cons=[v>=0,v<=1]
    target=[]
    branches=[]
    for pair,amp in zip(PAIRS,AMPLITUDES):
        i,j=pair
        a,b=map(float,amp)
        mass=cp.Variable(nonneg=True)
        mix=cp.Variable(nonneg=True)
        flag=cp.Variable(n,nonneg=True)
        naim=cp.Variable(nonneg=True)
        exits=cp.Variable(n,nonneg=True)
        hi=max(a*a,b*b);lo=min(a*a,b*b)
        spare=axis[3-i-j]
        escape=(hi-a*a)*axis[i]+(hi-b*b)*axis[j]+lo*spare
        cons.extend((mass>=(v-naim)*a*b,mix<=mass,cp.sum(flag)==mass,
                     naim<=v,cp.sum(exits)==naim))
        target.extend(((v-naim)*a*a*axis[i]+(1-v)*a*a*eye/3-(mass-mix)*axis[i]-mix*axis[j]-naim*(hi-a*a)*spare,
                       (v-naim)*b*b*axis[j]+(1-v)*b*b*eye/3-mix*axis[i]-(mass-mix)*axis[j]-naim*(hi-b*b)*spare))
        branches.append((mass,mix,flag,naim,exits,escape))
    for ray in rest_rays():
        vec=np.array([complex(*z) for z in ray])
        E=np.outer(vec,vec.conj())
        target.append(v*E+(1-v)*E.trace().real*eye/3)
    cols=[0]*n
    for pair,(_,_,flag,_,exit_weights,escape) in zip(PAIRS,branches):
        leftover=3-sum(pair)
        for j in range(n): cols[j]=cols[j]+flag[j]*axis[leftover]+exit_weights[j]*escape
    atoms=[]
    for slots in combinations(range(n),2):
        i,j=slots
        w=cp.Variable(nonneg=True)
        x=cp.Variable((3,3),hermitian=True)
        cons.extend((x>>0,w*eye-x>>0))
        cols[i]+=x;cols[j]+=w*eye-x
        atoms.append((slots,w,[x]))
    for slots in combinations(range(n),3):
        w=cp.Variable(nonneg=True)
        x=cp.Variable((3,3),hermitian=True);y=cp.Variable((3,3),hermitian=True)
        z=w*eye-x-y
        cons.extend((x>>0,y>>0,z>>0,cp.trace(x)==w,cp.trace(y)==w))
        for j,term in zip(slots,(x,y,z)):cols[j]+=term
        atoms.append((slots,w,[x,y]))
    cons.extend(cols[j]==target[j] for j in range(n))
    prob=cp.Problem(cp.Maximize(v),cons)
    prob.solve(solver='CLARABEL',max_threads=1,tol_gap_abs=2e-9,tol_feas=1e-9)
    print(prob.status,v.value,flush=True)
    den=10**10
    q=lambda x:round(float(x)*den)
    pack=lambda m:[[q(m[k,k].real) for k in range(3)]+
                    [q(t) for i,j in ((0,1),(0,2),(1,2)) for t in (m[i,j].real,m[i,j].imag)]][0]
    out=dict(den=den,trial=q(v.value),branches=[[q(m.value),q(b.value),[q(f) for f in p.value],q(h.value),[q(f) for f in r.value]] for m,b,p,h,r,_ in branches],
             atoms=[[list(sl),q(w.value),[pack(x.value) for x in xs]] for sl,w,xs in atoms if w.value>1e-8])
    Path(__file__).with_name('fixed.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':solve()
