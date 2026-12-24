"""Intrinsic test of the angle-bound criterion (proof_attempt.md, Lemma A / Remark 6):
any closed polygonal curve with side lengths of a convex polygon Q and side turns tau_j with
|tau_j| < eps_j (= exterior angles of Q) is visible from the apex of its candidate cone.
Independent of the polyhedral code: random Q, random tau_j = r_j * eps_j, r_j in (-1,1),
including adversarial r_j in {-1+d, 1-d} patterns (the sharp case), then Nelder-Mead
minimisation of margin2 over r (box-constrained by tanh)."""
import numpy as np
from scipy.optimize import minimize
from slicecone import cone_test, embedding_test

rng = np.random.default_rng(11)


def random_Q(m):
    while True:
        t = np.sort(rng.uniform(0, 2 * np.pi, m))
        R = rng.uniform(0.3, 1.0, m) if rng.uniform() < 0.3 else np.ones(m)
        Z = R * np.exp(1j * t) * (1 if rng.uniform() < 0.5 else 1)
        Z = Z.real * rng.uniform(0.2, 4) + 1j * Z.imag
        # convex hull in CCW order
        from scipy.spatial import ConvexHull
        pts = np.c_[Z.real, Z.imag]
        h = ConvexHull(pts)
        if len(h.vertices) == m:
            Q = Z[h.vertices]
            E = np.roll(Q, -1) - Q
            L = np.abs(E)
            heads = np.angle(E)
            ext = np.angle(np.roll(E, -1) / E)  # exterior angle at corner j+1
            eps = np.roll(ext, 1)  # eps[j] exterior angle at corner j (between side j-1 and j)
            return L, eps


def test(L, eps, r):
    tau = r * eps
    alphas = np.pi - tau
    return cone_test(L, alphas)


import warnings; warnings.filterwarnings("ignore")
fails = 0; n = 0; worst = (9, None)
S_check = 0.0
for trial in range(20000):
    m = rng.integers(3, 12)
    L, eps = random_Q(m)
    mode = trial % 4
    if mode == 0:
        r = rng.uniform(-1, 1, m)
    elif mode == 1:
        r = rng.choice([-1, 1], m) * (1 - rng.uniform(0, 1e-3, m))
    elif mode == 2:
        k = rng.integers(1, m)
        r = np.r_[np.ones(k), -np.ones(m - k)] * (1 - 1e-6)  # sharp pattern of Lemma A
        r = np.roll(r, rng.integers(m))
    else:
        r = np.sign(rng.uniform(-1, 1, m)) * rng.uniform(0.9, 1, m)
    res = test(L, eps, r)
    n += 1
    # formula check: Im a in frame of side 0 = S / (2 sin(tau/2))
    tau = (r * eps).sum()
    H = np.concatenate([[0], np.cumsum((r * eps)[1:])])  # heading of side k
    S = np.sum(L * np.cos(H - tau / 2))
    if abs(tau) > 1e-6:
        S_check = max(S_check, abs(res['apex'].imag - S / (2 * np.sin(tau / 2))) / (1 + abs(res['apex'])))
    if not res['visible']:
        fails += 1
    if res['margin2'] < worst[0]:
        worst = (res['margin2'], (m, mode, tau))
print('random intrinsic data: %d curves, visibility failures %d, worst margin2 %.3g %s' % (n, fails, worst[0], worst[1]))
print('apex formula Im a = S/(2 sin(tau/2)) max rel err %.2e' % S_check)

# outside the hypothesis: allow |tau_j| up to (1+delta) eps_j -> failures should appear
for delta in (0.05, 0.2, 0.5):
    f = 0
    for trial in range(5000):
        m = rng.integers(3, 10)
        L, eps = random_Q(m)
        r = rng.uniform(-1 - delta, 1 + delta, m)
        tau = (r * eps).sum()
        if abs(tau) >= 2 * np.pi:
            continue
        res = test(L, eps, r)
        f += not res['visible']
    print('control |tau_j| <= (1+%.2f) eps_j: %d / 5000 not visible' % (delta, f))

# adversarial minimisation of margin2 inside the hypothesis
best = 9
for trial in range(300):
    m = rng.integers(3, 9)
    L, eps = random_Q(m)
    f = lambda y: test(L, eps, np.clip(np.tanh(y), -1 + 1e-6, 1 - 1e-6))["margin2"]
    y0 = rng.normal(size=m) * 2
    res = minimize(f, y0, method='Nelder-Mead', options=dict(maxiter=4000, xatol=1e-12, fatol=1e-14))
    best = min(best, res.fun)
print('adversarial NM over r in (-1,1)^m: min margin2 found %.3g (must stay > 0)' % best)
