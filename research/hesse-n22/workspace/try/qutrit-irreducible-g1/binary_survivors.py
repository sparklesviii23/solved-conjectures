"""Float conditional benchmark on tuples passing both their axis cut and all contact-axis binary tests."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
from alignment import (HERE,SIZES,COST,FRAME,PAD,SIG,FixedFrame,axis_row,separate,
                       perp_basis,lift,hamiltonian,cay_objective,physical,frame)
from polish_cut import lower_bound
from sweep import geometry

def binary_rows(c,R,V):
    n=len(c)
    rows=[]
    for i,r in enumerate(R):
        proj=V.conj().transpose(0,2,1)@r
        q=np.einsum('nj,mjk,nk->nm',proj.conj(),SIG,proj).real
        for j in range(n):
            a=np.zeros((n,4))
            a[j,0]+=2*(1-2/12)
            a[i,0]-=2/12
            a[j]-=q[j]
            rows.append(a.ravel())
    return np.array(rows)

def run(n):
    rng=np.random.default_rng(4388+n)
    main=json.loads((HERE/f'final{n}.json').read_text())['winners']
    old=json.loads((HERE/f'n{n}.json').read_text())
    ids=set()
    for rule in ('G1','CAY','Core-4'):
        ids.update(sorted(range(len(old)),key=lambda i:old[i]['rules'][rule][0]+2*max(0,.045-old[i]['axis']))[:3])
    cases=[(w,'final '+k) for k,w in main.items()]
    cases +=[(old[i],f'checkpoint {i}') for i in sorted(ids)]
    winners={}
    def add(key,c,R,y,value,origin,axis_lower,slack):
        v=1-3*value
        if key in winners and winners[key]['v']<=v: return
        winners[key]=dict(status='float',c=c.tolist(),re=R.real.tolist(),im=R.imag.tolist(),
                           y=y.tolist(),v=v,origin=origin,axis_sdp_lower=axis_lower,
                           min_binary_surplus=slack)
    def evaluate(c,R,origin):
        V=np.array([perp_basis(r) for r in R])
        A=binary_rows(c,R,V)
        starts=np.vstack([R,rng.normal(size=(48,3))+1j*rng.normal(size=(48,3))])
        cuts=[axis_row(c,R,V,f) for f in R]
        lower=geometry(c,R)[0]
        if lower<FRAME:
            H=hamiltonian(c,R,np.eye(3)-R[:,:,None]*R[:,None,:].conj())
            if separate(H,starts)[0]>FRAME:
                lower=lower_bound(H)
        seeds=[]
        for kind in ('G1','Core-4'):
            model=FixedFrame(c,R,kind,V)
            y=model.solve([],binary=A)
            if y is None: continue
            if lower>FRAME and min(A@y.ravel())>0:
                add('frame '+kind,c,R,y,model.value(y),origin,lower,float(min(A@y.ravel())))
            for _ in range(35):
                H=hamiltonian(c,R,lift(R,y))
                val,f=separate(H,starts)
                if val>COST+PAD/4:
                    lo=lower_bound(H)
                    if lo>COST and min(A@y.ravel())>0:
                        add('cost '+kind,c,R,y,model.value(y),origin,lo,float(min(A@y.ravel())))
                        seeds.append(y)
                    break
                cuts.append(axis_row(c,R,V,f))
                y=model.solve(cuts,binary=A)
                if y is None: break
        if not seeds: return
        fun=cay_objective(c,R)
        y=max(seeds,key=fun)
        def try_cost(y):
            score=fun(y)
            if 'cost CAY' in winners and 1-3*score>=winners['cost CAY']['v']: return
            lo=lower_bound(hamiltonian(c,R,lift(R,y)))
            slack=float(min(A@y.ravel()))
            if lo>COST and slack>0: add('cost CAY',c,R,y,score,origin,lo,slack)
        try_cost(y)
        norm=np.zeros((n,4));norm[:,0]=2*c
        for _ in range(4):
            E=np.asarray(cuts).reshape(-1,4*n)
            co=[dict(type='eq',fun=lambda x:norm.ravel()@x-1,jac=lambda x:norm.ravel()),
                dict(type='ineq',fun=lambda x:A@x-1e-6,jac=lambda x:A),
                dict(type='ineq',fun=lambda x:E@x-COST-PAD,jac=lambda x:E),
                dict(type='ineq',fun=lambda x:x[::4]-np.linalg.norm(x.reshape(n,4)[:,1:],axis=1))]
            res=minimize(lambda x:-fun(x.reshape(n,4)),y.ravel(),constraints=co,method='SLSQP',
                         options={'ftol':1e-8,'maxiter':24})
            if not np.all(np.isfinite(res.x)): break
            y=physical(c,res.x.reshape(n,4))
            val,f=separate(hamiltonian(c,R,lift(R,y)),starts)
            if val>COST and min(A@y.ravel())>0:
                try_cost(y)
                break
            cuts.append(axis_row(c,R,V,f))
    for w,origin in cases:
        evaluate(np.array(w['c']),np.array(w['re'])+1j*np.array(w['im']),origin)
    for k in list(winners):
        w=winners[k]; G=np.sqrt(w['c'])[:,None]*(np.array(w['re'])+1j*np.array(w['im']))
        c,R=frame(G+.012*(rng.normal(size=G.shape)+1j*rng.normal(size=G.shape))/np.sqrt(n))
        evaluate(c,R,'update '+k)
    assert len(winners)==5
    (HERE/f'binary{n}.json').write_text(json.dumps(dict(status='float',winners=winners),allow_nan=False))
    print('float',n,{k:round(v['v'],7) for k,v in winners.items()},flush=True)

if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:
        list(pool.map(run,SIZES))
