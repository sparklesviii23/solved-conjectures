"""Generate SOCP proposals on the finite two-meridian net."""
import os
for k in ('VECLIB_MAXIMUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import numpy as np,clarabel
import scipy.sparse as sp
from itertools import combinations,combinations_with_replacement
from pathlib import Path
import json,gzip,sys,time
root=Path(__file__).resolve().parent
N=26;K=16;q=(1-.782331)/2;b=.7848
edges=list(combinations(range(4),2))
def setup():
    # Per edge one weight and two Bloch vectors; final parameter is a common slack.
    dim=43;I=np.eye(dim);mu=I[-1];A=[];rhs=[];cones=[]
    inc=np.zeros((16,dim))
    for e,(i,j) in enumerate(edges):
        base=7*e
        for k,label in enumerate((i,j)):
            inc[4*label,base]=1
            inc[4*label+1:4*label+4,base+1+3*k:base+4+3*k]=np.eye(3)
    A.extend(inc);rhs.extend([0.]*16);cones.append(clarabel.ZeroConeT(16))
    for e in range(6):
        x=I[7*e:7*e+7]
        for p,v in [(1-q,x[1:4]),(1-q,x[4:7]),(2*q,x[1:4]+x[4:7])]:
            A.extend([mu-p*x[0],*v]);rhs.extend([0.]*4);cones.append(clarabel.SecondOrderConeT(4))
    rhs=np.array(rhs);settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1
    settings.tol_feas=3e-9;settings.tol_gap_abs=3e-9
    solver=clarabel.DefaultSolver(sp.csc_matrix((dim,dim)),-mu,sp.csc_matrix(A),rhs,cones,settings)
    def solve(c,n):
        rhs[:16]=np.column_stack((c,b*c[:,None]*n)).ravel()
        solver.update(b=rhs);sol=solver.solve();return np.array(sol.x)
    return solve
def grid():
    pairs=[(i,j) for i in range(1,N) for j in range(i,N-i)]
    for P,Q in combinations_with_replacement(pairs,2):
        for m in range(1,K):yield (*P,*Q,m)
def geometry(key):
    u,v,x,y,m=key;ang=np.array([u,v,x,y])*np.pi/N;h=np.sin(ang);z=np.cos(ang)
    r=np.array([h[1],h[0],h[3],h[2]])
    a=z[:2]@r[:2]/r[:2].sum();bb=z[2:]@r[2:]/r[2:].sum()
    c=np.r_[2*bb/(a+bb)*r[:2]/r[:2].sum(),2*a/(a+bb)*r[2:]/r[2:].sum()]
    zz=m*np.pi/K;n=np.array([[h[0],0,z[0]],[-h[1],0,z[1]],[h[2]*np.cos(zz),h[2]*np.sin(zz),-z[2]],[-h[3]*np.cos(zz),-h[3]*np.sin(zz),-z[3]]])
    return c,n
def run():
    solve=setup();bad=[];good=[];worst=1;scale=10**9
    with gzip.open(root/'double_edges.gz','wt',compresslevel=4) as f:
        for i,key in enumerate(grid()):
            c,n=geometry(key);xx=solve(c,n);margin=xx[-1]
            if margin<2e-7:bad.append(key)
            else:f.write(json.dumps([key,np.rint(xx[:-1]*scale).astype(np.int64).tolist()],separators=(',',':'))+'\n')
            worst=min(worst,margin)
            if i%10000==0:print(i,len(bad),worst,flush=True)
    (root/'double_pending.json').write_text(json.dumps(bad))
    print('final',i+1,len(bad),worst,flush=True)
if __name__=='__main__':run()
