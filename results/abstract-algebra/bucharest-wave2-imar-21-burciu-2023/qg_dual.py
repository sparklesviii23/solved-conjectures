"""Numerical scan: fusion rings of quantum-group categories C(g, q), q^2 of order l,
and the sign of the dual structure constants (normalisation mu_1 = FPdim, eq. (2.10)
of Burciu-Palcoux 2302.07604, h_l = 1 for fusion rings).

Conventions: symmetric form with SHORT roots of squared length 2; q = exp(pi i/l);
Weyl alcove (Sawin): (lam+rho, theta) < l with theta = highest SHORT root if m does
not divide l, highest root if m | l (m = lacing number).  Every ring is checked by the
Verlinde formula (integral, non-negative structure constants) before it is used.
"""
import itertools, sys
import numpy as np

TYPES = {
    # Cartan a_ij = (alpha_i, alpha_j^vee), d_j = (alpha_j,alpha_j)/2, highest short / highest root
    'A1': (np.array([[2]]), [1], [1], [1], 1),
    'A2': (np.array([[2, -1], [-1, 2]]), [1, 1], [1, 1], [1, 1], 1),
    'B2': (np.array([[2, -2], [-1, 2]]), [2, 1], [1, 1], [1, 2], 2),   # a1 long, a2 short
    'G2': (np.array([[2, -1], [-3, 2]]), [1, 3], [2, 1], [3, 2], 3),   # a1 short, a2 long
    'B3': (np.array([[2, -1, 0], [-1, 2, -2], [0, -1, 2]]), [2, 2, 1], [1, 1, 1], [1, 2, 2], 2),
    'C3': (np.array([[2, -1, 0], [-1, 2, -1], [0, -2, 2]]), [1, 1, 2], [1, 2, 1], [2, 2, 1], 2),
}


def setup(t):
    A, d, ths, thl, m = TYPES[t]
    A = np.array(A, dtype=float)
    r = len(d)
    G = np.linalg.inv(A) * np.array(d, dtype=float)[None, :]   # (omega_i, omega_j)
    G = (G + G.T) / 2
    alpha = A  # row i = alpha_i in omega-coordinates
    # Weyl group by closure on a generic vector
    gens = []
    for i in range(r):
        M = np.eye(r)
        M[:, i] -= 0  # placeholder
        S = np.eye(r) - np.outer(np.eye(r)[i], alpha[i])  # lam -> lam - lam_i alpha_i (row vectors)
        gens.append(S)
    W = [np.eye(r)]
    sgn = [1]
    seen = {tuple(np.round(np.arange(1, r + 1) * 1.0 + 0.1 * np.arange(r), 6))}
    frontier = [(np.eye(r), 1)]
    v0 = np.arange(1, r + 1) * 1.0 + 0.1 * np.arange(r)
    while frontier:
        nf = []
        for M, s in frontier:
            for S in gens:
                N = M @ S
                key = tuple(np.round(v0 @ N, 6))
                if key not in seen:
                    seen.add(key); W.append(N); sgn.append(-s); nf.append((N, -s))
        frontier = nf
    return A, d, G, W, sgn, ths, thl, m


def ring(t, l, which=None):
    A, d, G, W, sgn, ths, thl, m = setup(t)
    r = len(d)
    rho = np.ones(r)
    th = (ths if l % m else thl) if which is None else (ths if which == "s" else thl)
    # theta in omega coords: sum c_i alpha_i
    thw = np.array(th, dtype=float) @ A
    alc = []
    B = l + 2
    for lam in itertools.product(range(B), repeat=r):
        x = np.array(lam, dtype=float) + rho
        if x @ G @ thw < l - 1e-9:
            alc.append(np.array(lam, dtype=float))
    n = len(alc)
    Wm = np.array(W); sg = np.array(sgn, dtype=float)

    def E(a, b):
        # sum_w eps(w) q^{2 (w a, b)}
        wa = np.einsum('i,kij->kj', a, Wm)
        ph = np.exp(2j * np.pi * (wa @ G @ b) / l)
        return (sg * ph).sum()

    pts = [lam + rho for lam in alc]
    T = np.zeros((n, n), dtype=complex)   # T[j, i] = mu_j(x_i)
    for j, b in enumerate(pts):
        den = E(rho, b)
        for i, a in enumerate(pts):
            T[j, i] = E(a, b) / den
    return alc, T


def analyse(alc, T, verbose=False):
    n = len(alc)
    nj = (np.abs(T) ** 2).sum(axis=1)
    # Verlinde: N_{ab}^c = sum_j mu_j(a) mu_j(b) conj(mu_j(c)) / n_j
    N = np.einsum('ja,jb,jc,j->abc', T, T, T.conj(), 1 / nj)
    ok = np.allclose(N.imag, 0, atol=1e-7) and np.allclose(N.real, np.round(N.real), atol=1e-7) \
        and (np.round(N.real) >= 0).all() and abs(sum(1 / nj) - 1) < 1e-8
    # distinct characters?
    distinct = len({tuple(np.round(row, 6)) for row in T}) == n
    fp = [j for j in range(n) if np.allclose(T[j].imag, 0, atol=1e-9) and (T[j].real > 1e-9).all()]
    if not (ok and distinct and len(fp) == 1):
        return dict(ok=ok, distinct=distinct, fp=fp)
    s = fp[0]
    FP = T[s].real
    # dual constants (2.10): p_k(i,j) = (1/n_k) sum_l mu_i(x_l) mu_j(x_l) conj(mu_k(x_l)) / FP(x_l)
    P = np.einsum('il,jl,kl,l->ijk', T, T, T.conj(), 1 / FP) / nj[None, None, :]
    mn = P.real.min()
    arg = np.unravel_index(P.real.argmin(), P.shape)
    imag = np.abs(P.imag).max()
    unit = int(np.argmin([np.abs(T[j] - 1).sum() if False else 0 for j in range(n)]))
    dimcol = 0  # point rho <-> lam = 0, categorical dims at q
    pseudo = (s == dimcol)
    return dict(ok=ok, distinct=distinct, fp=s, rank=n, min=mn, argmin=arg, imag=imag,
                pseudo_at_q=pseudo, FPdim=FP.sum() and (FP ** 2).sum())


if __name__ == '__main__':
    for t in sys.argv[1].split(','):
        for l in [int(x) for x in sys.argv[2].split(',')]:
            alc, T = ring(t, l, sys.argv[3] if len(sys.argv) > 3 else None)
            if len(alc) == 0 or len(alc) > 60:
                print(t, l, 'rank', len(alc), 'skip'); continue
            res = analyse(alc, T)
            if 'min' in res:
                print(t, l, 'rank', res['rank'], 'FPcol', alc[res['fp']].astype(int).tolist(),
                      'FPdim(C)=%.6f' % res['FPdim'], 'min p=%.6g' % res['min'],
                      'at', [alc[x].astype(int).tolist() for x in res['argmin']], 'imag %.1e' % res['imag'])
            else:
                print(t, l, 'rank', len(alc), res)
