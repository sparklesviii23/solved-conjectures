# vbetti.py N : all one-point extensions H = L u {F(L)} of 3-generated symmetric L = <be, ae, ad+bc>
# (gcd(a,b) = gcd(e,n3) = 1, a,b,e >= 2, 0 <= c < a, d >= 0, c >= 2 if d = 0, d >= 2 if c = 0)
# with F(L) <= N; prints "n1 n2 n3 n4" for ../check4 (Theorem V1 predicts e=4, t=3, Betti 1,6,8,3).
import sys
from math import gcd
N = int(sys.argv[1]); seen = set()
for e in range(2, N + 1):
    for a in range(2, N + 1):
        if e * (a * 2 - a - 2) > N: break
        for b in range(2, N + 1):
            if e * (a * b - a - b) > N: break
            if gcd(a, b) != 1: continue
            for c in range(0, a):
                for d in range(0, N + 1):
                    n3 = a * d + b * c
                    if (d == 0 and c < 2) or (c == 0 and d < 2): continue
                    F = (e - 1) * n3 + e * (a * b - a - b)
                    if F > N: break
                    if gcd(e, n3) != 1: continue
                    g = tuple(sorted((b * e, a * e, n3, F)))
                    if g in seen: continue
                    seen.add(g); print(*g)
