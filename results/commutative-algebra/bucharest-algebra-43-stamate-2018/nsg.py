"""nsg.py -- exact numerical semigroup toolkit (pure Python, mirrors ns.c).

Semigroup given by generators (gcd 1). Apery set w.r.t. m = min generator by
Dijkstra on Z/m.  Provides: membership, minimal generators, Frobenius number,
genus, PF, type, canonical ideal tests, nearly Gorenstein test (generator
criterion, proved in answer.md) and almost symmetric test (definition).
"""
import heapq
from math import gcd
from functools import reduce


class NS:
    def __init__(self, gens):
        gens = sorted(set(int(x) for x in gens if x > 0))
        assert reduce(gcd, gens) == 1, "gcd must be 1"
        self.m = m = gens[0]
        ap = [None] * m
        ap[0] = 0
        pq = [(0, 0)]
        while pq:
            d, r = heapq.heappop(pq)
            if d != ap[r]:
                continue
            for g in gens[1:]:
                w = d + g
                s = w % m
                if ap[s] is None or w < ap[s]:
                    ap[s] = w
                    heapq.heappush(pq, (w, s))
        self.ap = ap
        self.gens = [x for x in gens if not any(
            y < x and self.inH(x - y) and x - y > 0 for y in gens)]
        self.e = len(self.gens)
        self.F = max(ap) - m
        self.genus = sum((ap[r] - r) // m for r in range(m))
        apset = set(ap)
        self.PF = sorted(w - m for w in ap if w != 0 and all(
            (w + g) not in apset or ap[(w + g) % m] != w + g for g in self.gens[1:]))
        if m == 1:
            self.PF = []
        self.t = len(self.PF)

    def inH(self, x):
        return x >= 0 and x >= self.ap[x % self.m]

    def NG(self):
        P = self.PF
        return all(any(all(self.inH(n + f - g) for g in P) for f in P) for n in self.gens) if P else True

    def NG_fail(self):
        P = self.PF
        return [n for n in self.gens if not any(all(self.inH(n + f - g) for g in P) for f in P)]

    def AS(self):
        F = self.F
        P = set(self.PF)
        return all(x in P for x in range(1, F + 1) if not self.inH(x) and not self.inH(F - x))

    def summary(self):
        return dict(gens=self.gens, m=self.m, F=self.F, g=self.genus, e=self.e, t=self.t,
                    NG=self.NG(), AS=self.AS(), PF=self.PF)


if __name__ == "__main__":
    import sys
    for line in sys.stdin:
        v = [int(x) for x in line.split()]
        if v:
            print(NS(v).summary())
