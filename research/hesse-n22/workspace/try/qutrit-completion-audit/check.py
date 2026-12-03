"""Numerical fixed-ray completion of the top isolated rows of the recovered G2 witness."""
import json, sys, warnings
from pathlib import Path
import cvxpy as cp
import numpy as np
from scipy.linalg import null_space
out=Path(__file__).resolve().parent
sys.path.insert(0,str(Path.home()/'.gemini/antigravity/brain/58b2795f-e44a-4123-8409-43c381cac4cc/scratch'))
import torture_D3_D2 as td
import test_full_arsenal_lp as fa
import test_eqP_lp as eq
src=np.load(out/'support.npz')
I=np.eye(3)
report=[]
saved={}
for rank in range(1,16):
    c,R,Y=(src[f'{rank}_{k}'] for k in ('c','R','Y'))
    if len(c)!=3: continue
    rem=I-np.einsum('u,up,uq->pq',c,R,R.conj())
    ev,U=np.linalg.eigh(rem)
    assert ev.min()>-1e-8
    sqrt=(U*np.sqrt(ev.clip(0)))@U.conj().T
    # A necessary bound on the unnormalized total cost carried by the omitted rays.
    budget=(10*(3-c.sum())*Y.trace(axis1=1,axis2=2)-12*np.einsum('uij,ji->u',Y,rem)).real.min()
    rng=np.random.default_rng(600+rank)
    candidates=[]
    for trial in range(3):
        q=np.linalg.qr(rng.normal(size=(6,3))+1j*rng.normal(size=(6,3)))[0]
        V=q@sqrt.T
        w=(abs(V)**2).sum(1)
        if w.max()>td.C_MAX: continue
        r=V/np.sqrt(w)[:,None]
        cf=np.r_[c,w]; rf=np.vstack([R,r])
        assert np.max(abs(np.einsum('i,ip,iq->pq',cf,rf,rf.conj())-I))<1e-8
        costs=[cp.Constant(a) for a in Y]
        margin=cp.Variable()
        cons=[]
        for ray in r:
            basis=null_space(ray.conj()[None])
            z=cp.Variable((2,2),hermitian=True)
            cons.append(z>>0)
            costs.append(basis@z@basis.conj().T)
        traces=[cp.real(cp.trace(y)) for y in costs]
        for i in range(len(cf)):
            for j in range(len(cf)):
                if i==j or max(i,j)<len(c): continue
                cons.append(costs[j]-costs[i]+((10*traces[i]-traces[j])/12-margin)*I >> 0)
        prob=cp.Problem(cp.Maximize(margin),cons)
        prob.solve(solver='CLARABEL')
        if margin.value is None: continue
        yf=np.array([v.value for v in costs])
        yf/=cf@yf.trace(axis1=1,axis2=2).real
        _,pair=eq.min_eq_P(yf)
        new=(np.maximum.outer(np.arange(len(cf)),np.arange(len(cf)))>=len(c)) & (~np.eye(len(cf),dtype=bool))
        slack=float(pair[new].min())
        valid=fa.check_all_gates(cf,rf,yf)
        _,mat,pr,*_=td.deg1_rows_pairmerged(cf,rf,yf,single_top=False)
        loss=float(pr@mat[:,-1])
        candidates.append(dict(trial=trial,new_margin=slack,all_pair_margin=eq.min_eq_P(yf)[0],all_gates=bool(valid),full_G2_loss=loss))
        for key,a in zip(('c','R','Y'),(cf,rf,yf)): saved[f'{rank}_{trial}_{key}']=a
        if slack>1e-6: break
    best=max(candidates,key=lambda v:v['new_margin']) if candidates else None
    report.append(dict(rank=rank,remaining_cost_upper=budget,layouts=candidates,best=best))
    (out/'completion.json').write_text(json.dumps(report,indent=2))
    print(rank,budget,best,flush=True)
np.savez_compressed(out/'layouts.npz',**saved)
