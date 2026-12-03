"""Dyadic corank-one chart, exact rational interpolation budgets."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

C_MIN = Q(57,100)
GRID = 512
B = Q(1689,2000)     # intermediate visibility for every whitened quadruple
def corner_level(key):
    if min(key) >= 112: return Q(86,100)
    if min(key) >= 64: return Q(85,100)
    return Q(1691,2000)
U = Q(1, 3)         # spectral sampling with a binary test
BITS = tuple(product((0, 1), repeat=3))

def vectors(key):
    D = GRID**2 + sum(x*x for x in key)
    rows = [[D*(i == j)-2*key[i]*x for j,x in enumerate(key)] for i in range(3)]
    rows.append([-2*GRID*x for x in key])
    return D, rows

def partition():
    leaves, nodes, counts = [], set(), Counter()
    def visit(lo, side):
        hi = tuple(x+side for x in lo)
        rlo = Q(sum(x*x for x in lo), GRID**2)
        rhi = Q(sum(x*x for x in hi), GRID**2)
        if (any(lo[i] > hi[i+1] for i in (0, 1)) or
                2*Q(max(lo), GRID)+rlo > 1 or
                (rhi < 1 and (1-rhi)**2 > (1-C_MIN)*(1+rhi)**2)):
            counts['outside'] += 1
            return
        sq = Q(side,GRID)**2
        m = Q(max(hi),GRID)**2
        W = corner_level(lo)
        beta = B/U
        a = beta-B/W
        e = sq/2
        err = (beta+a/3)*2*e*(1+rhi)+beta*(e*e+sq*(2*rhi+m))
        # At any admissible point every trace is >= C_MIN.
        lower = (1-B/W)*C_MIN*(1+rlo)**2/3
        if lower > err and (1-B/W)*4*rlo/3 > beta*sq:
            leaves.append((lo,side))
            nodes.update(tuple(sorted(x+side*b for x,b in zip(lo,bit))) for bit in BITS)
            counts[side]+=1
            return
        assert side % 2 == 0
        h=side//2
        for bit in BITS:
            visit(tuple(x+h*b for x,b in zip(lo,bit)),h)
    visit((0,0,0),GRID//2)
    return leaves, sorted(nodes), counts
if __name__ == '__main__':
    ls,ks,ct=partition()
    print(len(ls),len(ks),ct)
