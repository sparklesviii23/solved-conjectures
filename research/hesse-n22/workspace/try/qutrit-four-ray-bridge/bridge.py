"""Float Stage 1 engine for the four-ray bridge (qutrit N22, sub-target v3 >= 3/4).

Everything here is FLOAT (Clarabel interior point, double precision).

Objects
  eps4(F)       : optimal common margin of the unrestricted four-label lock SDP at tau = 1/12
                  (lock.py, copied unchanged from ../qutrit-dual-game-k7/lock.py).  eps4 > 0 means the
                  four labels lock every admissible cost at v = 3/4.
  kappa_star(R) : min over w >= 0 of cond(sum_i w_i P_i)  (one small SDP).

Constraint-free charts (exact parametrisations, no penalty needed)
  rays_from(z, n, kappa):  M = 3 x n complex  ->  F = polar(M) (a coisometry: sum_i f_i f_i^* = I)
                           ->  q_i = normalise(diag(1,a,b) f_i),  a,b in [1, sqrt(kappa)].
  Then S = sum_i |diag(1,a,b) f_i|^2 q_i q_i^* = diag(1,a^2,b^2), so kappa*(Q) <= kappa by construction;
  conversely every Q with a strictly positive witness of condition number <= kappa arises this way
  (up to a common unitary).  kappa = 1 gives Parseval frames (sum c_i P_i = I).

Search
  (1+1)-evolution strategy with the 1/5 success rule and *early abort*: a candidate for a min-max
  (or max-min) objective is rejected as soon as one subset already exceeds (falls below) the incumbent.
"""
import json, sys, time, os
from itertools import combinations
import numpy as np
from scipy import sparse
import clarabel

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lock import Lock, svec, hesse  # noqa: E402

TAU = 1 / 12
OK = ("Solved", "AlmostSolved")
SVEC_I = svec(np.eye(3, dtype=complex))


def normalize(R):
    R = np.asarray(R, dtype=complex)
    return R / np.linalg.norm(R, axis=1, keepdims=True)


# ---------------------------------------------------------------- conditioning
def kappa_star(R, return_w=False):
    R = normalize(R); n = len(R)
    sv = np.array([svec(np.outer(r, r.conj())) for r in R]).T          # 21 x n
    z = np.zeros((21, 1))
    A = sparse.vstack([sparse.csc_matrix(np.hstack([-sv, z])),          # S - I  >= 0
                       sparse.csc_matrix(np.hstack([sv, -SVEC_I[:, None]])),  # tI - S >= 0
                       sparse.csc_matrix(np.hstack([-np.eye(n), np.zeros((n, 1))]))]).tocsc()
    b = np.r_[-SVEC_I, np.zeros(21), np.zeros(n)]
    q = np.zeros(n + 1); q[-1] = 1
    cones = [clarabel.PSDTriangleConeT(6), clarabel.PSDTriangleConeT(6), clarabel.NonnegativeConeT(n)]
    st = clarabel.DefaultSettings(); st.verbose = False
    sol = clarabel.DefaultSolver(sparse.csc_matrix((n + 1, n + 1)), q, A, b, cones, st).solve()
    if str(sol.status) not in OK:
        return (np.inf, None) if return_w else np.inf
    x = np.array(sol.x)
    return (x[-1], x[:n] / x[:n].sum()) if return_w else x[-1]


# ---------------------------------------------------------------- locks
_LOCKS = {}


def lock_obj(n):
    if n not in _LOCKS:
        _LOCKS[n] = Lock(n)
    return _LOCKS[n]


def eps_lock(R, tau=TAU):
    L = lock_obj(len(R)); L.prepare(normalize(R)); s = L.solve(tau)
    if str(s.status) not in OK:
        return np.nan
    return float(s.x[L.ie])


def vis_lock(R, steps=22):
    L = lock_obj(len(R)); v, _ = L.best(normalize(R), lo=0.3, hi=1.0, steps=steps)
    return v


# ---------------------------------------------------------------- charts
def dim_of(n, kappa):
    return 6 * n + (2 if kappa > 1 else 0)


def rays_from(z, n, kappa):
    M = (z[:3 * n] + 1j * z[3 * n:6 * n]).reshape(3, n)
    u, s, vh = np.linalg.svd(M, full_matrices=False)
    F = u @ vh
    if kappa > 1:
        r = np.sqrt(kappa)
        a = 1 + (r - 1) / (1 + np.exp(-z[6 * n])); b = 1 + (r - 1) / (1 + np.exp(-z[6 * n + 1]))
        F = np.diag([1.0, a, b]) @ F
    Q = F.T.copy()
    nr = np.linalg.norm(Q, axis=1)
    bad = nr < 1e-9
    if bad.any():
        Q[bad] = np.array([1.0, 1e-3, 1e-3]); nr[bad] = np.linalg.norm(Q[bad], axis=1)
    return Q / nr[:, None]


def z_from_rays(R, kappa, rng=None):
    """Seed inversion: needs a witness w with cond(S) <= kappa (computed by kappa_star)."""
    R = normalize(R); n = len(R)
    k, w = kappa_star(R, return_w=True)
    if w is None:
        raise ValueError("rays do not span C^3")
    w = np.maximum(w, 1e-7); w /= w.sum()
    S = (R.T * w) @ R.conj()
    lam, V = np.linalg.eigh(S)
    Rp = R @ V.conj()                    # rows: (V^* q_i)^T
    Fm = (np.diag(lam ** -0.5) @ (Rp.T * np.sqrt(w)))   # 3 x n coisometry (up to rounding)
    z = np.r_[Fm.real.ravel(), Fm.imag.ravel()]
    if kappa > 1:
        r = np.sqrt(kappa)
        for ratio in (np.sqrt(lam[1] / lam[0]), np.sqrt(lam[2] / lam[0])):
            p = np.clip((ratio - 1) / (r - 1), 1e-6, 1 - 1e-6)
            z = np.r_[z, np.log(p / (1 - p))]
    return z


# ---------------------------------------------------------------- geometries
W3 = np.exp(2j * np.pi / 3)


def two_trine(x, seventh=None):
    rays = []
    for ax in (1, 2):
        for k in range(3):
            v = np.zeros(3, complex); v[0] = np.sqrt(x); v[ax] = np.sqrt(1 - x) * W3 ** k; rays.append(v)
    if seventh is not None:
        rays.append(np.asarray(seventh, complex))
    return normalize(rays)


def icosahedron():
    g = (1 + 5 ** 0.5) / 2
    return normalize([[0, 1, g], [0, 1, -g], [1, g, 0], [1, -g, 0], [g, 0, 1], [-g, 0, 1]])


def load_archive(root):
    """Return dict name -> rays from the read-only archives (paths relative to try/)."""
    out = {}
    def rr(d):
        a = np.asarray(d, float); return normalize(a[0] + 1j * a[1])
    p = os.path.join(root, "qutrit-three-ray-selflock")
    out["triple-obstruction"] = rr(json.load(open(os.path.join(p, "survivor.json")))["r"])
    npz = np.load(os.path.join(p, "scan.npz"))
    dist = json.load(open(os.path.join(p, "distances.json")))
    for rec in dist:
        if rec.get("full") is not None:
            out[f"selflock-{rec['stage']}-{rec['row']}"] = normalize(npz["r"][rec["stage"], rec["row"]])
    p = os.path.join(root, "qutrit-close-k7")
    out["box"] = rr(json.load(open(os.path.join(p, "box.json")))["r"])
    data = json.load(open(os.path.join(p, "counterexample.json")))
    rays = np.zeros((7, 3), complex); rays[:, 0] = 1
    for i, (a, b, c) in enumerate(data["points"]):
        axis = 1 if i in (0, 1, 5) else 2
        amp = 1 if i < 5 else 0.5
        rays[i, axis] = amp * complex(a, b) / c
    out["boundary-0"] = normalize(rays)
    fr = json.load(open(os.path.join(root, "qutrit-seven-ray-two-axis", "fixed_records.json")))
    seen = []
    for rec in fr:
        R = rr(rec["r"])
        key = np.round(np.abs(R @ R.conj().T) ** 2, 6)
        if any(np.allclose(key, s) for s in seen):
            continue
        seen.append(key); out["two-axis-" + rec["name"]] = R
    return out


# ---------------------------------------------------------------- (1+1)-ES with early abort
def es_minmax(value_fn, subsets, z0, sign, budget, sigma0=0.15, seed=0, time_limit=None,
              sigma_min=1e-5):
    """sign=+1: minimise max_F value(F);  sign=-1: maximise min_F value(F).
    value_fn(z, F) -> float.  Works with g(z) = max_F sign*value(F) (minimised)."""
    rng = np.random.default_rng(seed)
    t0 = time.time()
    def full(z):
        vals = {}
        for F in subsets:
            v = value_fn(z, F)
            vals[F] = sign * (v if np.isfinite(v) else (np.inf if sign > 0 else -np.inf))
        return max(vals.values()), vals
    z = np.array(z0, float); g, vals = full(z)
    order = sorted(subsets, key=lambda F: -vals[F])
    sigma = sigma0; nev = len(subsets); acc = 0; tried = 0
    while nev < budget and sigma > sigma_min and (time_limit is None or time.time() - t0 < time_limit):
        zc = z + sigma * rng.standard_normal(z.size)
        tried += 1; ok = True; cv = {}
        for F in order:
            v = value_fn(zc, F); nev += 1
            v = sign * v if np.isfinite(v) else np.inf
            cv[F] = v
            if v >= g:
                ok = False; break
        if ok:
            z, g, vals = zc, max(cv.values()), cv
            order = sorted(subsets, key=lambda F: -vals[F])
            sigma *= 1.22; acc += 1
        else:
            sigma *= 0.95
    return dict(z=z.tolist(), g=g, sign=sign, vals={",".join(map(str, F)): vals[F] for F in subsets},
                nev=nev, tried=tried, acc=acc, sigma=sigma, secs=time.time() - t0)
