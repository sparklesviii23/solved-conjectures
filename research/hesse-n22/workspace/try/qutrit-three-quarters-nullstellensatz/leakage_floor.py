"""Global floor (floating point) of the polar-triple leakage ansatz over nine-ray contact frames with arbitrary
positive weights. Rays are the normalised rows of a 9x3 isometry, so sum_i c_i P_i = I with c_i = |row_i|^2.
argv: evals."""
import sys, json
from pathlib import Path
import numpy as np
from leakage_ansatz import ansatz_value
root = Path(__file__).resolve().parents[1]
KINDS = ["hesse", "random", "random", "two-pair record", "near-reducible", "clustered", "weights", "real"]
def rows(x):
    X = (x[:27] + 1j*x[27:]).reshape(9, 3)
    w, V = np.linalg.eigh(X.conj().T @ X)
    if w[0] < 1e-10: return None
    return X @ (V*w**-.5) @ V.conj().T
def f(x):
    Y = rows(x)
    if Y is None: return 2.
    n = np.linalg.norm(Y, axis=1)
    if n.min() < 1e-3: return 2.                     # a ray of vanishing weight is not a contact
    try: return ansatz_value(Y/n[:, None])
    except Exception: return 2.
def start(kind, rng):
    g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    W = np.exp(2j*np.pi/3); fv = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Zm = np.diag([1, W, W*W])
    H = np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Zm, b) @ fv for a in range(3) for b in range(3)])
    if kind == "hesse": return H + 0.1*g(9, 3)
    if kind == "two-pair record": return np.load(root/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy") + 0.02*g(9, 3)
    if kind == "near-reducible":
        r = np.array(json.load(open(root/"qutrit-clock-84-test"/"search"/"reducible-best.json"))["rays"]); return (r[..., 0] + 1j*r[..., 1]).reshape(9, 3) + 0.02*g(9, 3)
    if kind == "clustered": c = g(5, 3); return c[[0, 0, 1, 1, 2, 2, 3, 3, 4]] + 0.1*g(9, 3)
    if kind == "weights": return H*rng.uniform(0.3, 1.7, size=(9, 1)) + 0.05*g(9, 3)
    if kind == "real": return rng.normal(size=(9, 3)) + 0.01*g(9, 3)
    return g(9, 3)
def run(j):
    import cma
    try:
        rng = np.random.default_rng(40+j); X = start(KINDS[j], rng); x0 = np.r_[X.real.ravel(), X.imag.ravel()]
        es = cma.CMAEvolutionStrategy(x0, 0.12, {'seed': j+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 16}); es.optimize(f)
        Y = rows(es.result.xbest); n = np.linalg.norm(Y, axis=1); G = abs((Y/n[:, None]).conj() @ (Y/n[:, None]).T); np.fill_diagonal(G, 0)
        return dict(kind=KINDS[j], start=float(f(x0)), v=float(es.result.fbest), weights=np.round(n**2, 3).tolist(), maxpair=float(G.max()), x=es.result.xbest.tolist())
    except Exception as e:
        return dict(kind=KINDS[j], error=repr(e))
if __name__ == "__main__":
    from multiprocessing import Pool
    out = []
    with Pool(8) as p:
        for r in p.imap_unordered(run, range(len(KINDS))):
            out.append(r)
            print(r["kind"], "FAILED "+r["error"] if "error" in r else "start %.5f -> min %.5f  weights %s  max pair overlap %.4f" % (r["start"], r["v"], r["weights"], r["maxpair"]), flush=True)
            json.dump(out, open("leakage_floor.json", "w"))
