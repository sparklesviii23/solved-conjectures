"""Signed STAR with one distinguished weight and eight ordinary contact weights."""
from fractions import Fraction as F
from itertools import product

from pairs import int_coeff, plus, polynomials, root_check, variable_times
from near_sic import quadratic_min


def verify_cell(cell):
    v = F(143, 200)
    raw, collision, bx, by, u_poly, v_poly = polynomials(v)
    t_low, t_high, tolerance = map(F, cell["range"])
    assert 0 <= t_low < t_high <= F(1, 3) and tolerance > 0
    regular = ((1 - t_high) / 8 - tolerance, (1 - t_low) / 8 + tolerance)
    assert regular[0] > 0
    ranges = (regular, (t_low, t_high))
    row_bounds = []
    for pivot, plane in enumerate(cell["planes"]):
        regular_intercept, exceptional_intercept, b, c = map(F, plane)
        intercepts = (regular_intercept, exceptional_intercept)
        neighbor_classes = (0, 1) if pivot == 0 else (0,)
        for neighbor in neighbor_classes:
            for wi, wj in product(ranges[pivot], ranges[neighbor]):
                base = plus((wj, u_poly), (wi, v_poly),
                            (1, (-intercepts[neighbor], -b, 0, 0)))
                slope = plus((wj, by), (-wi, bx), (1, (-c, 0, 0, 0)))
                far = plus((1, base), (1, slope), (-1, variable_times(slope)))
                for polynomial in (base, far):
                    if not root_check(int_coeff(polynomial), F(0), F(1)):
                        return None

        def row_at(exceptional_neighbor_mass):
            constant = (regular_intercept + b / 3 + c / 3
                        + (exceptional_intercept - regular_intercept) * exceptional_neighbor_mass)
            return quadratic_min(constant, -regular_intercept - b,
                                 v * collision, *ranges[pivot])

        exceptional_mass = ranges[1] if pivot == 0 else (F(0),)
        row_bounds.append(raw - v + 3 * min(map(row_at, exceptional_mass)))

    m_low, m_high = F(8, 25), F(33, 50)
    mass_low = max(m_low * t_low, t_low * (1-v) / (v * (2-3*t_low)))
    mass_high = min((3 / (1-v)-2) * m_high * t_high,
                    t_high * (1+2*v) / (1-v+3*v*t_high),
                    1-m_low * (1-t_high))
    regular_bound, exceptional_bound = row_bounds
    surplus = min(regular_bound + mass * (exceptional_bound - regular_bound)
                  for mass in (mass_low, mass_high))
    return surplus if surplus > 0 else None


def verify_outliers(tables):
    """Verify full continuity in t, every support plane, and its positive surplus."""
    domains=[(0,F(1,3),1000),(0,F(49,1000),300),
             (F(71,1000),F(123,500),300),(F(147,500),F(1,3),300)]
    assert len(tables)==len(domains)
    for cells,(left,right,den) in zip(tables,domains):
        margins=[]
        for cell in cells:
            lo,hi,eta=map(F,cell["range"])
            assert lo==left and eta==F(1,den) and len(cell["planes"])==2
            assert all(len(plane)==4 for plane in cell["planes"])
            score=verify_cell(cell)
            assert score is not None and score>0
            margins.append(score)
            left=hi
        assert left==right and margins
        floor=min(margins)*10**8
        print("Eight regular weights with thickness",F(1,den),"and distinguished weight in",
              (cells[0]["range"][0],str(right)),"cells",len(cells),"surplus >=",
              F(floor.numerator//floor.denominator,10**8))
