"""Stage 1 (floating point): CMA-ES minimum of v under prod D_T^alpha from degenerate, colliding and real starts.
argv: evals, alpha."""
import sys, json, gzip
import numpy as np
from common import *
ALPHA = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
arch = here.parent
def saved(name_part):
    for kind in ("descent", "scout"):
        with gzip.open(arch/"qutrit-partition-lemma"/"search"/f"{kind}.jsonl.gz", "rt") as lines:
            for line in lines:
                z = json.loads(line)
                if name_part in z["name"]:
                    x = np.array(z["rays"]); return x[..., 0] + 1j*x[..., 1]
    raise KeyError(name_part)
def start(kind, rng):
    g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s); r = lambda *s: rng.normal(size=s) + 0j
    if kind == "two-pair record": return np.load(arch/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy") + 0.005*g(9, 3), False
    if kind == "joined 0.771": return saved("joined-0.77128") + 0.005*g(9, 3), False
    if kind == "reducible best": return saved("reducible-best") + 0.003*g(9, 3), False
    if kind == "near-coplanar": return saved("near-coplanar-040") + 0.005*g(9, 3), False
    if kind == "three pairs": c = g(6, 3); return c[[0, 0, 1, 1, 2, 2, 3, 4, 5]] + 0.01*g(9, 3), False
    if kind == "four pairs": c = g(5, 3); return c[[0, 0, 1, 1, 2, 2, 3, 3, 4]] + 0.01*g(9, 3), False
    if kind == "triple cluster": c = g(7, 3); return c[[0, 0, 0, 1, 2, 3, 4, 5, 6]] + 0.01*g(9, 3), False
    if kind == "real random": return r(9, 3), True
    if kind == "real clustered": c = r(6, 3); return c[[0, 0, 1, 1, 2, 2, 3, 4, 5]] + 0.02*r(9, 3), True
    if kind == "real three-plane":
        R = np.zeros((9, 3), complex)
        for p in range(3):
            for k in range(3):
                v = rng.normal(size=2); R[3*p+k, [(p+1) % 3, (p+2) % 3]] = v
        return R + 0.02*r(9, 3), True
    if kind == "real, complex search": return r(9, 3) + 1e-3*g(9, 3), False
    return g(9, 3), False
KINDS = ["two-pair record", "joined 0.771", "reducible best", "near-coplanar", "three pairs", "four pairs", "triple cluster",
         "real random", "real clustered", "real three-plane", "real, complex search", "random complex"]
def robust(R, real):
    sys.path.insert(0, str(arch/"qutrit-clock-84-test"/"search"))
    import adversarial as adv
    try:
        P = adv.project(R.real.copy() if real else R.copy())
    except Exception:
        P = None
    return None if P is None else P + 0j
def first(kind, rng):
    for _ in range(40):
        R0, real = start(kind, rng); R0 = robust(R0, real)
        if R0 is not None and np.isfinite(value(R0, ALPHA)): return R0, real
    raise RuntimeError("no valid start for " + kind)
def run_safe(i):
    try: return run(i)
    except Exception as e: return dict(kind=KINDS[i % len(KINDS)], error=repr(e))
def run(i):
    import cma
    kind = KINDS[i % len(KINDS)]; rng = np.random.default_rng(1000+i)
    R0, real = first(kind, rng)
    def to(x):
        Rr = x.reshape(9, 3) + 0j if real else (x[:27] + 1j*x[27:]).reshape(9, 3)
        out = retract(Rr, it=400)
        return out if out is not None else robust(Rr, real)
    def f(x):
        R = to(x)
        if R is None: return 2.
        v = value(R, ALPHA); return v if np.isfinite(v) else 2.
    x0 = R0.real.ravel() if real else np.r_[R0.real.ravel(), R0.imag.ravel()]
    es = cma.CMAEvolutionStrategy(x0, 0.06, {'seed': i+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 20}); es.optimize(f)
    Rb = to(es.result.xbest); G = abs(Rb.conj() @ Rb.T); np.fill_diagonal(G, 0)
    return dict(kind=kind, start=float(value(R0, ALPHA)), v=float(es.result.fbest), others=[float(value(Rb, a)) for a in (1, 3, 4)],
                maxpair=float(G.max()), rays=np.stack((Rb.real, Rb.imag), -1).tolist())
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(10) as p: out = p.map(run_safe, range(len(KINDS)))
    for o in out:
        if "error" in o: print(o["kind"], "FAILED", o["error"], flush=True)
    out = [o for o in out if "error" not in o]
    out.sort(key=lambda o: o["v"])
    for o in out:
        print("%-22s start %.6f -> min v(alpha=%g) %.6f  (minus t3: %+.2e) | alpha 1,3,4: %s  maxpair %.4f" % (o["kind"], o["start"], ALPHA, o["v"], o["v"]-T3, np.round(o["others"], 6).tolist(), o["maxpair"]), flush=True)
    json.dump(out, open("stage1_full_alpha%g.json" % ALPHA, "w"))
