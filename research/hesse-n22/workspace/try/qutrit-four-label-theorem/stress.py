"""Stage 1 (floating point): try to break 'some triple or four-subset passes at 3/4' on nasty nine-ray cones.
Objective g = max over the 84 triples and 126 four-subsets of the lock margin at v = 3/4 (eps in
tau t_i I - K_i N_i K_i >= eps I). g < 0 would mean every triple and four-subset fails. argv: evals."""
import sys, json
from itertools import combinations
from pathlib import Path
import numpy as np
from lock import Lock, hesse
root = Path(__file__).resolve().parents[1]
_L = {}
def margin(R, S, v=0.75):
    k = len(S)
    if k not in _L: _L[k] = Lock(k)
    L = _L[k]; L.prepare(R[list(S)]); sol = L.solve((1 - v)/3)
    return sol.x[L.ie] if str(sol.status) in ("Solved", "AlmostSolved") else -1.0
def g(R, v=0.75):
    return max(max(margin(R, S, v) for S in combinations(range(9), 3)), max(margin(R, S, v) for S in combinations(range(9), 4)))
def rays(x):
    X = (x[:27] + 1j*x[27:]).reshape(9, 3); w, V = np.linalg.eigh(X.conj().T @ X)
    if w[0] < 1e-12: return None
    Y = X @ (V*w**-.5) @ V.conj().T; n = np.linalg.norm(Y, axis=1)
    return None if n.min() < 1e-7 else Y/n[:, None]
def sic(t):
    W = np.exp(2j*np.pi/3); f = np.array([0, 1, -np.exp(1j*t)])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    return np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
KINDS = ["reducible split", "three-pair collision", "extreme weights", "real random", "real clustered", "phased SIC", "Hesse", "two-pair record"]
def start(kind, rng):
    gg = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    if kind == "reducible split":
        r = np.array(json.load(open(root/"qutrit-clock-84-test"/"search"/"reducible-best.json"))["rays"]); return (r[..., 0] + 1j*r[..., 1]).reshape(9, 3) + 0.01*gg(9, 3), 0.05
    if kind == "three-pair collision": return np.load(root/"qutrit-d2-global"/"candidate_three_pair.npy") + 0.01*gg(9, 3), 0.05
    if kind == "extreme weights": return gg(9, 3)*np.array([1, 1, 1, 1, 1, 0.03, 0.03, 0.03, 0.03])[:, None], 0.08
    if kind == "real random": return rng.normal(size=(9, 3)) + 0.003*gg(9, 3), 0.1
    if kind == "real clustered": c = rng.normal(size=(5, 3)); return c[[0, 0, 1, 1, 2, 2, 3, 3, 4]] + 0.05*rng.normal(size=(9, 3)) + 0.003*gg(9, 3), 0.08
    if kind == "phased SIC": return sic(np.pi/9) + 0.03*gg(9, 3), 0.05
    if kind == "Hesse": return hesse() + 0.03*gg(9, 3), 0.04
    return np.load(root/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy") + 0.01*gg(9, 3), 0.05
def run(j):
    import cma
    kind = KINDS[j]
    try:
        rng = np.random.default_rng(900+j); X, sig = start(kind, rng); x0 = np.r_[X.real.ravel(), X.imag.ravel()]
        f = lambda x: (lambda R: 2. if R is None else g(R))(rays(x))
        es = cma.CMAEvolutionStrategy(x0, sig, {'seed': j+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 14}); es.optimize(f)
        R = rays(es.result.xbest); G = abs(R.conj() @ R.T); np.fill_diagonal(G, 0)
        return dict(kind=kind, start=float(f(x0)), g=float(es.result.fbest), maxpair=float(G.max()), x=es.result.xbest.tolist())
    except Exception as e:
        return dict(kind=kind, error=repr(e))
if __name__ == "__main__":
    from multiprocessing import Pool
    out = []
    with Pool(8) as p:
        for r in p.imap_unordered(run, range(len(KINDS))):
            out.append(r)
            print("%-22s" % r["kind"], "FAILED "+r["error"] if "error" in r else "start %+.5f -> min margin %+.5f   max pair overlap %.4f" % (r["start"], r["g"], r["maxpair"]), flush=True)
            json.dump(out, open("stress.json", "w"))
