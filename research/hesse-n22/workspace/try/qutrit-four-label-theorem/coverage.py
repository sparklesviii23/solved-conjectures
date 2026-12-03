"""Stage 3 (floating point): can a nine-ray cone avoid every explicit region?
G_3' : a triple with Gram determinant >= 7889/11264, or sum of squared overlap amplitudes <= (39 - 6 sqrt 11)/64,
       or all amplitudes <= (sqrt 88 - 1)/24   (the proved one-triple criteria).
G_4c : a four-subset with all amplitudes <= t4 and all four triple determinants >= D4 (candidate, uncertified).
h(cone) = largest slack over all triples and four-subsets; h < 0 means the cone dodges every region.
argv: evals, t4, D4."""
import sys, json
from itertools import combinations
import numpy as np
T0 = (np.sqrt(88) - 1)/24; DS = 7889/11264; SS = (39 - 6*np.sqrt(11))/64
TR = np.array(list(combinations(range(9), 3))); QD = np.array(list(combinations(range(9), 4)))
QT = np.array([[[q[a] for a in T] for T in combinations(range(4), 3)] for q in QD])            # (126,4,3)
QP = np.array([[[q[a], q[b]] for a, b in combinations(range(4), 2)] for q in QD])              # (126,6,2)
def slacks(R, t4, D4):
    G = R.conj() @ R.T; A = abs(G); x = A**2
    def det(T): return 1 - x[T[..., 0], T[..., 1]] - x[T[..., 0], T[..., 2]] - x[T[..., 1], T[..., 2]] + 2*(G[T[..., 0], T[..., 1]]*G[T[..., 1], T[..., 2]]*G[T[..., 2], T[..., 0]]).real
    d3 = det(TR); s3 = x[TR[:, 0], TR[:, 1]] + x[TR[:, 0], TR[:, 2]] + x[TR[:, 1], TR[:, 2]]
    m3 = np.maximum(np.maximum(A[TR[:, 0], TR[:, 1]], A[TR[:, 0], TR[:, 2]]), A[TR[:, 1], TR[:, 2]])
    a = np.maximum(np.maximum(d3 - DS, SS - s3), T0 - m3)
    b = np.minimum(t4 - A[QP[..., 0], QP[..., 1]].max(axis=1), det(QT).min(axis=1) - D4)
    return a, b
def rays(x):
    X = (x[:27] + 1j*x[27:]).reshape(9, 3); w, V = np.linalg.eigh(X.conj().T @ X)
    if w[0] < 1e-12: return None
    Y = X @ (V*w**-.5) @ V.conj().T; n = np.linalg.norm(Y, axis=1)
    return None if n.min() < 1e-7 else Y/n[:, None]
if __name__ == "__main__":
    import cma
    from lock import Lock, hesse
    t4, D4 = float(sys.argv[2]), float(sys.argv[3])
    def h(x):
        R = rays(x)
        if R is None: return 5.
        a, b = slacks(R, t4, D4); return max(a.max(), b.max())
    a, b = slacks(hesse(), t4, D4); print("Hesse: best triple slack %+.4f, best four-subset slack %+.4f" % (a.max(), b.max()))
    best = (9, None)
    for seed in range(6):
        rng = np.random.default_rng(seed); X = rng.normal(size=(9, 3)) + 1j*rng.normal(size=(9, 3))
        if seed % 2: X = hesse() + 0.3*X
        es = cma.CMAEvolutionStrategy(np.r_[X.real.ravel(), X.imag.ravel()], 0.3, {'seed': seed+1, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 30}); es.optimize(h)
        print("seed %d: min over cones of best slack %+.5f" % (seed, es.result.fbest), flush=True)
        if es.result.fbest < best[0]: best = (es.result.fbest, es.result.xbest)
    R = rays(best[1]); np.save("dodging_cone.npy", R); a, b = slacks(R, t4, D4)
    print("dodging cone: best triple slack %+.5f, best four-subset slack %+.5f" % (a.max(), b.max()))
    L3, L4 = Lock(3), Lock(4)
    v3 = max(L3.best(R[list(T)], lo=0, hi=1, steps=14)[0] for T in TR[np.argsort(-a)[:12]])
    v4 = max(L4.best(R[list(Q)], lo=0, hi=1, steps=14)[0] for Q in QD)
    G = abs(R.conj() @ R.T); np.fill_diagonal(G, 0)
    print("true lock on that cone: best of 12 top triples %.5f, best four-subset %.5f; max pair overlap %.4f" % (v3, v4, G.max()))
