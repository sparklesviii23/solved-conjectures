"""Isotropic-witness upper bound on the squared-law visibility (floating point).
With W_i = P_i - I/3 the dual gives v <= U(E) = (sum_T m_T S_T - 3)/6, S_T = max over orthonormal bases of
sum_i |<u_i, x_i>|^2. S_T is computed by polar fixed-point ascent from the polar basis (a local maximum, so
the computed U can only underestimate the true U; any candidate below t_3 must be confirmed by the SDP)."""
import sys, json
import numpy as np
from common import *
def S_all(R, iters=60):
    X = R[TRIPLES].transpose(0, 2, 1)                    # columns are rays
    u, _, v = np.linalg.svd(X); U = u @ v
    for _ in range(iters):
        c = np.einsum("tai,tai->ti", U.conj(), X)         # <u_i, x_i>
        u, _, v = np.linalg.svd(X * c.conj()[:, None, :]); U = u @ v
    c = np.einsum("tai,tai->ti", U.conj(), X)
    return (abs(c)**2).sum(axis=1)
def U_iso(R, alpha=2.0):
    m = masses(R, alpha); return float((m @ S_all(R) - 3)/6)
if __name__ == "__main__":
    import cma
    H = sic(); print("Hesse: U =", U_iso(H), "t3 =", T3, " SDP v =", value(H, 2.0))
    rng = np.random.default_rng(0); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    # how tight is U on a sample
    for name, R in (("Hesse+0.05", retract(H + 0.05*g(9, 3))), ("random", retract(g(9, 3))), ("record two-pair", np.load(here.parent/"qutrit-clock-84-test"/"reducible-limit"/"record_frame.npy"))):
        print("%-16s U = %.6f   SDP v = %.6f" % (name, U_iso(R), value(R, 2.0)))
    def f(x):
        R = retract((x[:27] + 1j*x[27:]).reshape(9, 3), it=400)
        return 2. if R is None else U_iso(R)
    best = (9, None)
    for seed in range(int(sys.argv[1]) if len(sys.argv) > 1 else 12):
        r = np.random.default_rng(seed); gg = lambda *s: r.normal(size=s) + 1j*r.normal(size=s)
        kind = seed % 4
        R0 = [retract(gg(9, 3)), retract(H + 0.2*gg(9, 3)), retract(gg(6, 3)[[0, 0, 1, 1, 2, 2, 3, 4, 5]] + 0.05*gg(9, 3)), retract(r.normal(size=(9, 3)) + 0.05*gg(9, 3))][kind]
        es = cma.CMAEvolutionStrategy(np.r_[R0.real.ravel(), R0.imag.ravel()], 0.1, {'seed': seed+1, 'verbose': -9, 'maxfevals': 20000, 'popsize': 24}); es.optimize(f)
        print("seed %2d kind %d  min U = %.7f  (minus t3 %+.2e)" % (seed, kind, es.result.fbest, es.result.fbest - T3), flush=True)
        if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    Rb = retract((best[1][:27] + 1j*best[1][27:]).reshape(9, 3))
    print("best U", best[0], "SDP v at that frame", value(Rb, 2.0), "frame potential", (abs(Rb.conj() @ Rb.T)**4).sum())
    np.save("iso_bound_best.npy", Rb)
