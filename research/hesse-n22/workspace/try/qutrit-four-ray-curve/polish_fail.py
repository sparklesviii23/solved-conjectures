"""FLOAT: deepen a failing four-ray set subject to minD >= 0.38 and kappa* <= 3.70 (ES from staircase seeds)."""
import json, sys, numpy as np
from multiprocessing import Pool
from curve import mind, to_z, from_z, B
def f(z):
    R = from_z(z); e = B.eps_lock(R); k = B.kappa_star(R); d = mind(R)
    if not (np.isfinite(e) and np.isfinite(k)): return 1e9, e, k, d
    return e + 50 * max(0, 0.38 - d) + 50 * max(0, k - 3.70), e, k, d
def job(a):
    i, R = a; rng = np.random.default_rng(i); z = to_z(R); g = f(z); s = 0.01
    for _ in range(1500):
        zc = z + s * rng.standard_normal(z.size); gc = f(zc)
        if gc[0] < g[0]: z, g = zc, gc; s *= 1.22
        else: s *= 0.95
        if s < 1e-7: break
    Rb = from_z(z); return dict(i=i, obj=g[0], eps=g[1], kappa=g[2], minD=g[3], rays=[Rb.real.tolist(), Rb.imag.tolist()])
if __name__ == "__main__":
    P = [f_ for l in open("out/curve.jsonl") for f_ in json.loads(l)["front"] if f_["minD"] >= 0.38 and f_["kappa"] < 3.70]
    P.sort(key=lambda r: r["eps"]); seeds = [(i, np.array(r["rays"][0]) + 1j * np.array(r["rays"][1])) for i, r in enumerate(P[:7])]
    with Pool(7) as p: res = p.map(job, seeds)
    res.sort(key=lambda r: r["obj"]); json.dump(res, open("out/polish_fail.json", "w"))
    for r in res: print("obj %+.6f eps %+.6f kappa %.4f minD %.4f" % (r["obj"], r["eps"], r["kappa"], r["minD"]))
