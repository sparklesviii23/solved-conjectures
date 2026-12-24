# Exact verification of the counterexample to Question 12.3 (Burciu-Palcoux, arXiv 2302.07604).
# Ring: Z/5-graded extension of K(Rep Heis_5) built by r2_heisp.build with
#   G_{1,1,3} = (0,1,0,2,2), G_{1,2,2} = (2,0,1,0,2)  (and the conjugate multisets).
# Steps (all exact, integers and the cyclotomic field Q(zeta_50)):
#   1. fusion ring axioms, commutativity (pure Python, sparse);
#   2. nilpotency: upper central series H^(1)=H_ad, H^(2)=(H_ad)_ad, ... reaches the trivial ring;
#   3. a full character table: each numerically found character is rounded to an exact element of Z[zeta_50]
#      (values 0, zeta^k, sqrt5*zeta^k, 5*zeta^k) and proved to be an algebra map exactly (all n^2 products);
#      the 49 characters are pairwise distinct, so they are all the characters;
#   4. the dual structure constant p_k(i,j) = (1/n_k) sum_l mu_i(x_l) mu_j(x_l) conj(mu_k(x_l)) / d_l
#      (source eq. (2.10), h_l = 1, mu_1 = FPdim) is computed exactly in Q(zeta_50), identified as a + b*sqrt5
#      with rational a, b, and shown to be negative.
import sys, os, itertools
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r2_heisp import build

M = 50
# Phi_50(x) = Phi_25(-x) = x^20 - x^15 + x^10 - x^5 + 1
PHI = {20: 1, 15: -1, 10: 1, 5: -1, 0: 1}

def reduce_mod_phi(c):
    # c: list of Fractions/ints, coefficients of x^0..x^(len-1); returns coefficients of degree < 20
    c = list(c)
    for deg in range(len(c) - 1, 19, -1):
        a = c[deg]
        if a == 0: continue
        c[deg] = 0
        # x^deg = x^(deg-20) * x^20, x^20 = x^15 - x^10 + x^5 - 1
        for e, s in ((15, 1), (10, -1), (5, 1), (0, -1)):
            c[deg - 20 + e] += s * a
    return c[:20]

def mul(a, b):  # elements of Z[C_50] as length-50 integer lists (cyclic convolution)
    out = [0] * M
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: out[(i + j) % M] += x * y
    return out

def conj(a):
    return [a[(-i) % M] for i in range(M)]

def is_zero(a): return all(x == 0 for x in reduce_mod_phi(a))

SQRT5 = [0] * M; SQRT5[0] = 1; SQRT5[10] += 2; SQRT5[40] += 2   # 1 + 2(zeta5 + zeta5^4) = sqrt5

def exact_value(v):
    r2 = abs(v) ** 2
    if r2 < 1e-6: return [0] * M
    k = int(round(np.angle(v) / (2 * np.pi) * M)) % M
    base = [0] * M; base[k] = 1
    if abs(r2 - 1) < 1e-6: return base
    if abs(r2 - 5) < 1e-6: return mul(SQRT5, base)
    if abs(r2 - 25) < 1e-6: return [5 * x for x in base]
    raise ValueError('unrecognised value %r' % v)

def numeric(a):
    z = np.exp(2j * np.pi / M)
    return sum(x * z ** i for i, x in enumerate(a))

def ring():
    p = 5
    G = {(1, 1, 3): (0, 1, 0, 2, 2), (1, 2, 2): (2, 0, 1, 0, 2)}
    G[(2, 4, 4)] = tuple(G[(1, 1, 3)][(-L) % p] for L in range(p))
    G[(3, 3, 4)] = tuple(G[(1, 2, 2)][(-L) % p] for L in range(p))
    N, dual = build(p, G)
    return [[[int(N[i, j, k]) for k in range(N.shape[0])] for j in range(N.shape[0])] for i in range(N.shape[0])], dual

def check_axioms(N, dual):
    n = len(N)
    S = [[{k: N[i][j][k] for k in range(n) if N[i][j][k]} for j in range(n)] for i in range(n)]
    for i in range(n):
        if S[0][i] != {i: 1}: return 'unit'
        if dual[dual[i]] != i: return 'involution'
        for j in range(n):
            if any(v < 0 for v in S[i][j].values()): return 'negative'
            if S[i][j] != S[j][i]: return 'commutativity'
            if S[i][j].get(0, 0) != (1 if j == dual[i] else 0): return 'N_ij^1'
            for k in range(n):
                if N[i][j][k] != N[dual[i]][k][j]: return 'Frobenius'
    def prod(vec, k):  # (sum_s vec_s x_s) * x_k
        out = {}
        for s, c in vec.items():
            for l, e in S[s][k].items(): out[l] = out.get(l, 0) + c * e
        return out
    def lprod(i, vec):
        out = {}
        for s, c in vec.items():
            for l, e in S[i][s].items(): out[l] = out.get(l, 0) + c * e
        return out
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if prod(S[i][j], k) != lprod(i, S[j][k]): return 'associativity'
    return 'ok'

def adjoint_series(N, dual):
    n = len(N)
    def generated(G):
        G = set(G) | {0}
        while True:
            new = set(G)
            for a in G:
                for b in G: new |= {k for k in range(n) if N[a][b][k]}
            if new == G: return G
            G = new
    cur = set(range(n)); ser = [len(cur)]
    while True:
        nxt = generated({k for x in cur for k in range(n) if N[x][dual[x]][k]})
        ser.append(len(nxt))
        if nxt == cur: return ser, len(nxt) == 1
        cur = nxt

if __name__ == '__main__':
    N, dual = ring(); n = len(N)
    print('rank', n)
    ax = check_axioms(N, dual)
    print('1. axioms (unit, involution, N>=0, commutativity, N_ij^1, Frobenius, associativity):', ax)
    ser, nil = adjoint_series(N, dual)
    print('2. upper central series sizes', ser, '-> nilpotent:', nil)
    # 3. characters
    L = np.array(N, dtype=float).transpose(0, 2, 1)
    rng = np.random.default_rng(11)
    w, V = np.linalg.eig(np.tensordot(rng.normal(size=n), L, axes=1))
    chars = []
    for c in range(n):
        v = V[:, c]; t = np.argmax(abs(v))
        chars.append([exact_value((L[i] @ v)[t] / v[t]) for i in range(n)])
    Nnp = np.array(N, dtype=np.int64)
    for c, mu in enumerate(chars):
        MU = np.array(mu, dtype=np.int64)
        for i in range(n):
            for j in range(i, n):
                lhs = mul(mu[i], mu[j])
                rhs = [int(x) for x in Nnp[i, j] @ MU]
                if not is_zero([a - b for a, b in zip(lhs, rhs)]):
                    raise SystemExit('character %d fails at (%d,%d)' % (c, i, j))
        if not is_zero([a - b for a, b in zip(mu[0], [1] + [0] * (M - 1))]): raise SystemExit('mu(1) != 1')
    distinct = len({tuple(tuple(reduce_mod_phi(x)) for x in mu) for mu in chars})
    print('3. exact characters verified as algebra maps:', len(chars), 'distinct:', distinct)
    fp_idx = [c for c, mu in enumerate(chars) if all(abs(numeric(x).imag) < 1e-9 and numeric(x).real > 0.5 for x in mu)]
    fp = chars[fp_idx[0]]
    d = [round(numeric(x).real) for x in fp]
    assert all(is_zero([a - b for a, b in zip(fp[l], [d[l]] + [0] * (M - 1))]) for l in range(n))
    # FPdim check: positive integer character, and x_i acts with eigenvalue d_i on vector d
    assert all(sum(N[i][j][k] * d[k] for k in range(n)) == d[i] * d[j] for i in range(n) for j in range(n))
    print('   FPdim =', sorted(set(d)), 'FPdim(R) =', sum(x * x for x in d))
    # 4. dual numbers: find the most negative one numerically, then compute it exactly
    num = np.array([[numeric(x) for x in mu] for mu in chars])
    nk = (abs(num) ** 2).sum(axis=1)
    P = np.einsum('il,jl,kl->ijk', num, num, np.conj(num) / np.array(d)[None, :]) / nk[None, None, :]
    i, j, k = np.unravel_index(np.argmin(P.real), P.shape)
    print('   numerically most negative dual constant p_%d(%d,%d) = %.10f; max |Im| over all = %.1e' % (k, i, j, P.real[i, j, k], abs(P.imag).max()))
    # exact: 5 * n_k * p_k(i,j) = sum_l (5/d_l) mu_i mu_j conj(mu_k)
    tot = [0] * M
    for l in range(n):
        term = mul(mul(chars[i][l], chars[j][l]), conj(chars[k][l]))
        tot = [a + (5 // d[l]) * b for a, b in zip(tot, term)]
    nk_exact = sum(round(abs(numeric(x)) ** 2) for x in chars[k])
    red = reduce_mod_phi(tot)
    # identify red as a + b*sqrt5 (a, b rational): solve with numerics, then verify exactly
    val = numeric(tot)
    for b2 in range(-2000, 2001):
        b = Fr(b2, 2)
        a = Fr(round((val.real - float(b) * 5 ** 0.5) * 2), 2)
        cand = [0] * M
        cand = [x * b for x in SQRT5]; cand[0] += a
        if all(x == 0 for x in reduce_mod_phi([t - c for t, c in zip(tot, cand)])):
            break
    else:
        raise SystemExit('not in Q(sqrt5) with half-integer coefficients')
    # p = (a + b sqrt5) / (5 n_k)
    pa, pb = a / (5 * nk_exact), b / (5 * nk_exact)
    neg = (pa < 0 and pb <= 0) or (pa < 0 and pb > 0 and pb * pb * 5 < pa * pa) or (pa >= 0 and pb < 0 and pb * pb * 5 > pa * pa)
    print('4. exact: p_%d(%d,%d) = %s + (%s)*sqrt(5) = %.10f ; n_k = %d ; negative (exact test):' % (k, i, j, pa, pb, float(pa) + float(pb) * 5 ** 0.5, nk_exact), neg)
    print('   characters: mu_i on (K, X, y) basis indices with nonzero values:',
          'mu_%d(x_l) for l in y-part:' % i, [str(round(abs(numeric(x)) ** 2)) + '@' + str(int(round(np.angle(numeric(x)) / (2 * np.pi) * M)) % M) for x in chars[i][29:34]])
    print('RESULT: nilpotent commutative fusion ring without an RN dual' if (ax == 'ok' and nil and neg and distinct == n) else 'RESULT: not established')
    names = ['a(%d,%d)' % (q // 5, q % 5) for q in range(25)] + ['X%d' % l for l in range(1, 5)] + ['y(%d,%d)' % (u, t) for u in range(1, 5) for t in range(5)]
    def fmt(x):
        v = numeric(x)
        if abs(v) < 1e-9: return '0'
        return '%s*z^%d' % ({1: '1', 5: 'sqrt5', 25: '5'}[round(abs(v) ** 2)], int(round(np.angle(v) / (2 * np.pi) * M)) % M)
    for c in (i, j, k):
        print('   mu_%d on generators (z = exp(2 pi i/50)):' % c, ', '.join('%s=%s' % (names[l], fmt(chars[c][l])) for l in [1, 5, 25, 29, 34, 39, 44]))
