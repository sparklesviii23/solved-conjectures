"""Float final audit using the frame quartic itself and an unpadded outer cost master."""
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np
from alignment import (COST,FRAME,HERE,SIZES,FixedFrame,axis_row,separate,frame,
                       lift,hamiltonian,perp_basis,check_parseval,trine_flag,flagged_tetrahedron)
from polish_cut import lower_bound
from sweep import axis_search,geometry,cay_objective

def run(n):
    rng=np.random.default_rng(128853+n)
    w=json.loads((HERE/f'witness{n}.json').read_text())['winners']
    flags=trine_flag() if n==4 else flagged_tetrahedron()
    base=np.sqrt(flags[0])[:,None]*flags[1]
    while len(base)<n:
        i=np.argmax(np.linalg.norm(base,axis=1));base[i]/=np.sqrt(2);base=np.vstack([base,base[i]])
    starts=[base]
    for k in ('frame G1','frame Core-4'):
        row=w[k]
        starts.append(np.sqrt(row['c'])[:,None]*(np.array(row['re'])+1j*np.array(row['im'])))
    def direct(c,R):
        return hamiltonian(c,R,np.eye(3)-R[:,:,None]*R[:,None,:].conj())
    def evaluate(c,R,origin):
        if axis_search(c,R)<FRAME:
            return
        V=np.array([perp_basis(r) for r in R])
        for kind in ('G1','Core-4'):
            model=FixedFrame(c,R,kind,V)
            y=model.solve([])
            if y is None:
                continue
            v=1-3*model.value(y)
            key='frame '+kind
            if v>=w[key]['v']:
                continue
            H=direct(c,R)
            lo=lower_bound(H)
            if lo>FRAME:
                w[key]=dict(status='float',c=c.tolist(),re=R.real.tolist(),im=R.imag.tolist(),
                           y=y.tolist(),v=v,origin=origin,frame_lower=geometry(c,R)[0],
                           axis_multistart_upper=axis_search(c,R),axis_sdp_lower=lo)
    for rep in range(5):
        d=(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))/np.sqrt(n)
        lo,hi=0.,.04
        while hi<3 and axis_search(*frame(base+hi*d))<FRAME+2e-6:
            hi*=1.6
        for _ in range(20):
            mid=(lo+hi)/2
            if axis_search(*frame(base+mid*d))<FRAME+2e-6:
                lo=mid
            else:
                hi=mid
        evaluate(*frame(base+hi*d),f'direct frame boundary {rep}')
    for j in range(20):
        d=(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))/np.sqrt(n)
        row=w['frame '+('G1' if j%2==0 else 'Core-4')]
        G=np.sqrt(row['c'])[:,None]*(np.array(row['re'])+1j*np.array(row['im']))
        evaluate(*frame(G+(.004+.003*(j%3))*d),f'direct frame search {j}')
    for key,row in w.items():
        c=np.array(row['c'])
        R=np.array(row['re'])+1j*np.array(row['im'])
        y=np.array(row['y'])
        V=np.array([perp_basis(r) for r in R])
        kind=key.split()[1]
        assert check_parseval(c,R)<1e-10 and abs(2*c@y[:,0]-1)<1e-8
        assert np.min(y[:,0]-np.linalg.norm(y[:,1:],axis=1))>-1e-9
        if kind=='CAY':
            obj=cay_objective(c,R)(y)
        else:
            model=FixedFrame(c,R,kind,V)
            obj=model.value(y)
            cuts=[axis_row(c,R,V,z) for z in R] if key.startswith('cost') else []
            starts=np.vstack([R,rng.normal(size=(64,3))+1j*rng.normal(size=(64,3))])
            for _ in range(70):
                outer=model.solve(cuts,threshold=COST)
                assert outer is not None
                if not cuts or model.dual_upper-obj<2e-7:
                    break
                a,f=separate(hamiltonian(c,R,lift(R,outer)),starts)
                if a>=COST-2e-9:
                    break
                cuts.append(axis_row(c,R,V,f))
            row['outer_cost_upper']=float(model.dual_upper)
            assert model.dual_upper>obj-1e-7
        assert abs(1-3*obj-row['v'])<2e-7
        row['trace_max']=float(2*max(y[:,0]))
    (HERE/f'final{n}.json').write_text(json.dumps(dict(status='float',winners=w),allow_nan=False))
    print('float',n,{k:round(d['v'],8) for k,d in w.items()},flush=True)

if __name__=='__main__':
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(run,SIZES))
