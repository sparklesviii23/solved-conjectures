#!/usr/bin/env python3
"""Independent sanity check of Lemma N (J_{n,m}^t is integrally closed) for small n, t.

For a monomial ideal I with generators a_1..a_n (exponent vectors), x^b lies in the
integral closure of I^t iff b lies in the Newton polyhedron t*conv(a_j) + R^n_{>=0},
i.e. iff the LP  {lam >= 0, A lam <= b, sum lam = t}  is feasible over Q.
x^b lies in I^t iff b >= (sum of t generators), i.e. the same system has an integer solution.

We decide LP feasibility with an exact rational phase-1 simplex (Bland's rule, Fractions)
and integer feasibility by enumerating the minimal generators of J^t. Only b in {0..t}^n need
be checked (A lam <= t componentwise whenever sum lam = t, so b_i > t can be lowered to t),
and only b with sum(b) >= m*t (every column of A has m ones).

Usage: python3 -I normality_check.py NMAX TMAX
"""
import sys, itertools
from fractions import Fraction as F
from math import gcd

def lp_feasible(A, b, t):
    # variables: lam (k), slack s (n rows), artificial r (n+1 rows)
    n, k = len(A), len(A[0])
    rows = []
    for i in range(n):
        rows.append([F(A[i][j]) for j in range(k)] + [F(int(i == p)) for p in range(n)] + [F(b[i])])
    rows.append([F(1)] * k + [F(0)] * n + [F(t)])
    nv = k + n
    m_ = n + 1
    # tableau with artificials
    T = [r[:nv] + [F(int(i == q)) for q in range(m_)] + [r[-1]] for i, r in enumerate(rows)]
    basis = [nv + i for i in range(m_)]
    ncol = nv + m_
    # objective: minimise sum of artificials -> reduced costs
    def obj_row():
        c = [F(0)] * (ncol + 1)
        for j in range(nv, ncol):
            c[j] = F(1)
        for i, bi in enumerate(basis):
            if c[bi] != 0:
                f = c[bi]
                c = [c[j] - f * T[i][j] for j in range(ncol + 1)]
        return c
    while True:
        c = obj_row()
        enter = next((j for j in range(ncol) if c[j] < 0), None)
        if enter is None:
            break
        best = None
        for i in range(m_):
            if T[i][enter] > 0:
                ratio = T[i][-1] / T[i][enter]
                if best is None or ratio < best[0] or (ratio == best[0] and basis[i] < basis[best[1]]):
                    best = (ratio, i)
        i = best[1]
        piv = T[i][enter]
        T[i] = [v / piv for v in T[i]]
        for q in range(m_):
            if q != i and T[q][enter] != 0:
                f = T[q][enter]
                T[q] = [T[q][j] - f * T[i][j] for j in range(ncol + 1)]
        basis[i] = enter
    val = sum(T[i][-1] for i in range(m_) if basis[i] >= nv)
    return val == 0

def main():
    NMAX, TMAX = int(sys.argv[1]), int(sys.argv[2])
    for n in range(3, NMAX + 1):
        for m in range(2, n):
            A = [[1 if (i - j) % n < m else 0 for j in range(n)] for i in range(n)]  # A[i][j]=1 iff vertex i in arc starting at j
            gens1 = [tuple(A[i][j] for i in range(n)) for j in range(n)]
            for t in range(1, TMAX + 1):
                Gt = set()
                for combo in itertools.combinations_with_replacement(range(n), t):
                    v = [0] * n
                    for j in combo:
                        for i in range(n):
                            v[i] += gens1[j][i]
                    Gt.add(tuple(v))
                bad = 0; checked = 0
                for b in itertools.product(range(t + 1), repeat=n):
                    if sum(b) < m * t:
                        continue
                    integ = any(all(b[i] >= g[i] for i in range(n)) for g in Gt)
                    if integ:
                        continue  # integer feasible => LP feasible
                    checked += 1
                    if lp_feasible(A, b, t):
                        bad += 1
                        print('NOT CLOSED', n, m, t, b, flush=True)
                print(n, m, gcd(n, m), t, 'LP-only points checked', checked, 'violations', bad, flush=True)

main()
