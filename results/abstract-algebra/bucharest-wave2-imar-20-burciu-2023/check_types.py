"""Orthogonality tests for simple perfect integral modular categories (answer.md, Steps 5-6).

For N given on the command line, enumerate every type
    [1, d^(n_d) for d in D(N)],  D(N) = {d > 1 : d^2 | N, d^2 < N, d not a prime power},
with 1 + sum n_d d^2 = N, and apply:

  Test B (budget + gcd, Lemma C): for a simple object X of dimension a, the set
     S_X = {Y != 1 : s_{XY} != 0}
  must satisfy  sum_{Y in S_X} (d_Y / gcd(a, d_Y))^2 <= N / a^2 - 1
  and  gcd{ d_Y^2 / gcd(a, d_Y) : Y in S_X } = 1.
  A "neighbour vector" k = (k_b) counts the members of S_X of each dimension b.

  Test E (edge count, Lemma D): s is symmetric, so for dimension classes a != b
     sum_{X of dim a} k_b(X) = sum_{Y of dim b} k_a(Y);
  the left side lies in [n_a * min k_b, n_a * max k_b] over feasible vectors of class a,
  the right side in [n_b * min k_a, n_b * max k_a]; the intervals must meet.

Output: one line per type with the verdict.
Usage: python -I check_types.py N [N ...]
"""
import itertools
import sys
from math import gcd
from functools import reduce


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def dims(N):
    return [d for d in range(2, int(N ** 0.5) + 1)
            if N % (d * d) == 0 and d * d < N and len(factor(d)) >= 2]


def types(N):
    ds = dims(N)
    out = []

    def rec(i, rem, cur):
        if rem == 0:
            out.append(dict(zip(ds, cur + [0] * (len(ds) - len(cur)))))
            return
        if i == len(ds):
            return
        d2 = ds[i] ** 2
        for k in range(rem // d2 + 1):
            rec(i + 1, rem - k * d2, cur + [k])

    rec(0, N - 1, [])
    return out


def feasible_ranges(N, a, cnt):
    """For class a: return {b: (min k_b, max k_b)} over all feasible neighbour vectors,
    or None if there is none.  A vector k is feasible iff its support T satisfies
    gcd{fac_b : b in T} = 1 and sum_b k_b cost_b <= budget with 1 <= k_b <= n_b on T.
    Exact: the cheapest vector with support T has k_b = 1 on T; the largest k_b for
    b in T is 1 + (budget - base(T)) // cost_b, capped by n_b."""
    budget = N // (a * a) - 1          # N/a^2 is an integer since a^2 | N
    cls = [b for b in cnt if cnt[b] > 0]
    cost = {b: (b // gcd(a, b)) ** 2 for b in cls}
    fac = {b: b * b // gcd(a, b) for b in cls}
    lo = {b: None for b in cls}
    hi = {b: None for b in cls}
    found = False
    for r in range(1, len(cls) + 1):
        for T in itertools.combinations(cls, r):
            if reduce(gcd, [fac[b] for b in T]) != 1:
                continue
            base = sum(cost[b] for b in T)
            if base > budget:
                continue
            found = True
            for b in cls:
                if b in T:
                    mn, mx = 1, min(cnt[b], 1 + (budget - base) // cost[b])
                else:
                    mn, mx = 0, 0
                lo[b] = mn if lo[b] is None else min(lo[b], mn)
                hi[b] = mx if hi[b] is None else max(hi[b], mx)
    if not found:
        return None
    return {b: (lo[b], hi[b]) for b in cls}


def check(N, cnt):
    cls = [b for b in cnt if cnt[b] > 0]
    fr = {}
    for a in cls:
        fr[a] = feasible_ranges(N, a, cnt)
        if fr[a] is None:
            return "excluded by Test B (class %d has no feasible S_X)" % a
    for a, b in itertools.combinations(cls, 2):
        lo1, hi1 = cnt[a] * fr[a][b][0], cnt[a] * fr[a][b][1]
        lo2, hi2 = cnt[b] * fr[b][a][0], cnt[b] * fr[b][a][1]
        if max(lo1, lo2) > min(hi1, hi2):
            return ("excluded by Test E (classes %d,%d: [%d,%d] vs [%d,%d])"
                    % (a, b, lo1, hi1, lo2, hi2))
    return "SURVIVES"


if __name__ == "__main__":
    for N in map(int, sys.argv[1:]):
        ts = types(N)
        print("N=%d  D(N)=%s  types=%d" % (N, dims(N), len(ts)))
        for t in ts:
            tt = {d: n for d, n in t.items() if n}
            print("  type", [[1, 1]] + [[d, n] for d, n in tt.items()],
                  "rank", 1 + sum(tt.values()), ":", check(N, tt))
