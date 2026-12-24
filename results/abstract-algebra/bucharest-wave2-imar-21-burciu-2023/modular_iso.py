"""For valid modular rings from qg_dual: rescaled FP-dual R (fusion ring?) and an explicit
isomorphism R -> K(C) found by backtracking; then test whether the S-matrix of R
(S' = E S E, E = diag sign(dim)) is entrywise a Galois conjugate of S after the permutation."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
import numpy as np, qg_dual as Q

def data(t, l, w):
    alc, T = Q.ring(t, l, w); r = Q.analyse(alc, T); s = r['fp']
    nj = (abs(T)**2).sum(1); FP = T[s].real
    N = np.einsum('ja,jb,jc,j->abc', T, T, T.conj(), 1/nj).real.round().astype(int)
    P = np.einsum('il,jl,kl,l->ijk', T, T, T.conj(), 1/FP)/nj[None, None, :]
    c = np.sqrt((FP**2).sum()/nj)
    R = (P*c[:, None, None]*c[None, :, None]/c[None, None, :]).real
    assert np.allclose(R, R.round(), atol=1e-6)
    return alc, T, s, N, R.round().astype(int), FP, c

def iso(R, N, s, cR, cN):
    n = len(cR); order = [i for i in sorted(range(n), key=lambda i: -cR[i]) if i != s]
    def bt(pi, used):
        if len(pi) == n:
            return dict(pi)
        i = order[len(pi) - 1]
        for j in range(n):
            if j in used or abs(cR[i]-cN[j]) > 1e-6: continue
            pi2 = dict(pi); pi2[i] = j
            good = all(R[a, b, e] == N[pi2[a], pi2[b], pi2[e]] for a in pi2 for b in pi2 for e in pi2
                       if i in (a, b, e))
            if good:
                r = bt(pi2, used | {j})
                if r: return r
        return None
    return bt({s: 0}, {0})

if __name__ == "__main__":
  for t, l, w in [('G2', 10, 's'), ('B3', 9, 's'), ('G2', 16, 's'), ('G2', 17, 's'), ('B3', 11, 's')]:
    alc, T, s, N, R, FP, c = data(t, l, w)
    pi = iso(R, N, s, c, FP)
    print(t, l, 'rank', len(alc), 'R nonneg', (R >= 0).all(), 'R ~= K(C):', pi is not None)


def formula_check(t, l, w):
    """Check p_k(i,j) = (d_s d_k / (d_i d_j)) [x_i x_j x_s^{-1}]_k (Proposition 4 of answer.md).
    Character index j of K(C) is identified with the simple object j through the S-matrix
    (mu_j(x_i) = S_ij / S_0j); T[j] is the character labelled by the alcove point j."""
    alc, T = Q.ring(t, l, w); s = Q.analyse(alc, T)['fp']
    nj = (abs(T)**2).sum(1); d = T[0].real
    N = np.einsum('ja,jb,jc,j->abc', T, T, T.conj(), 1/nj)
    y = np.einsum('j,jm,j->m', 1/T[:, s], T.conj(), 1/nj)          # coefficients of x_s^{-1}
    XY = np.einsum('k,mkc->mc', y, N)                                 # [x_m y]_c
    xy = np.einsum('ijm,mc->ijc', N, XY)                              # [x_i x_j y]_c
    lhs = np.einsum('il,jl,kl,l->ijk', T, T, T.conj(), 1/T[s].real)/nj[None, None, :]
    rhs = (d[s]*d[None, None, :]/(d[:, None, None]*d[None, :, None]))*xy
    return np.abs(lhs - rhs).max()


if __name__ == "__main__":
    for t, l, w in [('G2', 10, 's'), ('B3', 9, 's'), ('G2', 16, 's')]:
        print(t, l, 'formula max error %.1e' % formula_check(t, l, w))
