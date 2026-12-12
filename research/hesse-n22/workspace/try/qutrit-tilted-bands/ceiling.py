"""Exact method obstruction on the uniform Hesse contact system."""

import sys, json
from pathlib import Path
from fractions import Fraction as F

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from checker import STARDATA, polynomials


def star(v):
    w, same, bx, by, U, V = polynomials(v)

    def at(p):
        return sum(c * F(1, 4) ** k for k, c in enumerate(p))

    return (
        w
        - v
        + 3 * v * same / 81
        + F(24, 81) * (at(U) + at(V) + F(3, 8) * (at(by) - at(bx)))
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    STARDATA[0] = here / "rule.json"
    v = F(3, 4)
    assert star(v) < -F(4, 1000)
    ceiling = star(0) / (star(0) - star(1))
    assert F(74, 100) < ceiling < F(745, 1000)
    # Each pair strategy uses traces 1, normal average cost 1/3 and
    # optimal nonnegative plane loss, so its score <= 1-v-1/3.
    assert 1 - v - F(1, 3) < 0
    print("Hesse fixed distinct-STAR score at 3/4:", star(v))
    print("Zero of that score:", ceiling, "~", float(ceiling))
    print("Pair score upper bound at 3/4:", 1 - v - F(1, 3))
