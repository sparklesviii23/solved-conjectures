"""Adversarial kill-test (floating point): minimise a lock value over k-ray sets with kappa*(Q) <= cap.
argv: k, cap, evals, mode (lock = unrestricted k-label lock | lib = explicit polar-triple + pair bases | anch = lib + anchored bases | tilt = lib + tilted-pair bases), [restarts]."""
import sys, json, glob
import numpy as np
from lock import Lock, hesse
from kappa import kappa_star
from pullback import library_value
from lib56 import bases56
from rules import anchored, tilted_pairs
from game import value
K = int(sys.argv[1]); CAP = float(sys.argv[2]); EV = int(sys.argv[3]); MODE = sys.argv[4]; REST = int(sys.argv[5]) if len(sys.argv) > 5 else 2
def conf(x):
    X = (x[:3*K] + 1j*x[3*K:]).reshape(K, 3); n = np.linalg.norm(X, axis=1)
    return None if n.min() < 1e-6 else X/n[:, None]
def pk(R): return np.r_[R.real.ravel(), R.imag.ravel()]
def seeds():
    rng = np.random.default_rng(11); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); out = []; H = hesse()
    pad = lambda R: np.vstack([R, g(K - len(R), 3)]) if len(R) < K else R
    if K == 7: subs = [[0, 1, 2, 3, 4, 5, 6], [0, 1, 3, 4, 5, 7, 8]]
    else: subs = [[0, 1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7, 8]]
    for s in subs: out.append(("Hesse %d-subset %s" % (K, "".join(map(str, s))), H[s])); out.append(("Hesse %d-subset %s (b)" % (K, "".join(map(str, s))), H[s]))
    for r in sorted(json.load(open("../qutrit-dstar-and-k7/lib56_adv_2.0.json")), key=lambda r: r["v"])[:4]:
        x = np.array(r["x"]); out.append(("lib56 failing point %.4f" % r["v"], pad((x[:21] + 1j*x[21:]).reshape(7, 3))))
    six = []
    for f in sorted(glob.glob("../qutrit-k6-bridge-proof/killtest_*.json")): six += [r for r in json.load(open(f)) if r.get("v") is not None]
    for r in sorted(six, key=lambda r: r["v"])[:2]:
        x = np.array(r["x"]); out.append(("k6 minimiser %.4f + rays" % r["v"], pad((x[:18] + 1j*x[18:]).reshape(6, 3))))
    out.append(("random", None)); out.append(("random (b)", None))
    return out
def run(j):
    import cma
    rng = np.random.default_rng(7000 + j); name, R0 = seeds()[j]; L = Lock(K) if MODE == "lock" else None
    g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    def val(R):
        if MODE == "lock": return L.best(R, lo=0.5, hi=1.0, steps=12)[0]
        if MODE == "lib": return library_value(R, bases56(R))
        if MODE == "anch": return value(R, bases56(R) + anchored(R), steps=12, lo=0.5)
        if MODE == "tilt": return value(R, bases56(R) + tilted_pairs(R), steps=12, lo=0.5)
    def f(x):
        R = conf(x)
        if R is None: return 9.
        kv = kappa_star(R)[0]
        if not np.isfinite(kv): return 9.
        if kv > CAP + 1e-6: return 2. + min(kv - CAP, 5.)
        return val(R)
    def start(rep):
        for t in range(400):
            if R0 is None or t > 200:
                G = g(K, 3); w, V = np.linalg.eigh(G.conj().T @ G); X = G @ (V*w**-.5) @ V.conj().T + rng.uniform(0, 0.1)*g(K, 3)
            else:
                G = R0 + (0.01 if rep == 0 else 0.04)*g(K, 3); w, V = np.linalg.eigh(G.conj().T @ G); T = G @ (V*w**-.5) @ V.conj().T
                lam = min(1.0, t/80.0); X = (1 - lam)*G/np.linalg.norm(G, axis=1)[:, None] + lam*T/np.linalg.norm(T, axis=1)[:, None]
            s = pk(X)
            if f(s) < 2: return s
        return None
    best = (9., None)
    if R0 is not None and len(R0) == K:
        s0 = pk(R0/np.linalg.norm(R0, axis=1)[:, None]); v0 = f(s0)
        if v0 < 2: best = (float(v0), s0.tolist())
    for rep in range(REST):
        s = start(rep)
        if s is None: continue
        es = cma.CMAEvolutionStrategy(s, 0.03, {'seed': 100*j + rep + 1, 'verbose': -9, 'maxfevals': EV, 'popsize': 14}); es.optimize(f)
        if es.result.fbest < best[0]: best = (float(es.result.fbest), es.result.xbest.tolist())
    if best[1] is None: return dict(name=name, v=None)
    R = conf(np.array(best[1])); out = dict(name=name, v=best[0], kstar=float(kappa_star(R)[0]), x=best[1])
    if MODE != "lock": out["unrestricted"] = float(Lock(K).best(R, lo=0.5, hi=1.0, steps=14)[0])
    return out
if __name__ == "__main__":
    from multiprocessing import Pool
    n = len(seeds())
    with Pool(min(n, 11)) as p: out = p.map(run, range(n))
    for r in sorted(out, key=lambda r: r["v"] if r["v"] is not None else 9):
        print("k %d cap %.2f %s  seed %-34s " % (K, CAP, MODE, r["name"]) + ("no feasible start" if r["v"] is None else "min value %.5f  (kappa* %.4f)%s" % (r["v"], r["kstar"], "  unrestricted there %.5f" % r["unrestricted"] if "unrestricted" in r else "")), flush=True)
    json.dump(out, open("kill_k%d_%s_%s.json" % (K, sys.argv[2], MODE), "w"))
