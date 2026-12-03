"""Phase 1 item 4 (floating point): CMA-ES minimum of the fixed-law visibility under prod D_T^alpha.
argv: evals, alpha."""
import gzip, json, sys, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/"qutrit-partition-lemma"/"search"))
from partition_sdp import PartitionSDP
ALPHA = float(sys.argv[2]); SOLVER = None
def retract(R, it=3000):
    R = R/np.linalg.norm(R, axis=1, keepdims=True)
    for _ in range(it):
        w, V = np.linalg.eigh((R.T @ R.conj())/3)
        if w[0] < 1e-9: return None
        R = R @ ((V*w**-.5) @ V.conj().T).T
        nr = np.linalg.norm(R, axis=1, keepdims=True); R = R/nr
        if abs(nr-1).max() < 1e-12: return R
    return R if abs(nr-1).max() < 1e-8 else None
def value(R, alpha=None):
    global SOLVER
    if SOLVER is None: SOLVER = PartitionSDP()
    try:
        r = SOLVER.solve(R, alpha=ALPHA if alpha is None else alpha, details=True)
        return float(r["v"]) if isinstance(r, dict) else float(r)
    except Exception:
        return np.nan
def f(x):
    R = retract((x[:27]+1j*x[27:]).reshape(9, 3))
    if R is None: return 2.
    v = value(R); return v if np.isfinite(v) else 2.
def starts():
    rows = []
    with gzip.open(here.parent/"qutrit-partition-lemma"/"search"/"descent.jsonl.gz", "rt") as lines:
        for line in lines:
            z = json.loads(line); x = np.array(z["rays"]); rows.append((z["v"], x[..., 0]+1j*x[..., 1]))
    rows.sort(key=lambda r: r[0])
    hes = [r for v, r in rows if abs(v-0.79312844) < 1e-6]
    return rows[0][1], rows[len(rows)//20][1], (hes[0] if hes else rows[-1][1])
def run(seed):
    import cma
    rng = np.random.default_rng(seed); g = lambda *s: rng.normal(size=s)+1j*rng.normal(size=s)
    worst, second, hesse = starts(); kind = seed % 4
    R = [worst+0.01*g(9, 3), hesse+0.05*g(9, 3), second+0.02*g(9, 3), g(9, 3)][kind]
    R = retract(R); x0 = np.r_[R.real.ravel(), R.imag.ravel()]
    es = cma.CMAEvolutionStrategy(x0, 0.05, {'seed': seed+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 20}); es.optimize(f)
    Rb = retract((es.result.xbest[:27]+1j*es.result.xbest[27:]).reshape(9, 3))
    return es.result.fbest, ["worst D1 frame", "Hesse", "low D1 frame", "random"][kind], value(Rb, 1), np.stack((Rb.real, Rb.imag), -1).tolist()
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(8) as p: out = p.map(run, range(8))
    out.sort(key=lambda o: o[0])
    for fv, k, v1, _ in out: print("alpha", ALPHA, "min v", round(fv, 6), "start", k, "| same frame alpha=1:", round(v1, 6), flush=True)
    json.dump([dict(v=o[0], start=o[1], v_alpha1=o[2], rays=o[3]) for o in out], open(here/("d_floor_alpha%s.json" % sys.argv[2]), "w"))
