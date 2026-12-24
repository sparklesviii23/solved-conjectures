#!/usr/bin/env python3
"""Compare computed depth(S/J_{n,m}^t) with every statement of arXiv 2303.15032 that applies.

Reads lines 'n m d t depth bound OK' from the log files given as arguments.
Checks: (a) conjecture depth >= d-1; (b) Thm 2.10(1) depth <= phi(n-1,m,t)+1;
(c) Thm 2.5 depth <= d-1 (d>1) / depth = 0 (d=1) for t >= t0; (d) Thm 3.1 (m=n-1);
(e) Thm 3.4 (n=mt-1 => 0; n>=mt => phi(n-1,m,t) <= depth <= phi+1);
(f) Minh-Trung-Vu formula ceil((n-t+1)/3) for m=2, 2<=t<(n+1)/2 (quoted in the paper).
Usage: python3 -I compare_paper.py LOG [LOG ...]
"""
import sys
from math import gcd

def phi(n, m, t):
    if t <= n + 1 - m:
        a = n - t + 2
        return a - a // (m + 1) - (-(-a // (m + 1)))
    return m - 1

def t0(n, m):
    d = gcd(n, m)
    for t in range(n - 1, 0, -1):
        if (m * t - d) % n == 0 and (m * t - d) // n >= 1:
            return t
    return None

rows = {}
for f in sys.argv[1:]:
    for line in open(f):
        p = line.split()
        if len(p) >= 5 and p[4].lstrip('-').isdigit():
            rows[(int(p[0]), int(p[1]), int(p[3]))] = int(p[4])

viol = []
counts = dict(a=0, b=0, c=0, d=0, e=0, f=0)
for (n, m, t), dep in sorted(rows.items()):
    d = gcd(n, m)
    counts['a'] += 1
    if dep < d - 1: viol.append(('conjecture', n, m, t, dep))
    counts['b'] += 1
    if dep > phi(n - 1, m, t) + 1: viol.append(('Thm2.10', n, m, t, dep))
    T0 = t0(n, m)
    if T0 is not None and t >= T0:
        counts['c'] += 1
        if (d == 1 and dep != 0) or (d > 1 and dep != d - 1):
            viol.append(('Thm2.5+conj equality', n, m, t, dep, T0))
    if m == n - 1:
        counts['d'] += 1
        if dep != (n - t - 1 if t <= n - 2 else 0): viol.append(('Thm3.1', n, m, t, dep))
    if t >= 2 and n == m * t - 1:
        counts['e'] += 1
        if dep != 0: viol.append(('Thm3.4(1)', n, m, t, dep))
    if t >= 2 and n >= m * t:
        counts['e'] += 1
        if not (phi(n - 1, m, t) <= dep <= phi(n - 1, m, t) + 1): viol.append(('Thm3.4(3)', n, m, t, dep))
    if m == 2 and 2 <= t < (n + 1) / 2:
        counts['f'] += 1
        if dep != -(-(n - t + 1) // 3): viol.append(('MTV', n, m, t, dep))

print('cases', len(rows), 'checks per item', counts)
print('violations', len(viol))
for v in viol: print(v)
