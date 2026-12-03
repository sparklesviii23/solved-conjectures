"""Certified finite-design tests and a weight-independent isotropic Gibbs cap."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

ORDER = 128
BETAS = (1, 2, 4, 8, 16, 32)
# Lower endpoints in units of 10^-6. The verifier checks the next grid point.
CELLS = {
    3: ((21280,43380,89475,184191,349607,545121),
        (42990,88316,183518,370972,629037,812502),
        (215085,261846,345296,468091,609915,740069)),
    4: ((8487,17284,35794,76234,166328,336098),
        (17130,35186,74012,161219,351639,626770),
        (218147,241616,286516,363884,475769,612098))
}

@lru_cache(None)
def series(a, dimension=1, offset=0, order=ORDER):
    """Taylor sum for E[X^offset exp(a X)], X ~ Beta(1, dimension-1)."""
    term = F(1, comb(dimension + offset - 1, offset))
    value = term
    for j in range(1, order + 1):
        term *= a * (j + offset) / (j * (dimension - 1 + j + offset))
        value += term
    return value

def exp_tail(a, order):
    # Uniform on 0 <= X <= 1, hence valid for designs and Haar.
    assert 0 <= a < order + 2
    term = F(1)
    for j in range(1, order + 2):
        term *= a / j
    return term / (1 - a / (order + 2))

def interval(a, dimension=1, offset=0):
    a = F(a)
    order = ORDER - offset
    lo = series(a, dimension, offset, order)
    return lo, lo + exp_tail(a, order)

def certify_log_cell(d, beta, cell, partition):
    low = F(cell, 10**6)
    high = low + F(1, 10**6)
    shift = F(d, d-1) - 1
    assert interval(beta * (low + shift))[1] < partition[0]
    assert partition[1] < interval(beta * (high + shift))[0]

def certify_design():
    # Shifted Jacobi polynomial for Gauss integration under (r+1)(1-x)^r.
    n = 65
    for r in range(3):
        coeff = [(-1)**j * comb(n,j) * comb(n+r+j,j) for j in range(n+1)]
        moments = [F(1, comb(r+1+j,j)) for j in range(2*n)]
        assert all(sum(c*m for c,m in zip(coeff, moments[j:])) == 0 for j in range(n))
    assert 2*n-1 >= ORDER

def verify():
    certify_design()
    output = {}
    for d, cells in CELLS.items():
        rows = []
        for beta, (zcell, dcell, capcell) in zip(BETAS, zip(*cells)):
            a = F(beta, d-1)
            base = interval(a, d)
            first = interval(a, d, 1)
            certify_log_cell(d, beta, zcell, (base[0]**d,base[1]**d))
            gain = lambda ratio: 1-F(d,d-1)*(1-ratio)
            assert F(dcell,10**6) <= gain(first[0]/base[1])
            assert gain(first[1]/base[0]) < F(dcell+1,10**6)
            lo, hi = interval(2*a, 2)
            for m in range(3,d+1):
                left, right = interval(a, m)
                lo *= left
                hi *= right
            certify_log_cell(d, beta, capcell, (lo,hi))
            rows.append([beta,zcell,dcell,capcell])
        output[str(d)] = rows
        for k in (1,2,3,4,6,8):
            m = F(1, comb(k+d-1,k))
            next_m = F(1, comb(k+d,k+1))
            assert (d*next_m/m-1)/(d-1) == F(k,k+d)
    return output

if __name__ == "__main__":
    print(verify())
