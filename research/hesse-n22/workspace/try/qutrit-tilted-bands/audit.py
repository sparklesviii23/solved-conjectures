"""Small independent rational checks of the pair expansion and interpolation.
These cross-check formulas on fixtures. verify.py performs the full proof replay.
"""

from pathlib import Path
import sys, json, random
from fractions import Fraction as F
from math import comb

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root))
import checker as C

C.STARDATA[0] = root / "rule.json"


def poly(p, x):
    return sum(c * x**i for i, c in enumerate(p))


def audit():
    rng = random.Random(301)
    w, same, bx, by, U, V = C.polynomials(F(18, 25))
    for file in sorted((root / "bands").glob("*.json")):
        data = json.loads(file.read_text())
        v = F(data["v"])
        alpha = (1 - v) / 3
        P = list(map(F, data["P"]))
        S = list(map(F, data["S"]))
        rows = {
            tuple(n): [F(t, data["scale"]) for t in vals]
            for n, vals in zip(data["nodes"], data["values"])
        }
        cells = list(C.required_cells(v, F(data["ml"]), P, S))

        def corners():
            a, b = rng.choice(cells)
            l, m = F(rng.randrange(101), 100), F(rng.randrange(101), 100)
            return [
                (i, j, p * s)
                for i, p in [(a, 1 - l), (a + 1, l)]
                for j, s in [(b, 1 - m), (b + 1, m)]
            ]

        def fields(T):
            pi = sum(P[i] * f for i, j, f in T)
            si = sum(S[j] * f for i, j, f in T)
            vals = [sum(rows[i, j][k] * f for i, j, f in T) for k in range(5)]
            return pi, si, *vals

        for _ in range(32):
            T, R = corners(), corners()
            u = F(rng.randrange(101), 100)
            x = 1 - u * u
            y, z = [u * u * F(rng.randrange(101), 100) for _ in range(2)]

            def edge(left, right):
                p, s, A, B, D, E, L = left
                q, t, H, J, N, Z, M = right
                cost = (1 - u) * (s * y + t * z) / 2
                charge = F(data["multipliers"][2]) + (L + M) / 2
                constant = (s * q + t * p) * poly(U, x) + (s * p + t * q) * poly(V, x)
                constant += s * y * (q * poly(by, x) - p * poly(bx, x)) + t * z * (
                    p * poly(by, x) - q * poly(bx, x)
                )
                constant -= A + H + x * (B + J) + y * D + z * N + t * E + s * Z
                constant += alpha * (1 - x) * (L * t + M * s) / 2
                return constant - charge * cost, charge

            actual, charge = edge(fields(T), fields(R))
            _, s, *_ = fields(T)
            _, t, *_ = fields(R)
            lifted = 0
            for i, j, p in T:
                for k, l, q in R:
                    low, high = S[max(j - 1, 0)], S[min(j + 1, len(S) - 1)]
                    l2, h2 = S[max(l - 1, 0)], S[min(l + 1, len(S) - 1)]
                    a, d = C.angle(low, h2, F(data["K"]))
                    b, e = C.angle(l2, high, F(data["K"]))
                    gain = (
                        x
                        * (
                            (a - u * d) * low * y
                            - (a + u * d) * h2 * z
                            + (b - u * e) * l2 * z
                            - (b + u * e) * high * y
                        )
                        / 2
                    )
                    gap = u * (s * y + t * z) + 2 * gain
                    assert (
                        gap <= 0
                        or gap**2
                        <= u * u * (s * y + t * z) ** 2 + x * (s * y - t * z) ** 2
                    )
                    const, h = edge(fields([(i, j, F(1))]), fields([(k, l, F(1))]))
                    lifted += p * q * (const + h * gain)
            excess = 2 * (lifted - actual) + charge * u * (s * y + t * z)
            assert excess <= 0 or excess**2 <= charge**2 * (
                u * u * (s * y + t * z) ** 2 + x * (s * y - t * z) ** 2
            )
    print(
        "Exact checks of tilted cost and bilinear interpolation on 1248 rational fixtures passed"
    )
    for _ in range(100):
        p = [rng.randrange(-1000, 1000) for _ in range(7)]
        a, b = sorted([F(rng.randrange(101), 100) for _ in range(2)])
        M = C.transform(1 - b * b, 1 - a * a)
        controls = [F(sum(x * y for x, y in zip(row, p)), 60 * C.GRID**6) for row in M]
        for j in range(7):
            t = F(j, 6)
            assert poly(p, a + t * (b - a)) == sum(
                c * comb(6, i) * t**i * (1 - t) ** (6 - i)
                for i, c in enumerate(controls)
            )
    print("Bernstein change of coordinates checked on 100 degree-six fixtures")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    audit()
