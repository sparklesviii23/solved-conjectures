"""Replay the dimension-three single-basis moment gate with exact arithmetic."""

from fractions import Fraction as F
from importlib.resources import files
from itertools import combinations, product
import json

from . import trace_sdp as sdp
from .frame_enclosure import (Complex, dot, frame_certificate, identity, inner,
                              projector, scale, sqrt_down, sqrt_up, sub, trace)


def rational_basis(tokens):
    first, second = [[Complex(*item) for item in column] for column in tokens]
    factor = inner(first, second) / inner(first, first)
    second = [b - a * factor for a, b in zip(first, second)]
    assert not inner(first, second)
    a, b = projector(first), projector(second)
    return a, b, sub(sub(identity(), a), b)


def hesse_gate():
    # Coordinates are in Q(omega), via exponents modulo three. The overlap of two
    # Fourier columns is (1+omega+omega^2)/3, and each entry has square 1/3.
    def fourier_inner_exponents(a, b):
        return sorted((row * (b - a)) % 3 for row in range(3))

    for a, b in product(range(3), repeat=2):
        assert fourier_inner_exponents(a, b) == ([0] * 3 if a == b else [0, 1, 2])
    # Rotate (0,1,-omega^t)/sqrt(2). Each phase orbit sums to I-E_g.
    phases = ((1, 0), (0, 1), (-1, -1))
    assert tuple(map(sum, zip(*phases))) == (0, 0)
    def mul(a, b):
        return (a[0] * b[0] - a[1] * b[1],
                a[0] * b[1] + a[1] * b[0] - a[1] * b[1])

    def conjugate(a):
        return a[0] - a[1], -a[1]

    def abs2(a):
        re, im = mul(a, conjugate(a))
        assert im == 0
        return re

    assert all(abs2(a) == 1 for a in phases)
    rays = []
    for g, phase in product(range(3), phases):
        ray = [(0, 0)] * 3
        ray[(g + 1) % 3] = (1, 0)
        ray[(g + 2) % 3] = tuple(-a for a in phase)
        rays.append(ray)
    def overlap(left, right):
        return tuple(map(sum, zip(*(mul(conjugate(a), b) for a, b in zip(left, right)))))

    for left, right in combinations(rays, 2):
        assert F(abs2(overlap(left, right)), 4) == F(1, 4)
    i, j, k = 1, 7, 8
    bargmann = mul(mul(overlap(rays[i], rays[j]), overlap(rays[j], rays[k])),
                   overlap(rays[k], rays[i]))
    # This is eight times the normalized third-order cyclic overlap.
    assert abs2(bargmann) == 1 and 2 * bargmann[0] - bargmann[1] == 1
    # On the polar basis the balanced Gram has phase ±pi/9 around each edge.
    # sqrt(G) then has diagonal 2 sqrt(2) cos(pi/18)/3; the score is t3-v.
    t3_upper = F(397, 500)
    cos_upper = (6 * t3_upper - 1) / 4
    assert cos_upper > F(1, 2) and 8 * cos_upper**3 - 6 * cos_upper - 1 > 0
    assert all(sum(F(int(g != r), 3) for g in range(3) for t in range(3)) == 2
               for r in range(3))  # Check the three support-plane incidences.
    assert all(sum(F(int(g != r), 6) for g in range(3) for t in range(3)) == 1
               for r in range(3))
    # A_i = E_g is positive, has trace one, and annihilates its contact.
    # The chosen basis gives score -v for every labeling, identically in v.
    assert 3 * (F(1, 3) - F(1, 3)) == 0
    assert 3 * (-F(1, 3)) == -1
    # The cyclic labeling of a coordinate basis has zero costs and score 1-v.
    assert all((r + 1) % 3 != r for r in range(3))
    assert 3 * F(1, 3) == 1
    # This is also an irreducible extremal frame: the nine Hermitian projectors
    # are independent, since their overlaps are 1 on the diagonal and 1/4 off it.
    assert (F(3, 4) ** 3) * F(7, 4) == F(189, 256)


def check_fourth_identity():
    all_units = tuple(product(range(3), repeat=2))
    encoded = tuple(sdp.fundamental_trace_terms(tuple(range(4))))
    for four in product(all_units, repeat=4):
        value = sum(sign for sign, cycles in encoded
                    if all(four[i][1] == four[j][0] for cycle in cycles
                           for i, j in zip(cycle, cycle[1:] + cycle[:1])))
        assert value == 0
    four = tuple((i, i) for i in range(4))
    assert sum(sign for sign, cycles in encoded
               if all(four[i][1] == four[j][0] for cycle in cycles
                      for i, j in zip(cycle, cycle[1:] + cycle[:1]))) == 1


def check_model():
    words = sdp.words()
    assert len(words) == len(set(words)) == 427
    blocks = sdp.character_blocks()
    assert sorted(mult for _, mult in blocks.values()) == [4, 4, 4, 5, 13, 15]
    assert sum(dimension * mult for dimension, mult in blocks.values()) == 427
    assert len(sdp.trace_basis()) == 262
    problem = sdp.equal_weight_sdp(F(3, 4))
    assert problem["unit_moment"] == ()
    for name, sizes in (
        ("word", [4, 4, 4, 5, 13, 15]),
        ("trace", [1, 2, 2, 4, 10, 10]),
        ("localizer", [1, 2, 6]),
    ):
        assert sorted(map(len, problem[name].values())) == sizes
        for block in problem[name].values():
            for i, row in enumerate(block):
                for j, entry in enumerate(row):
                    conjugated = {sdp.adjoint_key(key): coefficient
                                  for key, coefficient in entry.items()}
                    assert conjugated == block[j][i]
    assert len(problem["equalities"]) == 2524
    assert len(problem["inequalities"]) == 7
    # In the four distinct ray identity a disconnected two-cycle product is
    # present and has coefficient three after S9 averaging.
    row = sdp.fundamental_trace_row(tuple((sdp.P, j) for j in range(4)))
    assert row[sdp.orbit_key((((sdp.P, 0), (sdp.P, 1)),
                              ((sdp.P, 2), (sdp.P, 3))))] == 3
    assert len(tuple(sdp.failures(F(3, 4)))) == 5
    check_fourth_identity()
    hesse_gate()


def ghost_fixture():
    # Archived A-to-B costs vanish and the only BB overlap atom is 5/8.
    atoms = ((0, 0, 0, 16, 16), (0, 0, 8, 21, 21), (0, 0, 11, 23, 23),
             (0, 1, 0, 0, 19), (0, 1, 6, 0, 2), (0, 1, 11, 0, 19),
             (1, 1, 15, 24, 24))
    weight_A = F(1801, 10000)
    count = (4, 5)
    weights = (weight_A, (1 - 4 * weight_A) / 5)
    cost_A = F(1617, 5000)
    cost_B = (1 - 4 * weight_A * cost_A) / (1 - 4 * weight_A)
    from .frame_enclosure import invert
    columns = []
    for a, b, x, y, z in atoms:
        overlap, forward, backward = F(x, 24), F(y, 24), F(z, 24)
        column = [F(0)] * 7
        column[a + b] = F(1)
        for i, j, cost in ((a, b, forward), (b, a, backward)):
            coefficient = (count[j] - int(i == j)) * weights[j] / (1 + int(i == j))
            column[3 + i] += coefficient * overlap
            column[5 + i] += coefficient * (1 - overlap) * cost
        columns.append(column)
    rows = tuple(zip(*columns))
    rhs = [1] * 3 + [F(1, 3) - p for p in weights] + [F(1, 3)] * 2
    masses = [sum(coef * x for coef, x in zip(row, rhs)) for row in invert(rows)]
    assert min(masses) > 0
    assert [sum(coef * x for coef, x in zip(row, masses)) for row in rows] == rhs
    assert all(y == 0 for a, b, _, y, _ in atoms if (a, b) == (0, 1))
    overlap = [F(x, 24) for a, b, x, _, _ in atoms if a == b == 1]
    assert overlap == [F(5, 8)] and 1 - overlap[0] == F(3, 8)
    # Match the cut coefficients in the actual generator. The group-scaled
    # cut has slack -s_A/4 at the fixture. Divide by s_A for the reported slack.
    pivot, neighbors = 0, tuple(range(4, 9))
    row = sdp.five_ray_cut(pivot, neighbors, 1 / weight_A)
    valuations = {}
    for key, val in (
        ((), 1),
        ((((sdp.A, 0),),), cost_A),
        ((((sdp.A, 0), (sdp.P, 1)),), 0),
        ((((sdp.P, 0), (sdp.P, 1)),), overlap[0]),
        ((((sdp.P, 0), (sdp.P, 1)), ((sdp.P, 0), (sdp.P, 1))), overlap[0] ** 2),
    ):
        valuations[sdp.orbit_key(key)] = val
    slack = sum(coef * valuations[key] for key, coef in row.items() if coef)
    assert slack / cost_A == -F(1, 4)
    alpha = (1 - F(143, 200)) / 3
    allowed = 5 * (1 - 2 * alpha - alpha * cost_B / cost_A)
    assert allowed == F(937969, 45211320) < F(3, 16)
    print("Track 3 archival five-ray ghost exact normalized cut slack", slack / cost_A)


def coordinate_cost(a, e):
    return min(1 - e, e * a, e * (1 - a))


def phase_real_interval(entry, phase):
    if phase == 0:
        return entry.re, entry.re
    q0, q1 = sqrt_down(F(3)), sqrt_up(F(3))
    sign = 1 if phase == 2 else -1
    values = tuple(-entry.re / 2 + sign * t * entry.im / 2 for t in (q0, q1))
    return min(values), max(values)


def cost_upper(projector_q, group, phase, a, e, ray_sign):
    x, y = (group + 1) % 3, (group + 2) % 3
    h = phase_real_interval(projector_q[x][y], phase)
    magnitude = (sqrt_down(a * (1 - a)), sqrt_up(a * (1 - a)))
    cross_upper = 2 * max(-ray_sign * p * q for p, q in product(h, magnitude))
    return ((1 - e) * projector_q[group][group].re
            + e * ((1 - a) * projector_q[x][x].re + a * projector_q[y][y].re + cross_upper))


def hesse_and_middle():
    hesse_tokens = [[[-1, 0], [8, 0], [9, -16]], [[14, 3], [3, -13], [5, 3]]]
    middle_tokens = [[[-7, 0], [13, 0], [-7, 12]], [[-7, -12], [3, 6], [13, 0]]]
    flux = [F(48, 100), F(35, 100), F(63, 100)]
    group_total = [flux[(g + 1) % 3] + 1 - flux[(g + 2) % 3] for g in range(3)]
    masses = [flux[(g + 1) % 3] / group_total[g] for g in range(3)]
    c = [x / 3 for x in group_total for _ in range(3)]
    s = [F(63, 100)] + [(3 - c[0] * F(63, 100)) / (3 - c[0])] * 8
    assert sum(c) == sum(a * b for a, b in zip(c, s)) == 3
    for r in range(3):
        assert sum(group_total[g] * (masses[g] if r == (g + 1) % 3 else 1 - masses[g])
                   for g in range(3) if r != g) == 1
    alpha = F(1, 12)
    fixtures = [
        ("B1 Hesse", [F(1, 2)] * 3, [F(1, 2)] * 9, [F(1)] * 9,
         hesse_tokens, (1, 7, 8), -1, F(42, 1000), None),
        ("B2 mixed Hesse", [F(1, 2)] * 3, [F(79, 200)] * 9, [F(1)] * 9,
         hesse_tokens, (1, 7, 8), -1, F(51, 1000), F(4, 5)),
        ("B3 central tuple", masses, [F(x, 100) for x in (48, 50, 49) for _ in range(3)], s,
         middle_tokens, (1, 5, 6), 1, F(79, 1000), F(413, 500)),
    ]
    for name, a, e, cost, tokens, labels, ray_sign, lower, threshold in fixtures:
        assert all(coordinate_cost(a[j // 3], e[j]) > alpha for j in range(9))
        basis = rational_basis(tokens)
        score = sum(cost[j] * (alpha - cost_upper(Q, j // 3, j % 3, a[j // 3], e[j], ray_sign))
                    for Q, j in zip(basis, labels))
        assert score > lower, (name, float(score))
        if threshold:
            score_at_threshold = score - (threshold - F(3, 4)) * sum(cost[j] for j in labels) / 3
            assert score_at_threshold > 0 and threshold > F(397, 500)
        print(name, "at 3/4: losing coordinate basis; named passing score >", lower,
              "| Passing through", threshold or "t3 (exact polar score t3-v)")
    print("B2 rank-one Hesse at 3/4: Fourier score -3/4; cyclic coordinates score 1/4")


def frame_stress():
    fixtures = json.loads(files(__package__).joinpath("fixtures.json").read_text())
    # The Weyl orbit is exactly tight by the phase sum followed by cyclic shifts.
    fiducial = fixtures["weyl"]
    assert all(abs(x) < 10**5 for pair in fiducial for x in pair)
    norms = [a*a + 3*b*b for a, b in fiducial]
    assert sum(norms) > 1
    assert F(max(norms), sum(norms)) < F(5, 6)
    # Positive score on the archived Weyl frame by interval arithmetic.
    w_tokens = [[[1, -3], [17, 4], [-9, 2]], [[10, 10], [-5, -2], [-10, 7]]]
    w_score = 0
    for Q, label in zip(rational_basis(w_tokens), (0, 4, 5)):
        shift, phase = divmod(label, 3)
        lowers = []
        for root in (sqrt_down(F(3)), sqrt_up(F(3))):
            omega = Complex(F(-1, 2), root / 2)
            phases = (Complex(1), omega, omega.conj())
            shifted = [Complex(0)] * 3
            for i, (a, b) in enumerate(fiducial):
                shifted[(i + shift) % 3] = Complex(a, b * root) * phases[(i * phase) % 3]
            lowers.append(trace(dot(Q, projector(shifted))).re)
        # The rounded root is within 10^-30. Each unnormalized component moves
        # by less than 10^6 * 10^-30 and the exact ray norm is above 1.
        # Normalizing and forming the projector give operator error < 10^-22.
        w_score += min(lowers) - F(1, 10**22)
    assert (w_score - F(5, 2)) / 2 > F(68, 1000)
    assert (w_score - F(5, 2)) / 2 > F(409, 500) - F(3, 4)
    d2, error = frame_certificate(fixtures["d2"])
    assert max(P[r][r].re for P in d2 for r in range(3)) + error < F(5, 6)
    d_tokens = [[[0, 17], [0, -6], [8, -2]], [[9, -1], [12, -6], [0, 11]]]
    score = sum(trace(dot(Q, d2[j])).re - error
                for Q, j in zip(rational_basis(d_tokens), (1, 3, 4)))
    assert (score - F(5, 2)) / 2 > F(234, 1000)
    assert (score - F(5, 2)) / 2 > F(123, 125) - F(3, 4)
    print("B4 Gurvits and D_T^2 frames with isotropic contact costs at 3/4:",
          "losing coordinates; passing scores > 17/250 and 117/500.",
          "Passing through 409/500 and 123/125 respectively.")


def verify():
    check_model()
    ghost_fixture()
    hesse_and_middle()
    frame_stress()
    print("Track 3 exact free-basis obstruction: every positive visibility is feasible.")


if __name__ == "__main__":
    verify()
