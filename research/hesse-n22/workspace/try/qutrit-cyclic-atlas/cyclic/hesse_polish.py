"""Polish the Hesse cyclic tilt to machine precision: solve b_i = 0 and equal s_i by least squares."""
import json
import numpy as np
from scipy.optimize import least_squares
from lock import hesse
from cyclic_tilt import *
R = hesse()[[0, 3, 5, 8]]; rec = json.load(open("verify_cyclic.json"))[0]; s = tuple(rec["derangement"]); x0 = np.array(rec["params"])
def resid(p):
    B = bases(R, s, p); out = []; ss = []
    for i in range(4):
        N = sum(np.outer(U[:, T.index(i)], U[:, T.index(i)].conj()) for T, U in B if i in T)/4
        V = perp_basis(R[i]); M = V.conj().T @ N @ V/0.75
        out += [np.trace(q @ M).real for q in PAULI]; ss.append(np.trace(M).real)
    return np.array(out + [ss[k] - ss[0] for k in (1, 2, 3)])
best = None
for trial in range(6):
    sol = least_squares(resid, x0 + (0 if trial == 0 else 1e-3*np.random.default_rng(trial).normal(size=16)), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
    v = value(R, s, sol.x)
    if best is None or v > best[0]: best = (v, sol.x, abs(resid(sol.x)).max())
v, x, r = best; st = stats(R, s, x); B = bases(R, s, x)
print("zero-bias equal-s solution: value %.10f   max residual %.2e   max |b_i| %.2e" % (v, r, max(b for a, b in st)))
print("s_i =", ["%.10f" % a for a, b in st], " tilt angles", ["%.8f" % np.linalg.norm(x[4*d:4*d+4]) for d in range(4)])
print("fidelities:", sorted({round(abs(np.vdot(R[i], U[:, T.index(i)]))**2, 6) for T, U in B for i in T}))
json.dump(dict(value=v, params=x.tolist(), derangement=list(s), max_bias=max(b for a, b in st)), open("hesse_tilt_exact.json", "w"))
