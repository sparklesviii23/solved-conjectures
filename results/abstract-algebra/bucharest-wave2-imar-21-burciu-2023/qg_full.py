"""Full character table of the Grothendieck ring of C(g, q), q = exp(pi i/l), also when
C(g,q) is not modular.  Characters = evaluations at regular points b of Q_s^* (dual of the
lattice spanned by the short roots) -- the translation lattice of the affine Weyl group
(W x l Q_s) defining the Kac-Walton ring for the alcove (lam+rho, theta_s) < l (m does
not divide l) -- deduplicated.  Then Verlinde check, then the dual constants (2.10) of
2302.07604 with mu_1 = FPdim.
usage: python -I qg_full.py TYPE l [l ...]
"""
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np
import qg_dual as Q


def roots(t):
    A, d, G, W, sgn, ths, thl, m = Q.setup(t)
    rs = set()
    for M in W:
        for i in range(len(d)):
            rs.add(tuple(np.round(A[i] @ M, 6)))
    return [np.array(r) for r in rs], A, d, G, W, sgn, m


def table(t, l, den=2, box=None):
    R, A, d, G, W, sgn, m = roots(t)
    r = len(d)
    short = [a for a in R if abs(a @ G @ a - 2) < 1e-9]
    alc, _ = Q.ring(t, l, 's' if l % m else 'L')
    rho = np.ones(r)
    Wm = np.array(W); sg = np.array(sgn, float)

    def E(a, b):
        wa = np.einsum('i,kij->kj', a, Wm)
        return (sg * np.exp(2j * np.pi * (wa @ G @ b) / l)).sum()
    box = box or (l * den)
    chars = {}
    for v in itertools.product(range(1, box + 1), repeat=r):
        b = np.array(v, float) / den
        if not all(abs((b @ G @ s) - round(b @ G @ s)) < 1e-9 for s in short):
            continue
        e0 = E(rho, b)
        if abs(e0) < 1e-8:
            continue
        row = np.array([E(lam + rho, b) / e0 for lam in alc])
        key = tuple(np.round(np.concatenate([row.real, row.imag]), 6))
        chars.setdefault(key, row)
    T = np.array(list(chars.values()))
    return alc, T


def check(alc, T):
    n = len(alc)
    nj = (np.abs(T) ** 2).sum(axis=1)
    N = np.einsum('ja,jb,jc,j->abc', T, T, T.conj(), 1 / nj)
    ok = T.shape[0] == n and np.allclose(N.imag, 0, atol=1e-7) and \
        np.allclose(N.real, np.round(N.real), atol=1e-7) and (np.round(N.real) >= 0).all() \
        and abs(sum(1 / nj) - 1) < 1e-8
    return ok, np.round(N.real).astype(int), nj


def dual_min(T, nj):
    fp = [j for j in range(T.shape[0]) if np.allclose(T[j].imag, 0, atol=1e-9) and (T[j].real > 1e-9).all()]
    assert len(fp) == 1
    FP = T[fp[0]].real
    P = np.einsum('il,jl,kl,l->ijk', T, T, T.conj(), 1 / FP) / nj[None, None, :]
    return fp[0], FP, P


if __name__ == '__main__':
    t = sys.argv[1]
    for l in map(int, sys.argv[2:]):
        alc, T = table(t, l)
        ok, N, nj = check(alc, T)
        if not ok:
            print(t, l, 'rank', len(alc), 'chars', T.shape[0], 'VERLINDE FAIL'); continue
        s, FP, P = dual_min(T, nj)
        dimq = T[[j for j in range(T.shape[0]) if np.allclose(T[j], T[j].real)][0]].real  # unused
        mn = P.real.min()
        print(t, l, 'rank', len(alc), 'FPdim(C)=%.6f' % (FP ** 2).sum(), 'min p_hat=%.6g' % mn,
              'max|imag|=%.1e' % np.abs(P.imag).max(), 'FPdims', np.round(sorted(FP), 4).tolist())
