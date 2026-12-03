"""Exact two-sided bounds on two irreducible ququart deformations of flagged Hesse.

The accompanying threshold replay supplies the algebraic Hesse seed and its
all-label projective roof. Every additional inequality here is rational.
"""
from fractions import Fraction as F
from itertools import product

T_LO = F(78233002283305, 10**14)
T_HI = F(78233002283306, 10**14)
D_LO, D_HI = F(48368, 100000), F(48370, 100000)
OFFSET = -F(17, 25)
MIXTURES = [(F(1, n), k) for n, k in [(500, 6), (190, 5), (145, 4), (110, 3), (85, 2), (65, 0)]]
ROTATIONS = [F(1, n) for n in (10000, 100, 40, 20, 12, 10)]
SCALE = 10**8


def slope(d):
    return (9 - 3*d)/4


def binary_residual(v, s, c):
    # Both residuals are scalar off the span of h and f. On their span
    # they sum to a scalar, hence have a common eigenbasis.
    reserve = 1-v/T_LO
    delta = 2*s*s/3
    offset = (1-v)*delta/4
    for sign, trace_h in [(1, F(1, 3)), (-1, F(1))]:
        scalar = reserve*trace_h/4 + sign*offset
        p = scalar-sign*v*s*s/3
        f = scalar+sign*v*s*s
        if min(scalar, p, f, p*f-(v*c*s)**2/3) < 0:
            return False
    return True


def lower_rotation(s, c):
    lo, hi = 0, int(T_LO*SCALE)+1
    while hi-lo > 1:
        mid = (lo+hi)//2
        if binary_residual(F(mid, SCALE), s, c):
            lo = mid
        else:
            hi = mid
    result = F(lo, SCALE)
    assert binary_residual(result, s, c)
    return result


def upper_rotation(s):
    # At visibility v the change in score is s^2[(1-v)B+vA].
    bounds = []
    for d, t in product((D_LO, D_HI), (T_LO, T_HI)):
        a = d-F(1, 3)+2*OFFSET/3
        b = (1+4*OFFSET+d)/6
        denominator = slope(d)+s*s*(a-b)
        assert denominator > 0
        bounds.append((slope(d)*t-s*s*b)/denominator)
    return max(bounds)


def rounded_up(x):
    return F(-(-x*SCALE//1), SCALE)


def verify(verbose=True):
    # d is the smallest positive singular root. Check a sign change and
    # monotonicity of the sextic on this entire bracket.
    def poly(x):
        return 8*x**6-24*x**4+18*x*x-3
    assert 0 < D_LO < D_HI < F(1, 2)
    assert poly(D_LO) < 0 < poly(D_HI)
    assert 36-96*D_HI**2 > 0
    rows = []
    for eps, splits in MIXTURES:
        # Each branch has the Hesse simulator at t4. Under the coordinate
        # swap, six squared Hesse overlaps change from 1 to 1/4.
        assert 0 < eps < F(1, 2) and 0 <= splits <= 6
        bounds = []
        for d in (D_LO, D_HI):
            denom = slope(d) - eps*(F(3, 2)-d)
            assert denom > 0
            bounds.append(T_HI*slope(d)/denom)
        rows.append(('branch', str(eps), 10+splits, T_LO, rounded_up(max(bounds))))
    for tangent in ROTATIONS:
        s, c = 2*tangent/(1+tangent**2), (1-tangent**2)/(1+tangent**2)
        assert 0 < s*c and s*s+c*c == 1
        rows.append(('coherent', str(tangent), 10, lower_rotation(s,c), rounded_up(upper_rotation(s))))
    assert all(0 < lo < hi < F(79,100) for _,_,_,lo,hi in rows)
    if verbose:
        for family, parameter, n, lo, hi in rows:
            print(f'{family} {parameter}, n={n}: [{lo}, {hi}]')
    return rows


if __name__ == '__main__':
    verify()
