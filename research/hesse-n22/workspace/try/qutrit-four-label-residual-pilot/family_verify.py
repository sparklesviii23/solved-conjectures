"""Exact interval cover for one antipodal pair and a symmetric pair.

At t=tan(theta/2), z=(1+it)/(1-it). Use directions (1,±1,0) and
(1,0,z),(1,0,conj(z)), normalized. For either moving ray the distance
between projectors at t and u equals
  |z(t)-z(u)|/2 = |t-u| / sqrt((1+t^2)(1+u^2)).
Checking neighboring center gaps therefore certifies the whole interval.
"""
import argparse
from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
# Isolated mode omits the script directory; this imports the sibling stdlib checker.
sys.path.insert(0, str(HERE))
from verify import check_blocks, check_radius, require

LABELS = (0, 1, 2, 3)
LEFT = F(4, 7)
RIGHT = F(1)
CENTER_RADIUS = F(3, 100)
EXTRA_RADIUS = F(1, 125)


def family_rays(t):
    p, q = t.numerator, t.denominator
    norm = q*q + p*p
    a, b = q*q - p*p, 2*p*q
    return [
        [[1, 1, 0], [0, 0, 0]], [[1, -1, 0], [0, 0, 0]],
        [[norm, 0, a], [0, 0, b]], [[norm, 0, a], [0, 0, -b]],
    ]


def check_family(data):
    require(LEFT >= 0 and 3*LEFT**2 <= 1, "left endpoint misses theta=pi/3")
    check_radius(CENTER_RADIUS)
    points = []
    for case in data:
        t = F(*case["t"])
        require(LEFT <= t <= RIGHT, "center outside parameter interval")
        points.append(t)
        check_blocks(case, LABELS, family_rays(t))
    points.sort()
    require(bool(points) and points[0] == LEFT and points[-1] == RIGHT,
            "missing endpoint")
    for a, b in zip(points, points[1:]):
        furthest = (b-a) / (2*(1 + LEFT*LEFT))
        require(furthest + EXTRA_RADIUS <= CENTER_RADIUS, "gap between center neighborhoods")


def mutations(original):
    def must_reject(changed):
        try:
            check_family(changed)
        except ValueError:
            return
        raise RuntimeError("mutation survived")
    must_reject(original[1:])
    changed = deepcopy(original)
    del changed[len(changed)//2]
    must_reject(changed)
    changed = deepcopy(original)
    changed[0]["rays"][2][1][2] += 1
    must_reject(changed)
    changed = deepcopy(original)
    changed[0]["blocks"][0]["first"][0] = -1
    must_reject(changed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mutations", action="store_true")
    args = parser.parse_args()
    saved = json.loads((HERE / "family_certificates.json").read_text())
    check_family(saved)
    print(f"PASS exact: {len(saved)} rational centers at visibility 4/5.")
    print("PASS exact: visibility >= 3/4 for pi/3 <= theta <= pi/2.")
    print("PASS exact: each of the four projectors may also move independently by 1/125.")
    if args.mutations:
        mutations(saved)
        print("PASS exact: 4/4 family mutations rejected.")
