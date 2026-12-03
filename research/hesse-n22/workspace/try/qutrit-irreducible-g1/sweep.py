"""Finite joint adversary. Run with one BLAS thread per worker."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "qutrit-core4-proof"))
from core import solve2
from pg import SIG, frame, flagged_tetrahedron, trine_flag, check_parseval, gurvits, perp_basis

CUTS = (0., 43253/1586506, .05, .08)
SIZES = (4, 5, 6, 7, 8, 9, 10, 12)


def geometry(c, R):
    n = len(c)
    A = (R[:, :, None] * R[:, None, :]).reshape(n, 9)
    spec = np.linalg.eigvalsh(A.conj().T @ (c[:, None]*A))[-6:]
    B = (R[:, :, None]*R[:, None, :].conj() - np.eye(3)/3).reshape(n, 9)
    lam = np.linalg.eigvalsh(B.conj().T @ (c[:, None]*B))[-1]
    lower = max(0., 1-spec[-1], 2*(1-lam)/3)
    return lower, spec


def axis_search(c, R):
    rng = np.random.default_rng(128)
    V = np.vstack([R, rng.normal(size=(24, 3))+1j*rng.normal(size=(24, 3))])
    for _ in range(120):
        V /= np.linalg.norm(V, axis=1)[:, None]
        ip = V @ R.conj().T
        V = ((c*abs(ip)**2)*ip) @ R
    V /= np.linalg.norm(V, axis=1)[:, None]
    costs = 1-abs(V @ R.conj().T)**4 @ c
    return float(min(costs))


def physical(c, y):
    y = y.copy()
    y[:, 0] = np.maximum(y[:, 0], np.linalg.norm(y[:, 1:], axis=1))
    return y / (2*c @ y[:, 0])


def cay_objective(c, R):
    T, w, _ = gurvits(c, R)
    T = np.array(T)
    u, _, vh = np.linalg.svd(R[T].transpose(0, 2, 1))
    U = u @ vh
    V = np.array([perp_basis(r) for r in R])[T]
    B = V.conj().swapaxes(-2,-1) @ U[:,None]
    H = np.einsum("tsip,mij,tsjq->tsmpq", B.conj(), SIG, B)
    idx = np.arange(3)
    def cost(y):
        Z = np.einsum("tsm,tsmpq->tspq", y[T], H)
        G = np.stack([Z[:,i,:,i] for i in idx], axis=2)
        om = G-G.conj().transpose(0,2,1)
        oms = om[:,None]
        C = oms @ Z - Z @ oms
        curvature = (oms @ C - C @ oms)[:,idx,idx,idx].real.sum(1)
        g = (abs(om)**2).sum((1,2))
        lam = (y[:,0]+np.linalg.norm(y[:,1:],axis=1))[T].max(1)
        step = np.divide(1., (1+np.sqrt(2))*lam, out=np.zeros_like(lam), where=lam>1e-14)
        np.divide(g,curvature,out=step,where=curvature>1e-14)
        A = om * (step/2)[:,None,None]
        Uc = np.linalg.solve(np.eye(3)+A, np.eye(3)-A)
        value = np.einsum("tpa,tapq,tqa->t", Uc.conj(), Z, Uc).real
        return float(w @ np.minimum(value, Z[:,idx,idx,idx].real.sum(1)))
    return cost


def evaluate(G, rng):
    c,R = frame(G, cmin=0.)
    assert len(c)==len(G) and check_parseval(c,R)<1e-9
    lo,spec = geometry(c,R)
    ans = {}
    seeds = []
    for kind in ("F1","G1","Core-4"):
        r,y = solve2(c,R,kind,tol=1e-9)
        if y is None:
            raise RuntimeError(f"Unsolved {kind}")
        y = physical(c,y)
        seeds.append(y)
        ans[kind] = [1-3*r, y.tolist()]
    cay = cay_objective(c,R)
    y = max(seeds,key=cay)
    best = cay(y)
    for it in range(16):
        z = rng.normal(size=y.shape)
        z[:,0] = np.linalg.norm(z[:,1:],axis=1)+z[:,0]**2
        z = physical(c,z)
        if it%2:
            z = physical(c, y + rng.normal(size=y.shape)*np.max(y[:,0])*.08)
        a = minimize_scalar(lambda a:-cay((1-a)*y+a*z),bounds=(0,1),method='bounded',options={'maxiter':12})
        for step in (a.x,1.):
            mix = (1-step)*y+step*z
            val = cay(mix)
            if val>best:
                best,y = val,mix
    ans["CAY"] = [1-3*best, y.tolist()]
    return dict(c=c.tolist(),re=R.real.tolist(),im=R.imag.tolist(),M2=spec.tolist(),
                lower=lo,axis=axis_search(c,R),rules=ans)


def run_size(n):
    rng = np.random.default_rng(120200+n)
    noise = lambda: rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
    c,R = trine_flag() if n==4 else flagged_tetrahedron()
    base = np.sqrt(c)[:,None]*R
    while len(base)<n:
        i = np.argmax(np.linalg.norm(base,axis=1))
        base[i] /= np.sqrt(2)
        base = np.vstack([base,base[i]])
    raw = json.loads((HERE.parent/'qutrit-parseval-gurvits/joint_G1.json').read_text())
    m = min(n,9)
    seed = max((d for d in raw if d['n']==m),key=lambda d:d['r'])
    x = np.array(seed['x'])
    a,b = np.split(x,2)
    c,R = frame((a+1j*b).reshape(m,3))
    prev = np.sqrt(c)[:,None]*R
    if n>m:
        prev = np.vstack([prev,.03*noise()[m:]])
    rows = []
    def add(G):
        rec = evaluate(G,rng)
        rows.append(rec)
        return rec
    for start in (base,prev):
        add(start)
        for rep in range(3):
            direction = noise()/np.sqrt(n)
            for cut in CUTS[1:]:
                # Find a feasible point on a perturbation ray, then bisect locally.
                l,h = 0.,.04
                while geometry(*frame(start+h*direction))[0] < cut+2e-6 and h<4:
                    l,h = h,h*1.6
                if geometry(*frame(start+h*direction))[0]<cut+2e-6:
                    continue
                for _ in range(22):
                    mid = (l+h)/2
                    if geometry(*frame(start+mid*direction))[0] >= cut+2e-6:
                        h=mid
                    else:
                        l=mid
                add(start+h*direction)
    add(noise())
    # Feasible local proposals around incumbents for each rule and cut.
    for cut in CUTS:
        for kind in ("G1","CAY","Core-4","F1"):
            eligible = [r for r in rows if r['lower']>=cut]
            if not eligible:
                continue
            best = min(eligible,key=lambda r:r['rules'][kind][0])
            G = np.sqrt(best['c'])[:,None]*(np.array(best['re'])+1j*np.array(best['im']))
            for _ in range(2):
                new = G + (.012 if cut else .003)*noise()/np.sqrt(n)
                if geometry(*frame(new))[0]>=cut:
                    add(new)
    path = HERE/f'n{n}.json'
    path.write_text(json.dumps(rows,allow_nan=False))
    print(n,len(rows),flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--sizes',nargs='+',type=int,default=SIZES)
    args = parser.parse_args()
    with ProcessPoolExecutor(args.workers) as pool:
        list(pool.map(run_size,args.sizes))
