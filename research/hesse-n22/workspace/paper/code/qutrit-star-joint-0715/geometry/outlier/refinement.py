"""Certify the signed STAR row bound after refinement to ten labeled slots."""
from fractions import Fraction as F

from pairs import binverse, int_coeff, plus, polynomials, root_check, variable_times


def verify_refinement(table):
    v = F(143, 200)
    knots = list(map(F, table["knots"]))
    planes = [list(map(F, plane)) for plane in table["planes"]]
    lo, hi = knots[0], knots[-1]
    assert table["n"] == 10 and F(table["v"]) == v
    assert lo == F(191, 2000) and hi == F(209, 2000)
    assert len(knots) == len(planes) and all(a < b for a, b in zip(knots, knots[1:]))
    raw, collision, bx, by, u, v_poly = polynomials(v)
    for pivot, (a, b, c, pos, neg) in zip(knots, planes):
        assert min(pos, neg) >= 0
        for neighbor in (lo, hi):
            base = plus((neighbor, u), (pivot, v_poly),
                        (1, (-a-(pos-neg)*neighbor, -b, 0, 0)))
            slope = plus((neighbor, by), (-pivot, bx), (1, (-c, 0, 0, 0)))
            far = plus((1, base), (1, slope), (-1, variable_times(slope)))
            assert all(root_check(int_coeff(p), F(0), F(1)) for p in (base, far))
    margins = []
    inverse = binverse(3)
    for i in range(len(knots)-1):
        values = []
        for step in range(4):
            t = F(step, 3)
            w = (1-t)*knots[i] + t*knots[i+1]
            a, b, c, pos, neg = [(1-t)*left+t*right
                                  for left, right in zip(planes[i], planes[i+1])]
            row = (1-w)*a + (F(1, 3)-w)*b + c/3
            row += pos*(1-w)**2/9 - neg*((lo+hi)*(1-w) - 9*lo*hi)
            values.append(raw-v + 3*(v*collision*w*w + row))
        margins.extend(sum(a*b for a, b in zip(row, values)) for row in inverse)
    lower = min(margins)
    assert lower > 0
    print("Ten-slot refinement, all m, weights in", lo, hi, "row surplus >=",
          F(lower.numerator*10**8//lower.denominator, 10**8))
