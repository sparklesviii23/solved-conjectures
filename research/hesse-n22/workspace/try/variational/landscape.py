"""Numerical Stiefel descent for the full qutrit projective-hull SDP."""
import os
for k in ('VECLIB_MAXIMUM_THREADS','OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ[k]='1'
import numpy as np,cvxpy as cp
from itertools import combinations
from pathlib import Path
import json,sys,warnings
warnings.filterwarnings('ignore',category=UserWarning)
def setup(n,real,dump=False):
    def mat():return cp.Variable((3,3),symmetric=True) if real else cp.Variable((3,3),hermitian=True)
    rhs=[cp.Parameter((3,3),symmetric=True) if real else cp.Parameter((3,3),hermitian=True) for _ in range(n)]
    eye=np.eye(3);v=cp.Variable();cols=[0]*n;cons=[];atoms=[]
    def weight():return cp.Variable(nonneg=True)
    for i,j in combinations(range(n),2):
        w=weight();x=mat();cons.extend([x>>0,w*eye-x>>0]);cols[i]+=x;cols[j]+=w*eye-x;atoms.append(((i,j),w,[x]))
    for i,j,k in combinations(range(n),3):
        w=weight();x=mat();y=mat();z=w*eye-x-y
        cons.extend([x>>0,y>>0,z>>0,cp.trace(x)==w,cp.trace(y)==w])
        for a,b in zip((i,j,k),(x,y,z)):cols[a]+=b
        atoms.append(((i,j,k),w,[x,y]))
    # Last equality is enforced by mass and total normalization.
    ts=[cp.Parameter() for _ in range(n)]
    eq=[cols[i]==ts[i]*eye+v*rhs[i] for i in range(n-1)]
    eq.append(cp.trace(cols[-1])==3*ts[-1])
    prob=cp.Problem(cp.Maximize(v),cons+eq)
    def solve(f):
        E=f[:,:,None]*f[:,None,:].conj();t=(abs(f)**2).sum(1)/3
        for i in range(n):
            ts[i].value=t[i];rhs[i].value=E[i]-t[i]*eye
        prob.solve(solver='CLARABEL',max_threads=1,tol_gap_abs=1e-10 if dump else 3e-7,tol_feas=2e-11 if dump else 2e-8)
        W=np.array([e.dual_value for e in eq[:-1]]+[eq[-1].dual_value*eye])
        # CVXPY equality multipliers use ordinary real Hilbert--Schmidt pairing.
        if sum(np.vdot(w,a-b*eye).real for w,a,b in zip(W,E,t))<0:W=-W
        if dump:return float(v.value),W,[(ids,float(w.value),[a.value for a in aa]) for ids,w,aa in atoms]
        return float(v.value),W
    return solve
def seed(n,kind,rng):
    if kind=='symmetric':
        if n==9:return np.array([np.roll([0,np.exp(2j*np.pi*j/3),-np.exp(4j*np.pi*j/3)],k)/np.sqrt(6) for j in range(3) for k in range(3)])
        r=np.array([[1/np.sqrt(2),0,0]]+[[1/np.sqrt(6),np.exp(2j*np.pi*k/3)/np.sqrt(3),0] for k in range(3)]+[[0,0,1/np.sqrt(n-4)]]*(n-4))
        return r
    a=rng.normal(size=(n,3))
    if kind=='complex':a=a+1j*rng.normal(size=(n,3))
    return np.linalg.qr(a)[0]
def run(n):
    rng=np.random.default_rng(1060+n);rows=[]
    for kind in ('real','complex','symmetric'):
        f=seed(n,kind,rng);solve=setup(n,kind=='real');vals=[]
        for it in range(9):
            v,W=solve(f);vals.append(v)
            T=v*W+(1-v)*W.trace(axis1=1,axis2=2).real[:,None,None]*np.eye(3)/3
            g=np.einsum('nij,nj->ni',T,f);g-=f@((f.conj().T@g+g.conj().T@f)/2)
            if np.linalg.norm(g)<1e-6 or kind=='symmetric' or it==8:break
            # Retraction along a score-increasing direction for this exact support problem.
            old=sum(np.vdot(x,t@x).real for x,t in zip(f,T));step=.24
            while step>1e-7:
                u,_,vh=np.linalg.svd(f+step*g,full_matrices=False);cand=u@vh
                if sum(np.vdot(x,t@x).real for x,t in zip(cand,T))>old+1e-12:break
                step/=2
            if step<=1e-7:break
            f=cand
        rows.append(dict(kind=kind,visibility=vals,frame_real=f.real.tolist(),frame_imag=f.imag.tolist()))
        path=Path(__file__).with_name(f'scout{n}.json');path.write_text(json.dumps(rows))
        print(n,kind,vals[0],vals[-1],flush=True)
if __name__=='__main__':run(int(sys.argv[1]))
