"""Independent second check checks for proof.md (cycle C_n). Does not import the proof scripts.

Part 1. For 3 <= n <= N1 (default 80), every 0 <= q <= n-1 and every 0 <= k <= q:
   beta^q_k(J_n) (definition, independent sets of C_n counted by a transfer DP)
     == C(m+k-1,k) - gamma(m,b,k) + gamma(m-2,b,k-2),
   gamma(M,b,k) = [w^k] (1+w)^(M+b) (1+w+w^2)^(-b)  (built by dividing by 1+w+w^2;
   negative powers of 1+w by dividing by 1+w).  Also: the closed form
   i_j(C_n) = n/(n-j) C(n-j,j) for j < n, alpha_n = 1, and the q = n row is reported.
Part 2 (Section 5). For 4 <= n <= N1, 2 <= q <= n-1, 0 <= k <= q:
   beta^q_k(J_n) - beta^q_k(I_n) == beta^{q-2}_{k-2}(S'/I_{n-4})  (0 for k < 2),
   beta^q_k(S/J_n) - beta^q_k(S/I_n) == -(beta^q_k(J_n) - beta^q_k(I_n)),
   beta^{q-1}_k == sum_{i<=k} beta^q_i for k <= q-1.
Part 3. Theorem: for 1 <= m <= MM (default 200), b >= 1, b+k <= 2m+1:
   [w^k](1+2w)(1+w)^(m-2) R^b <= C(m+k-1,k), R = (1+w)/(1+w+w^2).
Part 4. Finite range: beta^{floor(2n/3)}_k(J_n) >= 0, 3 <= n <= NF (default 478), all k,
   by the direct alternating sum; reports max ceil(n/3) covered.
"""
from math import comb
import sys

N1 = int(sys.argv[1]) if len(sys.argv) > 1 else 80
MM = int(sys.argv[2]) if len(sys.argv) > 2 else 200
NF = int(sys.argv[3]) if len(sys.argv) > 3 else 478


def ind_path(N):
    """i_j(P_N) for j = 0..N (P_0 = empty graph)."""
    # states: last vertex unused / used; polynomials in j
    if N == 0:
        return [1]
    a = [1] + [0] * N        # last unused
    c = [0, 1] + [0] * (N - 1)  # last used
    for _ in range(N - 1):
        na = [a[i] + c[i] for i in range(N + 1)]
        nc = [0] + [a[i] for i in range(N)]
        a, c = na, nc
    return [a[i] + c[i] for i in range(N + 1)]


def ind_cycle(n):
    """i_j(C_n), transfer DP with the state of vertex 1 fixed."""
    tot = [0] * (n + 1)
    for first in (0, 1):
        a = [0] * (n + 1); c = [0] * (n + 1)
        if first: c[1] = 1
        else: a[0] = 1
        for _ in range(n - 1):
            na = [a[i] + c[i] for i in range(n + 1)]
            nc = [0] + [a[i] for i in range(n)]
            a, c = na, nc
        for i in range(n + 1):
            tot[i] += a[i] + (c[i] if not first else 0)
    return tot


def beta_def(alpha, q, k):
    return sum((-1) ** (k - j) * comb(q - j, k - j) * alpha[j] for j in range(k + 1))


def ser_pow1pw(M, N):
    """(1+w)^M to degree N; for M < 0 divide by (1+w) repeatedly."""
    s = [1] + [0] * N
    if M >= 0:
        for _ in range(M):
            s = [s[i] + (s[i - 1] if i else 0) for i in range(N + 1)]
    else:
        for _ in range(-M):
            t = [0] * (N + 1)
            for i in range(N + 1):
                t[i] = s[i] - (t[i - 1] if i else 0)
            s = t
    return s


def mul_R(s):
    """multiply by (1+w), then divide by (1+w+w^2)."""
    N = len(s) - 1
    y = [s[i] + (s[i - 1] if i else 0) for i in range(N + 1)]
    z = [0] * (N + 1)
    for i in range(N + 1):
        z[i] = y[i] - (z[i - 1] if i >= 1 else 0) - (z[i - 2] if i >= 2 else 0)
    return z


def gamma_table(M, N, bmax):
    """T[b][k] = [w^k](1+w)^M R^b, 0 <= b <= bmax, k <= N."""
    cur = ser_pow1pw(M, N); T = [cur]
    for _ in range(bmax):
        cur = mul_R(cur); T.append(cur)
    return T


def part1_2():
    tabs = {}
    def G(M, b, k):
        if k < 0: return 0
        if M not in tabs: tabs[M] = gamma_table(M, N1, N1 + 1)
        return tabs[M][b][k]
    cnt = 0; cnt5 = 0; qn_fail = []
    for n in range(3, N1 + 1):
        iC = ind_cycle(n); iP = ind_path(n)
        assert iP == [comb(n + 1 - j, j) for j in range(n + 1)]
        for j in range(n):
            assert iC[j] * (n - j) == n * comb(n - j, j), (n, j)
        assert iC[n] == 0
        aJ = [comb(n, j) - iC[j] for j in range(n + 1)]
        aI = [comb(n, j) - iP[j] for j in range(n + 1)]
        assert aJ[n] == 1 and aJ[0] == 0
        iP4 = ind_path(n - 4) if n >= 4 else None
        for q in range(0, n + 1):
            m = n - q
            bJ = [beta_def(aJ, q, k) for k in range(q + 1)]
            for k in range(q + 1):
                b = q + 1 - k
                rhs = comb(m + k - 1, k) - G(m, b, k) + G(m - 2, b, k - 2) if m >= 1 else None
                if q == n:
                    continue
                assert bJ[k] == rhs, ('identity', n, q, k)
                cnt += 1
            if q == n:
                # report whether the identity formally extends to q = n (m = 0): not claimed
                continue
            if n >= 4 and q >= 2:
                bI = [beta_def(aI, q, k) for k in range(q + 1)]
                qJ = [beta_def(iC, q, k) for k in range(q + 1)]
                qI = [beta_def(iP, q, k) for k in range(q + 1)]
                for k in range(q + 1):
                    d = bJ[k] - bI[k]
                    exp = 0 if k < 2 else sum((-1) ** (k - 2 - j) * comb(q - 2 - j, k - 2 - j) * (iP4[j] if j < len(iP4) else 0) for j in range(k - 1))
                    assert d == exp, ('sec5', n, q, k)
                    assert qJ[k] - qI[k] == -d, ('sec5 quot', n, q, k)
                    cnt5 += 1
                bJm = [beta_def(aJ, q - 1, k) for k in range(q)]
                for k in range(q):
                    assert bJm[k] == sum(bJ[:k + 1]), ('partial', n, q, k)
    print('Part 1: Lemma 1 identity exact for 3<=n<=%d, 0<=q<=n-1, 0<=k<=q: %d triples PASS' % (N1, cnt))
    print('        i_j(C_n) = n/(n-j)C(n-j,j) (j<n), i_n = 0, alpha_n = 1: PASS')
    print('Part 2: Section 5 reduction + quotient sign + partial sums, 4<=n<=%d, 2<=q<=n-1: %d triples PASS' % (N1, cnt5))


def part3():
    bad = 0; worst = 0.0
    for m in range(1, MM + 1):
        N = 2 * m + 1
        base = ser_pow1pw(m - 2, N)
        cur = [base[i] + (2 * base[i - 1] if i else 0) for i in range(N + 1)]  # (1+2w)(1+w)^(m-2)
        for b in range(1, N + 1):
            cur = mul_R(cur)
            for k in range(0, N + 1 - b):
                c = comb(m + k - 1, k)
                if cur[k] > c: bad += 1
    print('Part 3: Theorem violations for 1<=m<=%d, all b>=1, b+k<=2m+1: %d' % (MM, bad))
    return bad


def part4():
    mmax = 0
    for n in range(3, NF + 1):
        q = (2 * n) // 3
        iC = ind_cycle(n)
        a = [comb(n, j) - iC[j] for j in range(n + 1)]
        # direct alternating sum with a table of binomials C(q-j, k-j)
        for k in range(q + 1):
            v = 0
            for j in range(k + 1):
                t = comb(q - j, k - j) * a[j]
                v += t if (k - j) % 2 == 0 else -t
            assert v >= 0, ('finite', n, k, v)
        mmax = max(mmax, n - q)
        assert n - q == -(-n // 3)
    print('Part 4: beta^{floor(2n/3)}_k(J_n) >= 0 for 3<=n<=%d, all k: PASS (max m = n-q = %d)' % (NF, mmax))


if __name__ == '__main__':
    part1_2()
    part3()
    part4()
