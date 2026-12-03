"""Float cutting-plane and frame search, S=1. The axis oracle is multistart."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import minimize, minimize_scalar
import clarabel
from sweep import (HERE, SIZES, frame, trine_flag, flagged_tetrahedron, geometry,
                   cay_objective, physical, perp_basis, SIG, gurvits, check_parseval)
from core import branches
from pg import lift

COST = 43253 / 4759518
FRAME = 43253 / 15865060
PAD = 2e-6
RULES = ('G1', 'Core-4', 'CAY')


def axis_row(c, R, V, f):
    u = V.conj().transpose(0, 2, 1) @ f
    return (c * abs(R.conj() @ f)**2)[:, None] * np.einsum('ni,mij,nj->nm', u.conj(), SIG, u).real


def hamiltonian(c, R, Y):
    P = R[:, :, None] * R[:, None, :].conj()
    return np.einsum('n,nij,nab->iajb', c, P, Y).reshape(9, 9)


def separate(H, starts):
    """Minimize the quartic on complex projective space from several basins."""
    V = starts.copy()
    V /= np.linalg.norm(V, axis=1)[:, None]
    def data(V):
        u = (V[:, :, None]*V[:, None, :]).reshape(-1, 9)
        hu = (u @ H.T).reshape(-1, 3, 3)
        val = np.einsum('bi,bi->b', u.conj(), hu.reshape(-1, 9)).real
        grad = np.einsum('bij,bj->bi', hu+hu.transpose(0, 2, 1), V.conj())
        return val, grad-2*val[:, None]*V
    for _ in range(18):
        _, grad = data(V)
        V -= grad
        V /= np.linalg.norm(V, axis=1)[:, None]
    val, _ = data(V)
    def fun(x):
        f = x[:3]+1j*x[3:]
        norm = np.linalg.norm(f)
        cost, grad = data((f/norm)[None])
        return cost[0], 2*np.r_[grad[0].real, grad[0].imag]/norm
    chosen = []
    best = (np.inf, None)
    for idx in np.argsort(val):
        f = V[idx]
        if any(abs(np.vdot(f, z))>.97 for z in chosen):
            continue
        chosen.append(f)
        sol = minimize(fun, np.r_[f.real, f.imag], jac=True, method='BFGS',
                       options={'gtol': 2e-9, 'maxiter': 65})
        z = sol.x[:3]+1j*sol.x[3:]
        if sol.fun < best[0]:
            best = sol.fun, z/np.linalg.norm(z)
        if len(chosen)==4:
            break
    return best


class FixedFrame:
    def __init__(self, c, R, kind, V):
        self.c, self.R = c, R
        n = len(c)
        ts, w, _ = gurvits(c, R)
        keep = w>1e-16
        self.T = T = np.array(ts)[keep]
        self.w = w[keep]
        names = ('P01','P02','P12') if kind=='G1' else ('P','L0','L1','L2')
        lin, mats, blocks = [], [], []
        N = 4*n+len(T)
        first = np.zeros(N)
        first[:4*n:4]=2*c
        blocks.append(sparse.csr_matrix(first))
        self.cones = [clarabel.ZeroConeT(1)]
        for i in range(n):
            blocks.append(sparse.csr_matrix((-np.ones(4),(np.arange(4),4*i+np.arange(4))),shape=(4,N)))
            self.cones.append(clarabel.SecondOrderConeT(4))
        for q,t in enumerate(T):
            b = branches(R, t, V, names)
            L, M = [], []
            cols = (4*t[:,None]+np.arange(4)).ravel()
            for name in names:
                l, m = b[name]
                L.append(l)
                M.append(np.zeros((3,3,4)) if m is None else m)
                rows = -l.reshape(1,12) if m is None else -np.vstack([l.ravel(),m.reshape(3,12)])
                dim = len(rows)
                block = sparse.coo_matrix((rows.ravel(),(np.repeat(np.arange(dim),12),np.tile(cols,dim))),shape=(dim,N))
                blocks.append(block+sparse.coo_matrix(([1.],([0],[4*n+q])),shape=(dim,N)))
                self.cones.append(clarabel.NonnegativeConeT(1) if m is None else clarabel.SecondOrderConeT(4))
            lin.append(L)
            mats.append(M)
        self.lin, self.mats = np.array(lin), np.array(mats)
        self.A = sparse.vstack(blocks, format='csc')
        self.obj = np.r_[np.zeros(4*n),-self.w]

    def value(self,y):
        lin = np.einsum('tbim,tim->tb',self.lin,y[self.T])
        g = np.einsum('tbkim,tim->tbk',self.mats,y[self.T])
        return float(self.w @ (lin-np.linalg.norm(g,axis=2)).min(axis=1))

    def solve(self, cuts, threshold=COST+PAD, binary=None):
        A, cones = self.A, self.cones.copy()
        rhs = np.zeros(A.shape[0])
        rhs[0] = 1.
        if len(cuts):
            extra = sparse.hstack([-sparse.csr_matrix(np.reshape(cuts,(len(cuts),-1))),
                                   sparse.csr_matrix((len(cuts),len(self.T)))])
            A = sparse.vstack([A,extra],format='csc')
            rhs = np.r_[rhs,np.full(len(cuts),-threshold)]
            cones.append(clarabel.NonnegativeConeT(len(cuts)))
        if binary is not None:
            extra=sparse.hstack([-sparse.csr_matrix(binary),sparse.csr_matrix((len(binary),len(self.T)))])
            A=sparse.vstack([A,extra],format='csc')
            rhs=np.r_[rhs,np.full(len(binary),-1e-6)]
            cones.append(clarabel.NonnegativeConeT(len(binary)))
        settings = clarabel.DefaultSettings()
        settings.verbose = False
        settings.tol_gap_abs = settings.tol_gap_rel = settings.tol_feas = 2e-9
        sol = clarabel.DefaultSolver(sparse.csc_matrix((len(self.obj),)*2),self.obj,A,rhs,cones,settings).solve()
        self.dual_upper = -sol.obj_val_dual
        if str(sol.status) not in ('Solved','AlmostSolved'):
            return None
        return physical(self.c,np.array(sol.x[:4*len(self.c)]).reshape(-1,4))


def run(n, original=True):
    rng = np.random.default_rng(614230+n)
    source=HERE if original else HERE.parent/'qutrit-irreducible-g1-rerun'
    old = json.loads((source/f'n{n}.json').read_text())
    winners = {}
    counts = dict(frames=0,finite_cuts=0,cay_trials=0,capped=0)
    def noise():
        return (rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))/np.sqrt(n)
    def saved(i):
        d=old[i]
        return np.sqrt(d['c'])[:,None]*(np.array(d['re'])+1j*np.array(d['im']))
    def evaluate(G, origin, checkpoint=None):
        c,R = frame(G,cmin=0)
        assert len(c)==n and check_parseval(c,R)<1e-9
        counts['frames']+=1
        V=np.array([perp_basis(r) for r in R])
        starts=np.vstack([R,np.eye(3),rng.normal(size=(32,3))+1j*rng.normal(size=(32,3))])
        lower=geometry(c,R)[0]
        def record(cut,rule,y,val,axis):
            key=cut+' '+rule
            v=1-3*val
            if key not in winners or v<winners[key]['v']:
                winners[key]=dict(status='float',v=v,c=c.tolist(),re=R.real.tolist(),im=R.imag.tolist(),
                                  y=y.tolist(),axis=float(axis),frame_lower=lower,origin=origin)
        bases=[]
        cuts=[axis_row(c,R,V,f) for f in R]
        oracle=lambda y:separate(hamiltonian(c,R,lift(R,y)),starts)
        for rule in RULES[:2]:
            model=FixedFrame(c,R,rule,V)
            y=model.solve([])
            if y is None:
                continue
            if lower>=FRAME:
                record('frame',rule,y,model.value(y),lower)
            for _ in range(32):
                val,f=oracle(y)
                if val>=COST+PAD/4:
                    bases.append(y)
                    record('cost',rule,y,model.value(y),val)
                    break
                cuts.append(axis_row(c,R,V,f))
                counts['finite_cuts']+=1
                y=model.solve(cuts)
                if y is None:
                    break
            else:
                counts['capped']+=1
        if not bases:
            return
        cay=cay_objective(c,R)
        if checkpoint is not None:
            # Frame whitening may change the QR convention. Recheck all seeds.
            bases.append(physical(c,np.array(checkpoint['rules']['CAY'][1])))
        iso=np.zeros((n,4))
        iso[:,0]=1/6
        bases.append(iso)
        ranked=sorted(((cay(y),i) for i,y in enumerate(bases)),reverse=True)
        for best,i in ranked:
            y=bases[i]
            axis,f=oracle(y)
            if axis>=COST+PAD/4:
                break
            cuts.append(axis_row(c,R,V,f))
        else:
            return
        # Derivative-free constrained line searches, checking each improving candidate
        # on the nonlinear minimizing axis before accepting it.
        for j in range(44):
            z=rng.normal(size=y.shape)
            if j%4:
                scale=(.04,.15,.4)[j%3]*max(y[:,0])
                z=physical(c,y+scale*z)
            else:
                z=physical(c,np.column_stack([np.linalg.norm(z[:,1:],axis=1)+z[:,0]**2,z[:,1:]]))
            rows=np.array(cuts)
            ya=np.einsum('qij,ij->q',rows,y)
            za=np.einsum('qij,ij->q',rows,z)
            bad=za<COST+PAD/2
            hi=min(1.,np.min((ya[bad]-COST-PAD/2)/(ya[bad]-za[bad]))) if np.any(bad) and np.all(ya[bad]>COST+PAD/2) else (0. if np.any(bad) else 1.)
            if hi<1e-7:
                continue
            at=lambda a:cay(y+a*(z-y))
            res=minimize_scalar(lambda a:-at(a),bounds=(0,hi),method='bounded',options={'maxiter':16})
            counts['cay_trials']+=1
            for a in sorted([hi,res.x],key=at,reverse=True):
                zz=y+a*(z-y)
                score=cay(zz)
                if score<=best+1e-11:
                    break
                v,f=oracle(zz)
                if v>=COST+PAD/4:
                    best,y,axis=score,zz,v
                    break
                cuts.append(axis_row(c,R,V,f))
        record('cost','CAY',y,best,axis)
    # Rank every saved frame for each rule; include unrestricted and cut-surviving seeds.
    indices=set()
    for rule in RULES:
        for pool in (range(len(old)),[i for i,d in enumerate(old) if d['lower']>=FRAME]):
            indices.update(sorted(pool,key=lambda i:old[i]['rules'][rule][0])[:2])
    if original:
        for rule in RULES:
            axes=json.loads((HERE/'cuda'/f'axes{n}-{rule}.json').read_text())
            indices.update(sorted(range(len(old)),key=lambda i:old[i]['rules'][rule][0]+3*max(0,COST-axes[i]))[:3])
            passing=[i for i in range(len(old)) if axes[i]>=COST]
            indices.update(sorted(passing,key=lambda i:old[i]['rules'][rule][0])[:2])
    for i in sorted(indices):
        evaluate(saved(i),f'checkpoint {i}',old[i])
    c,R=trine_flag() if n==4 else flagged_tetrahedron()
    base=np.sqrt(c)[:,None]*R
    while len(base)<n:
        i=np.argmax(np.linalg.norm(base,axis=1))
        base[i]/=np.sqrt(2)
        base=np.vstack([base,base[i]])
    for rep in range(2):
        direction=noise()
        for cut in (FRAME+PAD,.018,.052,.09):
            lo,hi=0.,.03
            while hi<4 and geometry(*frame(base+hi*direction))[0]<cut:
                hi*=1.6
            if geometry(*frame(base+hi*direction))[0]<cut:
                continue
            for _ in range(21):
                mid=(lo+hi)/2
                if geometry(*frame(base+mid*direction))[0]<cut:
                    lo=mid
                else:
                    hi=mid
            evaluate(base+hi*direction,f'boundary {rep} {cut}')
    for key in list(winners):
        for step in (.025,.009):
            w=winners[key]
            start=np.sqrt(w['c'])[:,None]*(np.array(w['re'])+1j*np.array(w['im']))
            evaluate(start+step*noise(),f'adversary {key} {step}')
    if original:
        for key in ('cost G1','frame G1','cost Core-4'):
            for j in range(10):
                w=winners[key]
                start=np.sqrt(w['c'])[:,None]*(np.array(w['re'])+1j*np.array(w['im']))
                evaluate(start+(.018 if j%2 else .006)*noise(),f'local {key} {j}')
    dest=HERE if original else HERE/'rerun-seeds'
    dest.mkdir(exist_ok=True)
    out=dest/f'aligned{n}.json'
    out.write_text(json.dumps(dict(status='float',counts=counts,checkpoint_rows=len(old),seeds=sorted(indices),winners=winners),allow_nan=False))
    print('float',n,counts,{k:round(r['v'],7) for k,r in winners.items()},flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--sizes',nargs='+',type=int,default=SIZES)
    p.add_argument('--workers',type=int,default=4)
    p.add_argument('--rerun-seeds',action='store_true')
    args=p.parse_args()
    with ProcessPoolExecutor(args.workers) as pool:
        list(pool.map(run,args.sizes,[not args.rerun_seeds]*len(args.sizes)))
