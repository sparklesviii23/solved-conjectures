"""Round 2 scan for Q12.2 (Burciu-Palcoux 2302.07604): quantum-group categories C(g, q),
q = exp(pi i c / l), all Galois parameters c.

For each (type, l):
  * build the fusion ring by Kac-Peterson/Verlinde (as in qg_dual.py), check integrality;
  * FPdim character, numerical minimum of the dual constants (2.10);
  * condition (G): exists c in (Z/2l)^x such that chi(a) := sign sigma_c(d_a) is a grading
    character (sign(d_k) = sign(d_i) sign(d_j) whenever N_ij^k > 0).  sigma_c(d_a) is the
    Weyl q-dimension prod_{alpha>0} sin(pi c (lam+rho,alpha)/l) / sin(pi c (rho,alpha)/l);
    its sign is computed EXACTLY from integer parities (no floating point);
  * if (G) fails and the ring is modular: split off modular subcategories (Mueger) and test
    (G) on every prime factor with its own c  -> condition (G*).
Usage: python -I r2_scan.py TYPE l1,l2,...
"""
import itertools, sys
from math import gcd
import numpy as np

TYPES = {
    'A1': ([[2]], [1], [1], [1], 1),
    'A2': ([[2, -1], [-1, 2]], [1, 1], [1, 1], [1, 1], 1),
    'A3': ([[2, -1, 0], [-1, 2, -1], [0, -1, 2]], [1, 1, 1], [1, 1, 1], [1, 1, 1], 1),
    'B2': ([[2, -2], [-1, 2]], [2, 1], [1, 1], [1, 2], 2),
    'G2': ([[2, -1], [-3, 2]], [1, 3], [2, 1], [3, 2], 3),
    'B3': ([[2, -1, 0], [-1, 2, -2], [0, -1, 2]], [2, 2, 1], [1, 1, 1], [1, 2, 2], 2),
    'C3': ([[2, -1, 0], [-1, 2, -1], [0, -2, 2]], [1, 1, 2], [1, 2, 1], [2, 2, 1], 2),
    'B4': ([[2, -1, 0, 0], [-1, 2, -1, 0], [0, -1, 2, -2], [0, 0, -1, 2]], [2, 2, 2, 1],
           [1, 1, 1, 1], [1, 2, 2, 2], 2),
}


def setup(t):
    A, d, ths, thl, m = TYPES[t]
    A = np.array(A, dtype=float)
    r = len(d)
    G = np.linalg.inv(A) * np.array(d, dtype=float)[None, :]
    G = (G + G.T) / 2
    gens = [np.eye(r) - np.outer(np.eye(r)[i], A[i]) for i in range(r)]
    v0 = np.arange(1, r + 1) * 1.0 + 0.1 * np.arange(r)
    W, sgn = [np.eye(r)], [1]
    seen = {tuple(np.round(v0, 6))}
    frontier = [(np.eye(r), 1)]
    while frontier:
        nf = []
        for M, s in frontier:
            for S in gens:
                Nm = M @ S
                key = tuple(np.round(v0 @ Nm, 6))
                if key not in seen:
                    seen.add(key); W.append(Nm); sgn.append(-s); nf.append((Nm, -s))
        frontier = nf
    # positive roots in simple-root coordinates
    roots = set()
    for i in range(r):
        for M in W:
            v = A[i] @ M                     # omega coordinates
            c = np.linalg.solve(A.T, v)      # v = sum c_j alpha_j
            c = tuple(int(round(x)) for x in c)
            if all(x >= 0 for x in c):
                roots.add(c)
    return A, d, G, W, sgn, ths, thl, m, sorted(roots)


def build(t, l):
    A, d, G, W, sgn, ths, thl, m, pos = setup(t)
    r = len(d)
    th = ths if l % m else thl
    thw = np.array(th, dtype=float) @ A
    alc = []
    for lam in itertools.product(range(l + 2), repeat=r):
        x = np.array(lam, dtype=float) + 1
        if x @ G @ thw < l - 1e-9:
            alc.append(lam)
    n = len(alc)
    Wm = np.array(W); sg = np.array(sgn, dtype=float)
    pts = [np.array(lam, dtype=float) + 1 for lam in alc]

    def E(a, b):
        wa = np.einsum('i,kij->kj', a, Wm)
        return (sg * np.exp(2j * np.pi * (wa @ G @ b) / l)).sum()
    T = np.zeros((n, n), dtype=complex)
    for j, b in enumerate(pts):
        den = E(pts[0], b)
        for i, a in enumerate(pts):
            T[j, i] = E(a, b) / den
    # integer pairings n_alpha(lam) = (lam+rho, alpha) = sum_j (lam_j+1) c_j d_j
    pair = [[sum((lam[j] + 1) * c[j] * d[j] for j in range(r)) for c in pos] for lam in alc]
    return alc, T, pair


def sinsign(x, l):
    """exact sign of sin(pi x / l) for integer x; 0 if l | x"""
    if x % l == 0:
        return 0
    return -1 if (x // l) % 2 else 1


def sign_dims(pair, c, l):
    out = []
    for prs in pair:
        s = 1
        for nl, n0 in zip(prs, pair[0]):
            s *= sinsign(c * nl, l) * sinsign(c * n0, l)
        out.append(s)
    return out


def ring(T):
    n = T.shape[0]
    nj = (np.abs(T) ** 2).sum(axis=1)
    N = np.einsum('ja,jb,jc,j->abc', T, T, T.conj(), 1 / nj)
    ok = np.allclose(N.imag, 0, atol=1e-7) and np.allclose(N.real, np.round(N.real), atol=1e-7) \
        and (np.round(N.real) >= 0).all() and abs(sum(1 / nj) - 1) < 1e-8
    distinct = len({tuple(np.round(row, 6)) for row in T}) == n
    return ok and distinct, np.round(N.real).astype(int), nj


def graded(sig, N, idx):
    for i in idx:
        for j in idx:
            for k in idx:
                if N[i, j, k] and sig[k] != sig[i] * sig[j]:
                    return False
    return True


def condG(pair, l, N, idx):
    """list of c in (Z/2l)^x for which the sign pattern of sigma_c(dims) on idx is a grading."""
    good = []
    for c in range(1, 2 * l):
        if gcd(c, 2 * l) != 1:
            continue
        sig = sign_dims(pair, c, l)
        if 0 in [sig[i] for i in idx]:
            return None
        if graded(sig, N, idx):
            good.append(c)
    return good


def closure(gen, N):
    S = {0} | set(gen)
    while True:
        new = set(S)
        for i in S:
            for j in S:
                new |= set(np.nonzero(N[i, j])[0].tolist())
        if new == S:
            return sorted(S)
        S = new


def factor(idx, T, N, dimrow):
    """split the modular subcategory idx into prime modular factors (list of index lists)."""
    best = None
    for a in idx:
        if a == 0:
            continue
        sub = closure([a], N)
        if len(sub) in (1, len(idx)):
            continue
        M = T[np.ix_(sub, sub)]
        if abs(np.linalg.det(M)) < 1e-8 * max(1, np.abs(M).max()) ** len(sub):
            continue
        if best is None or len(sub) < len(best):
            best = sub
    if best is None:
        return [idx]
    cent = [j for j in idx if np.allclose(T[j, best], dimrow[best], atol=1e-8)]
    assert len(best) * len(cent) == len(idx), (best, cent)
    return factor(best, T, N, dimrow) + factor(cent, T, N, dimrow)


def main():
    t = sys.argv[1]
    for l in [int(x) for x in sys.argv[2].split(',')]:
        alc, T, pair = build(t, l)
        n = len(alc)
        if n > 60 or n < 2:
            print(t, l, 'rank', n, 'skip'); continue
        okr, N, nj = ring(T)
        fp = [j for j in range(n) if np.allclose(T[j].imag, 0, atol=1e-9) and (T[j].real > 1e-9).all()]
        modular = okr and abs(np.linalg.det(T)) > 1e-10
        dual_min = None
        if okr and len(fp) == 1:
            FP = T[fp[0]].real
            P = np.einsum('il,jl,kl,l->ijk', T, T, T.conj(), 1 / FP) / nj[None, None, :]
            dual_min = P.real.min()
        if not okr:
            # non-modular: Kac-Peterson rows are not all characters; ring from round 1 code only
            print(t, l, 'rank', n, 'Kac-Peterson table not a full character table (non-modular); (G) only')
            # fusion ring still needed for the grading test: use qg_full-type data is out of scope
            continue
        idx = list(range(n))
        g = condG(pair, l, N, idx)
        dimrow = T[0]
        line = '%s l=%d rank %d modular=%s min_dual=%.3g (G):c=%s' % (
            t, l, n, modular, dual_min if dual_min is not None else float('nan'), g[:4] if g else g)
        if not g and modular:
            facs = factor(idx, T, N, dimrow)
            res = []
            for f in facs:
                gf = condG(pair, l, N, f)
                res.append((len(f), gf[:2] if gf else gf))
            line += ' factors(rank,c)=%s (G*)=%s' % (res, all(r[1] for r in res))
        print(line, flush=True)


if __name__ == '__main__':
    main()
