"""Benchmark A generator: ambiguous 3D piecewise-rigid curves with non-local contacts.

Topology (one per seed):
  * the chain 0..N-1 is cut into rigid segments of 10..16 vertices (8..12 at N = 64) joined by flexible linkers of
    3..5 vertices;
  * a random nested (non-crossing) matching of segments; paired segments a < b get the antiparallel
    chord edges (s_a + p, e_b - 1 - p): the chord graph is outerplanar;
  * two disjoint contact sets C_0, C_1 (2..4 segment pairs each; topologies are redrawn until both
    sets hold at least 2 pairs, |a - b| >= 2, not chord-paired).
Variant v of a topology realises the contacts C_v and keeps the pairs of C_(1-v) apart. Both variants
share the chord graph and the node features: only the ensemble M tells them apart.

Structure (energy minimisation, L-BFGS, analytic gradient):
  bonds |x_i - x_i+1| = 1.5; rigid helical segment template (radius 0.8, 100 deg turn, rise 0.865);
  chords |x - x'| ~ 3.0 (soft); contact v: middle vertices at 2.5, centroids at 5.0;
  anti-contact: centroids >= 10; hard sphere |x_i - x_j| >= 1.1 for |i - j| >= 2 (accepted only if
  the final structure has min separation >= r_min = 1.0); weak confinement.
Ensemble M (S = 64, c_m = 4): unit Gaussian noise plus shared latent factors for each segment
(amplitude 0.5), each chord-paired segment pair (0.6) and each realised contact pair (0.6).

Splits are by topology seed, locked: train 32, val 8, test 12 topologies per N in {64, 128, 256}.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import pickle
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
S_ENS = 64
C_M = 4
N_IN = 20
R_MIN = 1.0
BOND = 1.5
SPLITS = dict(train=(0, 32), val=(1000, 8), test=(2000, 12))
SIZES = (64, 128, 256)


# --------------------------------------------------------------------------- topology
def make_topology(N, rng):
    while True:
        topo = _topology(N, rng)
        if min(len(c) for c in topo["contacts"]) >= 2:
            return topo


def _topology(N, rng):
    lo, hi = (8, 13) if N <= 64 else (10, 17)
    segs = []
    i = int(rng.integers(1, 3))
    while True:
        L = int(rng.integers(lo, hi))
        if i + L > N - 1:
            break
        segs.append((i, i + L))
        i += L + int(rng.integers(3, 6))
    n = len(segs)
    pairs, stack = [], []
    for s in range(n):
        if stack and rng.random() < 0.5 and s - stack[-1] >= 1:
            pairs.append((stack.pop(), s))
        elif rng.random() < 0.6:
            stack.append(s)
    chords = []
    for a, b in pairs:
        (sa, ea), (sb, eb) = segs[a], segs[b]
        m = min(ea - sa, eb - sb) - 2
        for p in range(1, m + 1):
            chords.append((sa + p, eb - 1 - p))
    paired = {frozenset(p) for p in pairs}
    cand = [(a, b) for a in range(n) for b in range(a + 2, n) if frozenset((a, b)) not in paired]
    rng.shuffle(cand)
    nc = int(rng.integers(2, 5))
    sets, used = [], set()
    for _ in range(2):
        cs, load = [], {}
        for a, b in cand:
            if (a, b) in used or load.get(a, 0) >= 2 or load.get(b, 0) >= 2:
                continue
            cs.append((a, b))
            load[a] = load.get(a, 0) + 1
            load[b] = load.get(b, 0) + 1
            if len(cs) == nc:
                break
        used |= set(cs)
        sets.append(cs)
    return dict(N=N, segs=segs, seg_pairs=pairs, chords=np.array(chords, np.int64).reshape(-1, 2),
                contacts=sets)


def helix_template(L):
    t = np.arange(L)
    ang = np.deg2rad(100.0) * t
    return np.stack([0.8 * np.cos(ang), 0.8 * np.sin(ang), 0.8647 * t], 1)


# --------------------------------------------------------------------------- structure
def _terms(topo, v):
    N = topo["N"]
    I, J, T, W, K = [], [], [], [], []           # K: 0 harmonic, 1 lower bound relu(T - d)^2

    def add(i, j, t, w, k=0):
        I.append(i), J.append(j), T.append(t), W.append(w), K.append(k)
    for i in range(N - 1):
        add(i, i + 1, BOND, 300.0)
    for s, e in topo["segs"]:
        tp = helix_template(e - s)
        for p in range(e - s):
            for q in range(p + 2, min(e - s, p + 5)):
                add(s + p, s + q, float(np.linalg.norm(tp[p] - tp[q])), 30.0)
    for i, j in topo["chords"]:
        add(int(i), int(j), 3.0, 3.0)
    for a, b in topo["contacts"][v]:
        (sa, ea), (sb, eb) = topo["segs"][a], topo["segs"][b]
        add((sa + ea) // 2, (sb + eb) // 2, 2.5, 20.0)
    return [np.array(x) for x in (I, J, T, W, K)]


def _energy(x, topo, v, terms, w_hs):
    N = topo["N"]
    X = x.reshape(N, 3)
    G = np.zeros_like(X)
    I, J, T, W, K = terms
    d_vec = X[I] - X[J]
    d = np.sqrt((d_vec ** 2).sum(1) + 1e-12)
    r = d - T
    r = np.where(K == 1, np.minimum(r, 0.0), r)
    E = (W * r ** 2).sum()
    gd = (2 * W * r / d)[:, None] * d_vec
    np.add.at(G, I, gd)
    np.add.at(G, J, -gd)
    # hard sphere, all |i - j| >= 2
    diff = X[:, None] - X[None]
    D = np.sqrt((diff ** 2).sum(-1) + 1e-12)
    idx = np.arange(N)
    far = np.abs(idx[:, None] - idx[None]) >= 2
    ov = np.where(far, np.maximum(1.1 - D, 0.0), 0.0)
    E += 0.5 * w_hs * (ov ** 2).sum()
    G += ((-2.0 * w_hs * ov / D)[..., None] * diff).sum(1)
    # centroid terms: contacts (target 5.0) and anti-contacts (>= 10)
    for which, tgt, w, lower in ((v, 5.0, 5.0, False), (1 - v, 10.0, 10.0, True)):
        for a, b in topo["contacts"][which]:
            (sa, ea), (sb, eb) = topo["segs"][a], topo["segs"][b]
            ca, cb = X[sa:ea].mean(0), X[sb:eb].mean(0)
            dv = ca - cb
            dd = np.sqrt((dv ** 2).sum() + 1e-12)
            rr = dd - tgt
            if lower:
                rr = min(rr, 0.0)
            E += w * rr ** 2
            gv = 2 * w * rr / dd * dv
            G[sa:ea] += gv / (ea - sa)
            G[sb:eb] -= gv / (eb - sb)
    # confinement
    c = X.mean(0)
    R0 = 2.4 * N ** (1 / 3) * 1.5
    rad = np.sqrt(((X - c) ** 2).sum(1) + 1e-12)
    o = np.maximum(rad - R0, 0.0)
    E += 0.05 * (o ** 2).sum()
    g = (0.1 * o / rad)[:, None] * (X - c)
    G += g - g.mean(0)
    return E, G.reshape(-1)


def _init(N, rng):
    X = np.zeros((N, 3))
    d = rng.normal(size=3)
    d /= np.linalg.norm(d)
    for i in range(1, N):
        n = d + 0.9 * rng.normal(size=3)
        d = n / np.linalg.norm(n)
        X[i] = X[i - 1] + BOND * d
    return X


def check(X, topo, v):
    N = topo["N"]
    D = np.linalg.norm(X[:, None] - X[None], axis=-1)
    idx = np.arange(N)
    far = np.abs(idx[:, None] - idx[None]) >= 2
    bonds = np.linalg.norm(X[1:] - X[:-1], axis=1)
    ok = dict(min_sep=float(D[far].min()), bond_dev=float(np.abs(bonds - BOND).max()))
    cd, ad = [], []
    for which, store in ((v, cd), (1 - v, ad)):
        for a, b in topo["contacts"][which]:
            (sa, ea), (sb, eb) = topo["segs"][a], topo["segs"][b]
            store.append((D[(sa + ea) // 2, (sb + eb) // 2], np.linalg.norm(X[sa:ea].mean(0) - X[sb:eb].mean(0))))
    ok["contact_mid_max"] = float(max(c[0] for c in cd))
    ok["anti_centroid_min"] = float(min(a[1] for a in ad))
    ok["valid"] = bool(ok["min_sep"] >= R_MIN and ok["bond_dev"] <= 0.12 and ok["contact_mid_max"] <= 3.5
                       and ok["anti_centroid_min"] >= 8.0)
    return ok


def fold(topo, v, rng, tries=8):
    terms = _terms(topo, v)
    N = topo["N"]
    last = None
    for _ in range(tries):
        x = _init(N, rng).reshape(-1)
        for w_hs in (3.0, 300.0, 3000.0):
            res = minimize(_energy, x, args=(topo, v, terms, w_hs), jac=True, method="L-BFGS-B",
                           options=dict(maxiter=1200, maxcor=20))
            x = res.x
        X = x.reshape(N, 3)
        X -= X.mean(0)
        last = (X, check(X, topo, v))
        if last[1]["valid"]:
            return last
    return last


# --------------------------------------------------------------------------- inputs
def node_features(topo):
    N = topo["N"]
    i = np.arange(N)
    f = []
    for P in (4, 8, 16, 32, 64, 128):
        f += [np.sin(2 * np.pi * i / P), np.cos(2 * np.pi * i / P)]
    seg_of = -np.ones(N, np.int64)
    pos = np.zeros(N)
    slen = np.zeros(N)
    bnd = np.zeros(N)
    for s, (a, b) in enumerate(topo["segs"]):
        seg_of[a:b] = s
        pos[a:b] = (np.arange(b - a) + 0.5) / (b - a)
        slen[a:b] = (b - a) / 16.0
        bnd[a:b] = np.minimum(np.arange(b - a), np.arange(b - a)[::-1]) / 8.0
    partner = np.zeros(N)
    has = np.zeros(N)
    for a, b in topo["chords"]:
        partner[a], partner[b] = (b - a) / N, (a - b) / N
        has[a] = has[b] = 1.0
    f += [i / N, (seg_of >= 0).astype(float), has, pos, slen, np.full(N, np.log(N) / 6.0), partner, bnd]
    return np.stack(f, 1).astype(np.float32)


def ensemble(topo, v, rng, S=S_ENS, c=C_M):
    N = topo["N"]
    M = rng.normal(size=(S, N, c))
    for a, b in topo["segs"]:
        M[:, a:b] += 0.5 * rng.normal(size=(S, 1, c))
    for groups, amp in ((topo["seg_pairs"], 0.6), (topo["contacts"][v], 0.6)):
        for p, q in groups:
            u = amp * rng.normal(size=(S, 1, c))
            (sa, ea), (sb, eb) = topo["segs"][p], topo["segs"][q]
            M[:, sa:ea] += u
            M[:, sb:eb] += u
    return M.astype(np.float32)


def make_example(N, seed):
    rng = np.random.default_rng([N, seed])
    topo = make_topology(N, rng)
    out = []
    for v in (0, 1):
        X, ok = fold(topo, v, rng)
        out.append(dict(N=N, seed=seed, variant=v, X=X.astype(np.float32), feats=node_features(topo),
                        M=ensemble(topo, v, rng), chords=topo["chords"], segs=topo["segs"],
                        contacts=topo["contacts"][v], check=ok))
    return out


def build(split, workers=6):
    from multiprocessing import Pool
    start, n = SPLITS[split]
    jobs = [(N, start + k) for N in SIZES for k in range(n)]
    with Pool(workers) as p:
        res = p.starmap(make_example, jobs)
    return [e for pair in res for e in pair]


def load(split):
    path = DATA / f"bench_a_{split}.pkl"
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        ex = build(split)
        path.write_bytes(pickle.dumps(ex))
    return pickle.loads(path.read_bytes())


# --------------------------------------------------------------------------- metrics
def kabsch_rmsd(P, Q, reflection=True):
    P = np.asarray(P, np.float64) - np.mean(P, 0)
    Q = np.asarray(Q, np.float64) - np.mean(Q, 0)
    if P.shape[1] != Q.shape[1]:            # embed the lower-dimensional set with zero coordinates
        k = max(P.shape[1], Q.shape[1])
        P = np.pad(P, ((0, 0), (0, k - P.shape[1])))
        Q = np.pad(Q, ((0, 0), (0, k - Q.shape[1])))
    U, s, Vt = np.linalg.svd(P.T @ Q)
    if not reflection and np.linalg.det(U @ Vt) < 0:
        s[-1] = -s[-1]
    e = (P ** 2).sum() + (Q ** 2).sum() - 2 * s.sum()
    return float(np.sqrt(max(e, 0.0) / len(P)))


def dmat(X):
    X = np.asarray(X, np.float64)
    return np.linalg.norm(X[:, None] - X[None], axis=-1)


def agreement(Dp, Dt, cutoff=15.0, thr=(0.5, 1.0, 2.0, 4.0)):
    """Normalised distance-agreement score in [0, 1] (lDDT-style, all vertex pairs within the cutoff)."""
    N = len(Dt)
    m = (Dt < cutoff) & ~np.eye(N, dtype=bool)
    err = np.abs(Dp - Dt)[m]
    return float(np.mean([(err < t).mean() for t in thr]))


def overlap_rate(Dp, r_min=R_MIN):
    N = len(Dp)
    idx = np.arange(N)
    far = np.abs(idx[:, None] - idx[None]) >= 2
    iu = np.triu(far, 1)
    return float((Dp[iu] < r_min).mean())


def contact_recovery(Dp, ex, cut=8.0):
    """Fraction of realised contacts whose segment centroids are predicted within `cut`, using
    centroids of the predicted distance geometry (via middle-vertex distances)."""
    segs = ex["segs"]
    if not len(ex["contacts"]):
        return float("nan")
    hits = [Dp[(segs[a][0] + segs[a][1]) // 2, (segs[b][0] + segs[b][1]) // 2] < cut for a, b in ex["contacts"]]
    return float(np.mean(hits))
