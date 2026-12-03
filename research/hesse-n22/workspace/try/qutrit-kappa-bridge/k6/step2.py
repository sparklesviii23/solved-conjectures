"""Step 2 (floating point): maximise over nine-ray cones the smallest kappa*(Q) among k-subsets.
argv: k, evals, mode ('all' or 'noblue': cones with a blue triple, all amplitudes <= (sqrt 88 - 1)/24, are excluded)."""
import sys, json
from itertools import combinations
from pathlib import Path
import numpy as np
from lock import hesse, Lock
from kappa import kappa_star
K = int(sys.argv[1]); MODE = sys.argv[3] if len(sys.argv) > 3 else "all"
T0 = (np.sqrt(88) - 1)/24; SUB = list(combinations(range(9), K)); TR = np.array(list(combinations(range(9), 3)))
root = Path(__file__).resolve().parents[1]
def rays(x):
    X = (x[:27] + 1j*x[27:]).reshape(9, 3); w, V = np.linalg.eigh(X.conj().T @ X)
    if w[0] < 1e-12: return None
    Y = X @ (V*w**-.5) @ V.conj().T; n = np.linalg.norm(Y, axis=1)
    return None if n.min() < 1e-7 else Y/n[:, None]
def minkappa(R):
    best = (np.inf, None)
    for S in SUB:
        kv = kappa_star(R[list(S)])[0]
        if kv < best[0]: best = (kv, S)
    return best
def blue(R):
    A = abs(R.conj() @ R.T); m = np.maximum(np.maximum(A[TR[:, 0], TR[:, 1]], A[TR[:, 0], TR[:, 2]]), A[TR[:, 1], TR[:, 2]])
    return m.min()                                   # <= T0 means a blue triple exists
def obj(x):
    R = rays(x)
    if R is None: return 0.
    if MODE == "noblue":
        b = blue(R)
        if b <= T0: return -(1.0 - (T0 - b))          # penalised: pushes away from blue triples
    return -min(minkappa(R)[0], 50.)
def sic(t):
    W = np.exp(2j*np.pi/3); f = np.array([0, 1, -np.exp(1j*t)])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    return np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
KINDS = ["Hesse", "phased SIC", "reducible", "two-pair", "real", "best", "random", "best"] if MODE != "polish" else ["Hesse", "Hesse", "phased SIC", "best", "best", "best", "random", "random"]
def start(kind, rng):
    g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    if kind == "best":
        if MODE == "polish":
            prev = max((r for r in json.load(open("step2_k%d_all.json" % K)) if "worst" in r), key=lambda r: r["worst"]); x = np.array(prev["x"]); return (x[:27] + 1j*x[27:]).reshape(9, 3) + 0.01*g(9, 3)
        return np.load("worst_cone_k5.npy") + 0.02*g(9, 3)
    if kind == "Hesse": return hesse() + (0.01 if MODE == "polish" else 0.05)*g(9, 3)
    if kind == "phased SIC": return sic(np.pi/9) + 0.05*g(9, 3)
    if kind == "reducible":
        r = np.array(json.load(open(root/"qutrit-clock-84-test"/"search"/"reducible-best.json"))["rays"]); return (r[..., 0] + 1j*r[..., 1]).reshape(9, 3) + 0.03*g(9, 3)
    if kind == "two-pair": return np.load(root/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy") + 0.03*g(9, 3)
    if kind == "real": return rng.normal(size=(9, 3)) + 0.01*g(9, 3)
    if kind == "extreme weights": return g(9, 3)*np.array([1, 1, 1, 1, 1, 0.03, 0.03, 0.03, 0.03])[:, None]
    return g(9, 3)
def run(j):
    import cma
    try:
        rng = np.random.default_rng(40+j); X = start(KINDS[j], rng); x0 = np.r_[X.real.ravel(), X.imag.ravel()]
        es = cma.CMAEvolutionStrategy(x0, 0.03 if MODE == 'polish' else 0.1, {'seed': j+1, 'verbose': -9, 'maxfevals': int(sys.argv[2]), 'popsize': 16}); es.optimize(obj)
        R = rays(es.result.xbest); mk, S = minkappa(R); G = abs(R.conj() @ R.T); np.fill_diagonal(G, 0)
        return dict(kind=KINDS[j], start=float(-obj(x0)), worst=float(mk), subset=list(S), blue=float(blue(R)), maxpair=float(G.max()), x=es.result.xbest.tolist())
    except Exception as e:
        return dict(kind=KINDS[j], error=repr(e))
if __name__ == "__main__":
    from multiprocessing import Pool
    H = hesse(); print("Hesse: min kappa* over %d-subsets = %.4f" % (K, minkappa(H)[0]), flush=True)
    with Pool(8) as p: out = p.map(run, range(len(KINDS)))
    for r in out:
        print("%-16s" % r["kind"], "FAILED "+r["error"] if "error" in r else "start %.4f -> max over cones of min kappa* = %.4f  (smallest triple max-amplitude %.4f, max pair overlap %.4f)" % (r["start"], r["worst"], r["blue"], r["maxpair"]), flush=True)
    json.dump(out, open("step2_k%d_%s.json" % (K, MODE), "w"))
