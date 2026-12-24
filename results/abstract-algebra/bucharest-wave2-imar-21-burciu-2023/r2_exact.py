"""Round 2, exact certificate for GAP 2 on quantum-group categories C(g, q), q = exp(pi i/l).

For a modular C (Kac-Peterson table nondegenerate) Prop. 4 of answer.md gives
    p_k(i,j) = (d_s d_k / (d_i d_j)) * c_ijk,   c_ijk := [x_i x_j x_s^{-1}]_k  in Q.
So K(C)^ is RN  <=>  eps_i eps_j eps_k eps_s c_ijk >= 0 for all i,j,k.
This script checks that inequality EXACTLY:
  * N_ij^k: Verlinde, rounded, then checked exactly for associativity and unit;
  * eps_i = sign d_i from the Weyl product of sines, by integer parities (r2_scan.sign_dims);
  * s = FPdim label (numerically: the unique row of positive reals, margin >= 1);
  * y = x_s^{-1} in K (x) Q by exact rational elimination; c_ijk by integer arithmetic.
It also searches for the signed-permutation symmetry (*) of Theorem 6:
  S_{a,pi(b)} e(b) = e(a) S_{pi(a),b},  pi(0) = s   (numerically, tol 1e-9).
Non-modular cases: condition (G) on the full fusion ring (qg_full.table), numeric dual minimum.
Usage: python -I r2_exact.py TYPE l1,l2,...
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fractions import Fraction
import numpy as np
import r2_scan as R


def assoc_ok(N):
    n = N.shape[0]
    L = np.einsum('ijm,mkl->ijkl', N, N)
    Rr = np.einsum('jkm,iml->ijkl', N, N)
    unit = all((N[0, i] == np.eye(n, dtype=int)[i]).all() for i in range(n))
    return bool((L == Rr).all()) and unit


def inverse_coeffs(N, s):
    """y with x_s * y = 1, i.e. sum_m N[s,m,k] y_m = delta_k0; exact Fractions."""
    n = N.shape[0]
    M = [[Fraction(int(N[s, m, k])) for m in range(n)] + [Fraction(1 if k == 0 else 0)]
         for k in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [x / pv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * b for a, b in zip(M[r], M[col])]
    return [M[k][n] for k in range(n)]


def certificate(N, s, eps):
    n = N.shape[0]
    y = inverse_coeffs(N, s)
    from math import lcm
    den = 1
    for v in y:
        den = lcm(den, v.denominator)
    yi = np.array([int(v * den) for v in y], dtype=object)
    No = N.astype(object)
    Y = np.einsum('p,mpk->mk', yi, No)            # x_m * y  (times den)
    C = np.einsum('ijm,mk->ijk', No, Y)          # c_ijk * den
    e = np.array(eps, dtype=object)
    sgn = np.einsum('i,j,k->ijk', e, e, e) * eps[s]
    V = sgn * C
    neg = int((V < 0).sum())
    integral = all(int(v) % den == 0 for v in C.flat)
    return neg, den, integral, int((C != 0).sum())


def find_pi(T, s, tol=1e-9):
    n = T.shape[0]
    d = T[0].real
    D = np.sqrt((d ** 2).sum())
    S = (T.T * d[None, :]) / D                   # S_ij = T[j,i] d_j / D
    cand = []
    for b in range(n):
        cb = []
        for m in range(n):
            for e in (1, -1):
                if abs(S[0, m] * e - S[s, b]) < tol:   # e(0)=+1 normalisation, e(0) fixed below
                    cb.append((m, e))
        cand.append(cb)
    pi, ep = [None] * n, [None] * n
    order = [0] + [b for b in range(n) if b != 0]

    def ok(b):
        for a in range(n):
            if pi[a] is not None:
                if abs(S[a, pi[b]] * ep[b] - ep[a] * S[pi[a], b]) > tol:
                    return False
                if abs(S[b, pi[a]] * ep[a] - ep[b] * S[pi[b], a]) > tol:
                    return False
        return True
    used = set()

    def bt(t):
        if t == n:
            return True
        b = order[t]
        opts = [(s, 1)] if b == 0 else cand[b]
        for m, e in opts:
            if m in used:
                continue
            pi[b], ep[b] = m, e
            used.add(m)
            if ok(b) and bt(t + 1):
                return True
            used.discard(m)
            pi[b], ep[b] = None, None
        return False
    # e(0) = +1 is a normalisation: (*) is invariant under e -> -e
    return list(pi) if bt(0) else None


def split_premodular(T, N, pair, l, alc):
    """C premodular: find a modular subcategory D (Kac-Peterson block T[D,D] nondegenerate), so
    C = D x C_C(D) (Mueger).  Certify D exactly by Prop. 4; report the centraliser."""
    n = N.shape[0]
    best = None
    for a in range(1, n):
        D = R.closure([a], N)
        if len(D) in (1, n):
            continue
        if np.linalg.svd(T[np.ix_(D, D)], compute_uv=False).min() < 1e-9:
            continue
        if best is None or len(D) > len(best):
            best = D
    if best is None:
        return ' | no modular subcategory found'
    D = best
    cent = [j for j in range(n) if np.allclose(T[j, D], T[0, D], atol=1e-8)]
    if len(D) * len(cent) != n or set(D) & set(cent) != {0}:
        return ' | split failed'
    TD = T[np.ix_(D, D)]
    ND = N[np.ix_(D, D, D)]
    fp = [j for j in range(len(D)) if np.allclose(TD[j].imag, 0, atol=1e-9) and (TD[j].real > 0.5).all()]
    eps = [R.sign_dims(pair, 1, l)[i] for i in D]
    neg, den, integral, nz = certificate(ND, fp[0], eps)
    pointed = all(N[a, b].sum() == 1 for a in cent for b in cent)
    piD = find_pi(TD, fp[0])
    return ' | C = D x C_C(D): rank D %d, D EXACT negative=%d den=%d, (*) on D=%s; C_C(D) rank %d pointed=%s' % (
        len(D), neg, den, piD is not None, len(cent), pointed)


def main():
    t = sys.argv[1]
    for l in [int(x) for x in sys.argv[2].split(',')]:
        alc, T, pair = R.build(t, l)
        n = len(alc)
        if n < 2 or n > 45:
            print(t, l, 'rank', n, 'skip'); continue
        okr, N, nj = R.ring(T)
        modular = okr and np.linalg.svd(T, compute_uv=False).min() > 1e-9
        if modular:
            fp = [j for j in range(n) if np.allclose(T[j].imag, 0, atol=1e-9) and (T[j].real > 0.5).all()]
            assert len(fp) == 1
            s = fp[0]
            eps = R.sign_dims(pair, 1, l)
            assert all(np.sign(T[0, i].real) == eps[i] for i in range(n))
            a = assoc_ok(N)
            neg, den, integral, nz = certificate(N, s, eps)
            g = R.condG(pair, l, N, list(range(n)))
            pi = find_pi(T, s)
            print('%s l=%d rank %d modular s=%s assoc=%s  EXACT: negative=%d den(x_s^-1)=%d c_ijk integral=%s | (G) c=%s | (*) pi found=%s'
                  % (t, l, n, alc[s], a, neg, den, integral, (g[:3] if g else g), pi is not None), flush=True)
        else:
            import qg_dual as Q
            Q.TYPES.setdefault(t, R.TYPES[t])       # types added in round 2 (B4, A3)
            import qg_full as QF
            alc2, TF = QF.table(t, l)
            assert [tuple(int(x) for x in v) for v in alc2] == [tuple(v) for v in alc]
            ok2, N2, nj2 = QF.check(alc2, TF)
            if not ok2:
                print(t, l, 'rank', n, 'full table check failed'); continue
            g = R.condG(pair, l, N2, list(range(n)))
            fp = [j for j in range(TF.shape[0]) if np.allclose(TF[j].imag, 0, atol=1e-9) and (TF[j].real > 0.5).all()]
            FP = TF[fp[0]].real
            P = np.einsum('il,jl,kl,l->ijk', TF, TF, TF.conj(), 1 / FP) / nj2[None, None, :]
            extra = ''
            if not g:
                extra = split_premodular(T, N2, pair, l, alc)
            print('%s l=%d rank %d NON-modular assoc=%s | (G) c=%s | numeric min dual %.2g%s'
                  % (t, l, n, assoc_ok(N2), (g[:3] if g else g), P.real.min(), extra), flush=True)


if __name__ == '__main__':
    main()
