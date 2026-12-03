"""Float all-checkpoint replay, constrained CAY SQP, and all-axis dual PSD checks."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
import cvxpy as cp
from alignment import (COST,FRAME,PAD,SIZES,HERE,RULES,hamiltonian,lift,separate,
                       axis_row,physical,perp_basis,FixedFrame,cay_objective)

def lower_bound(H):
    sym=[]
    for i in range(3):
        for j in range(i,3):
            m=np.zeros((3,3)); m[i,j]=m[j,i]=1
            sym.append(m.ravel()/np.linalg.norm(m))
    B=np.array(sym).T
    compressed=B.T@H@B
    # For pure tensors the partial transpose of Q >= 0 has nonnegative expectation.
    q=cp.Variable((9,9),hermitian=True)
    b=cp.Variable()
    pt=cp.partial_transpose(q,[3,3],axis=1)
    problem=cp.Problem(cp.Maximize(b),[q>>0,compressed-B.T@pt@B-b*np.eye(6)>>0])
    problem.solve(solver='CLARABEL',tol_gap_abs=1e-9,tol_feas=1e-9)
    ev,U=np.linalg.eigh(q.value)
    Q=(U*np.maximum(ev,0))@U.conj().T
    trans=Q.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
    return float(np.linalg.eigvalsh(compressed-B.T@trans@B)[0])

def run(n,original=True):
    rng=np.random.default_rng(4110+n)
    dest=HERE if original else HERE/'rerun-seeds'
    source=HERE if original else HERE.parent/'qutrit-irreducible-g1-rerun'
    old=json.loads((source/f'n{n}.json').read_text())
    winners=json.loads((dest/f'aligned{n}.json').read_text())['winners']
    if original:
        for key,w in json.loads((HERE/'rerun-seeds'/f'witness{n}.json').read_text())['winners'].items():
            if w['v']<winners[key]['v']:
                winners[key]=dict(w,origin='rerun-seeds '+w['origin'])
        gpu=HERE/'cuda'/f'cay{n}.json'
        if gpu.exists():
            g=json.loads(gpu.read_text())
            if g is not None and g['v']<winners['cost CAY']['v']:
                d=old[g['record']]
                c=np.array(d['c']); R=np.array(d['re'])+1j*np.array(d['im'])
                y=physical(c,np.array(g['y']))
                score=1-3*cay_objective(c,R)(y)
                if abs(score-g['v'])<1e-6 and lower_bound(hamiltonian(c,R,lift(R,y)))>COST:
                    winners['cost CAY']=dict(status='float',c=d['c'],re=d['re'],im=d['im'],y=y.tolist(),axis=g['axis'],v=score,frame_lower=d['lower'],origin=f"CUDA checkpoint {g['record']}")
    def parse(d):
        return np.array(d['c']),np.array(d['re'])+1j*np.array(d['im'])
    def init(R):
        return np.vstack([R,rng.normal(size=(48,3))+1j*rng.normal(size=(48,3))])
    def form(c,R,rule,y):
        Y=(np.eye(3)-R[:,:,None]*R[:,None,:].conj()) if rule=='frame' else lift(R,y)
        return hamiltonian(c,R,Y)
    for i,d in enumerate(old):
        c,R=parse(d)
        for key in list(winners):
            cut,rule=key.split()
            v,y=d['rules'][rule]
            if v>=winners[key]['v']-1e-9:
                continue
            y=physical(c,np.array(y))
            H=form(c,R,'frame' if cut=='frame' else rule,y)
            axis,_=separate(H,init(R))
            threshold=FRAME if cut=='frame' else COST
            if axis<=threshold+1e-8 or lower_bound(H)<=threshold+1e-9:
                continue
            V=np.array([perp_basis(r) for r in R])
            obj=cay_objective(c,R) if rule=='CAY' else FixedFrame(c,R,rule,V).value
            v=1-3*obj(y)
            if v<winners[key]['v']:
                winners[key]=dict(status='float',v=v,c=d['c'],re=d['re'],im=d['im'],y=y.tolist(),
                                  axis=axis,frame_lower=d['lower'],origin=f'all-checkpoint {i}')
    # Start CAY from the three hardest cost-feasible tuples found for this size.
    for key in ['cost CAY','cost G1','cost Core-4']:
        w=winners[key]
        c,R=parse(w)
        y=np.array(w['y'])
        obj=cay_objective(c,R)
        V=np.array([perp_basis(r) for r in R])
        starts=init(R)
        rows=[axis_row(c,R,V,r).ravel() for r in R]
        sol_y=y
        for _ in range(6):
            axis,f=separate(form(c,R,'CAY',sol_y),starts)
            rows.append(axis_row(c,R,V,f).ravel())
            A=np.array(rows)
            def cone(x):
                z=x.reshape(n,4)
                return z[:,0]-np.linalg.norm(z[:,1:],axis=1)
            def jac(x):
                z=x.reshape(n,4)
                g=np.column_stack([np.ones(n),-z[:,1:]/np.maximum(np.linalg.norm(z[:,1:],axis=1),1e-15)[:,None]])
                j=np.zeros((n,4*n))
                for i in range(n):
                    j[i,4*i:4*i+4]=g[i]
                return j
            norm=np.zeros((n,4))
            norm[:,0]=2*c
            cons=[dict(type='eq',fun=lambda x:norm.ravel()@x-1,jac=lambda x:norm.ravel()),
                  dict(type='ineq',fun=cone,jac=jac),
                  dict(type='ineq',fun=lambda x:A@x-COST-PAD,jac=lambda x:A)]
            res=minimize(lambda x:-obj(x.reshape(n,4)),sol_y.ravel(),constraints=cons,method='SLSQP',
                         options={'ftol':3e-9,'maxiter':35})
            if not np.all(np.isfinite(res.x)):
                break
            sol_y=physical(c,res.x.reshape(n,4))
            axis,_=separate(form(c,R,'CAY',sol_y),starts)
            score=1-3*obj(sol_y)
            if axis>=COST+PAD/4:
                if score<winners['cost CAY']['v'] and lower_bound(form(c,R,'CAY',sol_y))>=COST+1e-8:
                    winners['cost CAY']=dict(w,v=score,y=sol_y.tolist(),axis=axis,origin=f'SQP {key} '+w['origin'])
                break
    for key,w in winners.items():
        cut,rule=key.split()
        c,R=parse(w)
        y=np.array(w['y'])
        H=form(c,R,'frame' if cut=='frame' else rule,y)
        w['axis_sdp_lower']=lower_bound(H)
        w['axis_multistart_upper']=separate(H,init(R))[0]
        assert w['axis_multistart_upper']>=w['axis_sdp_lower']-1e-8
        assert w['axis_sdp_lower']>(FRAME if cut=='frame' else COST), (n,key,w['axis_sdp_lower'])
    (dest/f'witness{n}.json').write_text(json.dumps(dict(status='float',winners=winners),allow_nan=False))
    print('float',n,{k:(round(w['v'],7),round(w['axis_sdp_lower'],8)) for k,w in winners.items()},flush=True)

if __name__=='__main__':
    import sys
    is_original='--rerun-seeds' not in sys.argv
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(run,SIZES,[is_original]*len(SIZES)))
