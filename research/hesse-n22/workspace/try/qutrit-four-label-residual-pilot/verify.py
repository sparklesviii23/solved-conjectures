"""Exact four-label mixture on rays 0, 2, 5, 6 of the archived survivor.

Each block is an ordered triple of positive Hermitian matrices of common
trace m whose sum is mI. After division by m it is a mixture of orthonormal
basis measurements: if all ranks are >=2, Hermitian perturbations supported
on the three ranges have real dimension >=12. Their sum and individual
traces impose at most 9+2 independent conditions, giving a nonzero
two-sided feasible perturbation. An extreme point therefore has a rank-one
effect, necessarily a unit projector. The other two effects sum to its
orthogonal complement and are jointly diagonalizable there; a trace-one
qubit effect and its complement mix the two assignments of that basis.
Finite-dimensional compact convexity now gives the claim for every block.
Slots carrying the same label are merged after the mixture is taken.

The central inequalities imply the neighborhood guarantee using a fixed
mixture. For an effect E of trace t, ||Q sqrt(E)|| <= sqrt(t/15).
Moving the ray projector by d in operator norm increases this norm by
at most d sqrt(t). The rational test below proves (sqrt(1/15)+d)^2
<= 1/12. The three unused ray projectors can be arbitrary.
"""
import argparse
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path

LABELS = (0, 2, 5, 6)
# The real and imaginary integer coordinates at the four zero-based indices
# in qutrit-three-ray-selflock/survivor.json, before unit normalization.
RAYS = [
    [[582, 7719, -6068], [-984, 414, -1457]],
    [[-285, 5824, 3828], [298, -435, 7146]],
    [[2925, 412, 5816], [7574, -242, 185]],
    [[6923, -6845, -1345], [-1633, -716, 475]],
]
I = [[F(i == j) for j in range(6)] for i in range(6)]
ZERO = [[F(0) for _ in range(6)] for _ in range(6)]


def require(test, message):
    if not test:
        raise ValueError(message)


def add(a, b):
    return [[x + y for x, y in zip(v, w)] for v, w in zip(a, b)]


def scale(a, s):
    return [[x * s for x in row] for row in a]


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def realify(re, im):
    return [x + [-v for v in y] for x, y in zip(re, im)] + [
        y + x for x, y in zip(re, im)]


def projector(ray):
    re, im = ray
    norm = sum(x*x + y*y for x, y in zip(re, im))
    a = [[F(re[i]*re[j] + im[i]*im[j], norm) for j in range(3)] for i in range(3)]
    b = [[F(im[i]*re[j] - re[i]*im[j], norm) for j in range(3)] for i in range(3)]
    return realify(a, b)


def unpack(m, coordinates):
    require(len(coordinates) == 8 and all(type(x) is int for x in coordinates),
            "invalid slot coordinates")
    re = [[F(0) for _ in range(3)] for _ in range(3)]
    im = [[F(0) for _ in range(3)] for _ in range(3)]
    re[0][0], re[1][1] = map(F, coordinates[:2])
    re[2][2] = m - re[0][0] - re[1][1]
    for k, (i, j) in enumerate(combinations(range(3), 2)):
        re[i][j] = re[j][i] = F(coordinates[2 + 2*k])
        im[i][j] = F(coordinates[3 + 2*k])
        im[j][i] = -im[i][j]
    return realify(re, im)


def positive_definite(a):
    require(a == [list(row) for row in zip(*a)], "nonsymmetric realification")
    while a:
        pivot = a[0][0]
        if pivot <= 0:
            return False
        a = [[a[i][j] - a[i][0] * a[0][j] / pivot
              for j in range(1, len(a))] for i in range(1, len(a))]
    return True


def check_blocks(data, label_set, expected_rays):
    require(data["rays"] == expected_rays, "ray coordinates differ from the selected quartet")
    effects = {label: ZERO for label in label_set}
    traces = dict.fromkeys(label_set, 0)
    total = 0
    for block in data["blocks"]:
        labels = block["labels"]
        mass = block["mass"]
        require(type(mass) is int and mass > 0, "invalid block mass")
        require(len(labels) == 3 and all(i in label_set for i in labels), "invalid labels")
        total += mass
        a = unpack(mass, block["first"])
        b = unpack(mass, block["second"])
        c = add(scale(I, mass), scale(add(a, b), -1))
        for label, slot in zip(labels, (a, b, c)):
            require(positive_definite(slot), "slot is not strictly positive")
            effects[label] = add(effects[label], slot)
            traces[label] += mass

    sum_effects = ZERO
    central_budget = F(1, 15)
    for label, ray in zip(label_set, expected_rays):
        e = effects[label]
        t = traces[label]
        require(t > 0 and sum(e[i][i] for i in range(6)) == 2*t, "invalid effect trace")
        q = add(I, scale(projector(ray), -1))
        leakage = multiply(q, multiply(e, q))
        require(positive_definite(add(scale(I, t*central_budget), scale(leakage, -1))),
                "excess leakage at label " + str(label))
        sum_effects = add(sum_effects, e)
    require(sum_effects == scale(I, total), "normalization failed")


def check_radius(radius):
    central_budget = F(1, 15)
    remaining = F(1, 12) - central_budget - radius*radius
    require(radius >= 0 and remaining >= 0 and
            remaining**2 >= 4 * central_budget * radius**2, "radius too large")


def check(data, radius=F(3, 100)):
    check_blocks(data, LABELS, RAYS)
    check_radius(radius)


def mutation_tests(original):
    def must_reject(data, **options):
        try:
            check(data, **options)
        except ValueError:
            return
        raise RuntimeError("mutation survived")
    changed = deepcopy(original)
    changed["rays"][0][0][0] += 1
    must_reject(changed)
    changed = deepcopy(original)
    changed["blocks"][0]["first"][0] = -1
    must_reject(changed)
    changed = deepcopy(original)
    changed["blocks"][0]["labels"] = list(reversed(changed["blocks"][0]["labels"]))
    must_reject(changed)
    must_reject(original, radius=F(1, 25))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mutations", action="store_true")
    args = parser.parse_args()
    saved = json.loads(Path(__file__).with_name("certificate.json").read_text())
    check(saved)
    print(f"PASS exact: {len(saved['blocks'])} blocks, labels {LABELS}, center visibility >= 4/5.")
    print("PASS exact: visibility >= 3/4 throughout closed projector radius 3/100; other rays arbitrary.")
    if args.mutations:
        mutation_tests(saved)
        print("PASS exact: 4/4 injected mutations rejected.")
