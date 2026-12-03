"""Adversarial test (floating point) of 'some four labels suffice at 3/4'. Minimises over nine-ray cones the
quantity g = max(best triple margin, best 4-subset margin). g < 0 means no triple and no 4-subset works.
argv: evals."""
import sys, json
import numpy as np
from key4 import F, margin
from lock import hesse, Lock
from keyA import frames
KINDS = ["hesse", "hesse", "sic", "relabel_low_frame", "0.74725 frame", "random", "random", "clustered"]
def rays(x):
    X = (x[:27] + 1j*x[27:]).reshape(9, 3); w, V = np.linalg.eigh(X.conj().T @ X)
    if w[0] < 1e-10: return None
    Y = X @ (V*w**-.5) @ V.conj().T; n = np.linalg.norm(Y, axis=1)
    return None if n.min() < 1e-5 else Y/n[:, None]
def g(x):
    R = rays(x)
    if R is None: return 2.
    try: return max(F(R, 3)[0], F(R, 4)[0])
    except Exception: return 2.
def run(j):
    import cma
    try:
        rng = np.random.default_rng(300+j); gg = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); fr = frames(); kind = KINDS[j]
        if kind == "hesse": X = hesse() + 0.05*gg(9, 3); sig = 0.05
        elif kind == "sic":
            W = np.exp(2j*np.pi/3); f = np.array([0, 1, -np.exp(1j*0.2)])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
            X = np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)]) + 0.03*gg(9, 3); sig = 0.05
        elif kind in fr: X = fr[kind] + 0.02*gg(9, 3); sig = 0.06
        elif kind == "clustered": c = gg(5, 3); X = c[[0, 0, 1, 1, 2, 2, 3, 3, 4]] + 0.1*gg(9, 3); sig = 0.1
        else: X = gg(9, 3); sig = 0.12
        x0 = np.r_[X.real.ravel(), X.imag.ravel()]
        es = cma.CMAEvolutionStrategy(x0, sig, {'seed': j+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 14}); es.optimize(g)
        R = rays(es.result.xbest); m5 = F(R, 5)[0] if es.result.fbest < -1e-6 else None
        full = Lock(9).best(R, lo=0.5, hi=1.0, steps=14)[0]
        return dict(kind=kind, start=float(g(x0)), g=float(es.result.fbest), five=None if m5 is None else float(m5), full_lock=float(full), x=es.result.xbest.tolist())
    except Exception as e:
        return dict(kind=KINDS[j], error=repr(e))
if __name__ == "__main__":
    from multiprocessing import Pool
    out = []
    with Pool(8) as p:
        for r in p.imap_unordered(run, range(len(KINDS))):
            out.append(r)
            print(r["kind"], "FAILED "+r["error"] if "error" in r else "start %+.5f -> min g %+.5f | best 5-subset margin there: %s | full lock value there %.5f" % (r["start"], r["g"], r["five"], r["full_lock"]), flush=True)
            json.dump(out, open("key4_attack.json", "w"))
