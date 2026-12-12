"""Exact joint envelope tables. Polygon and row routines adapted from qutrit-tilted-bands."""
import json
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations_with_replacement
from math import comb, isqrt, lcm

"""Exact rational Gram and shared-trace checks. Run without -O from any directory."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


# Bernstein change-of-basis routines used in the prior Gram certificates.
def binverse(n):
    tab = [
        [F(comb(n, j)) * F(i, n) ** j * (1 - F(i, n)) ** (n - j) for j in range(n + 1)]
        + [F(i == j) for j in range(n + 1)]
        for i in range(n + 1)
    ]
    for i in range(n + 1):
        v = tab[i][i]
        tab[i] = [x / v for x in tab[i]]
        for j in range(n + 1):
            if j != i:
                k = tab[j][i]
                tab[j] = [a - k * b for a, b in zip(tab[j], tab[i])]
    return [row[n + 1 :] for row in tab]


def plus(*terms):
    return tuple(sum(a * b[i] for a, b in terms) for i in range(4))



def profiles(T):
    # Interpolate two affine-in-y polynomials for each of the weight factors.
    def at(x,y):
        r=2*x-1
        t=[T[j]+r*(T[j+9]+r*T[j+18]) for j in range(9)]
        def v(a,b):
            L=[a+b*x-3,a*x+b-3,6*x]
            u=L+[z*y for z in L]+[b*y-3,2*(b-3)*y,2*b*x*y]
            return sum(c*z for c,z in zip(t,u))
        w=T[35]/2+sum((T[27+2*j]+T[28+2*j]*y)*r**j for j in range(4))
        return v(8,1),v(1,8),w
    def interp(f):
        a,b,c,d=f
        e=(d-3*c+3*b-a)/6
        g=(c-2*b+a)/2-3*e
        return (a,b-a-g-e,g,e)
    f=[at(x,0) for x in range(4)]
    g=[at(x,1) for x in range(4)]
    return [interp(a) for a in zip(*f)]+[interp([b-a for a,b in zip(u,v)]) for u,v in zip(zip(*f),zip(*g))]
def int_coeff(poly):
    poly = list(map(F, poly))
    q = lcm(*(y.denominator for y in poly))
    return tuple(x.numerator * (q // x.denominator) for x in poly)


def required_cells(v, ml, P, S, mh):
    for ip, p in enumerate(P[:-1]):
        upper = (1 + 2 * v) / (1 - v + 3 * v * p)
        if p:
            upper = min(upper, ml + (1 - ml) / p)
        lower = ml/mh * (1 - v) / (v * (2 - 3 * p))
        for js in range(len(S) - 1):
            if S[js] <= upper and S[js + 1] >= lower:
                yield ip, js


ONE = (1, 0, 0, 0)
X = (0, 1, 0, 0)
GRID = 10**9


@lru_cache(maxsize=65536)
def transform(left, right):
    """Positive multiple of the Bernstein coefficient transform on a rational interval."""
    bounds = []
    for x in (1 - right, 1 - left):
        num = x.numerator * GRID**2
        den = x.denominator
        low = isqrt(num // den)
        bounds.append((low, low + (low**2 * den < num)))
    a, b = bounds[0][0], bounds[1][1]
    return tuple(
        tuple(
            GRID ** (8 - i)
            * (280 // comb(8, j))
            * sum(
                comb(i, k) * a ** (i - k) * b**k * comb(8 - i, j - k)
                for k in range(max(0, j + i - 8), min(i, j) + 1)
            )
            for i in range(9)
        )
        for j in range(9)
    )


def positive_controls(c, depth=0):
    if min(c) >= 0:
        return True
    if min(c[0], c[-1]) < 0 or depth >= 20:
        return False
    left = [
        2 ** (8 - j) * sum(comb(j, k) * c[k] for k in range(j + 1)) for j in range(9)
    ]
    right = [
        2**j * sum(comb(8 - j, k) * c[j + k] for k in range(9 - j)) for j in range(9)
    ]
    return positive_controls(left, depth + 1) and positive_controls(right, depth + 1)


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


@lru_cache(maxsize=65536)
def polygon(c1, c2, r1, r2, v, xmax):
    zero = (F(0), F(0))
    one_minus = (F(1), F(-1))

    def upper(c, d, r):
        slope = c * c / (c + d / r) if c else F(0)
        return [(c, -slope), one_minus]

    yu = upper(c1, c2, r1)
    zu = upper(c2, c1, r2)
    r = min(1, r1, r2)
    sums = [
        ((1 + r) * v * (1 + t * t) / (2 * t) + 1 - r, -(1 + r) * v / (2 * t) - 1 + r)
        for t in map(F, ("1/2", "13/20", "4/5", "19/20"))
    ]
    candidates = set(product([zero, *yu], [zero, *zu]))
    for g in sums:
        for y in [zero, *yu]:
            candidates.add((y, sub(g, y)))
        for z in [zero, *zu]:
            candidates.add((sub(g, z), z))
    result = []
    for y, z in candidates:
        a, b = F(0), xmax
        for c, d in (
            y,
            z,
            *[sub(h, y) for h in yu],
            *[sub(h, z) for h in zu],
            *[sub(sub(h, y), z) for h in sums],
        ):
            if d > 0:
                a = max(a, -c / d)
            elif d < 0:
                b = min(b, -c / d)
            elif c < 0:
                break
            if a > b:
                break
        else:
            result.append((y, z, (a, b)))
    assert result
    return tuple(
        (int_coeff((1, y[0], y[1], z[0], z[1])), transform(*bounds))
        for y, z, bounds in result
    )


def verify(data, T0):
    v, ml, mh = map(F, (data["v"], data["ml"], data["mh"]))
    assert 0 < v < 1 and 0 < ml <= mh <= 1
    # First parametrization keeps mean one. Second fixes the minimum to ml.
    normalized = data.get("normalized",False)
    min_cap = ml if normalized else mh
    means = (ml/mh,F(1)) if normalized else (F(1),)
    P = list(map(F, data["P"]))
    S = list(map(F, data["S"]))
    scale = data["scale"]
    assert (
        P[0] == 0
        and P[-1] == F(1, 3)
        and 0 < S[0] <= ml
        and S[-1] >= (3 / (1 - v) - 2) * min_cap
    )
    assert all(a < b for seq in (P, S) for a, b in zip(seq, seq[1:]))
    table = {
        tuple(n): tuple(F(x, scale) for x in row)
        for n, row in zip(data["nodes"], data["values"], strict=True)
    }
    assert all(len(row) == 5 and row[-1] >= 0 for row in table.values())
    mu, nu, h = map(F, data["multipliers"])
    assert mu <= 0 and h >= 0
    alpha = (1 - v) / 3
    k = F(1, 2) - alpha
    f1,f2,f3,g1_,g2_,g3_=profiles(T0)
    cells = list(required_cells(v, ml, P, S, mh if normalized else ml))
    inv3 = binverse(3)
    inv2 = binverse(2)
    for ip, js in cells:
        vertices = [table[ip + i, js + j] for i, j in product(range(2), repeat=2)]
        assert vertices[1][-1] >= vertices[0][-1] and vertices[3][-1] >= vertices[2][-1]
        for mean in means:
            values = []
            for i in range(4):
                x = F(i, 3)
                p = (1 - x) * P[ip] + x * P[ip + 1]
                line = []
                for j in range(3):
                    y = F(j, 2)
                    s = (1 - y) * S[js] + y * S[js + 1]
                    weights = ((1 - x) * (1 - y), (1 - x) * y, x * (1 - y), x * y)
                    A, B, C, D, lam = [
                        sum(k * r[g] for k, r in zip(weights, vertices)) for g in range(5)
                    ]
                    bound = (
                        3 * (A * (1 - p) + B * (F(1, 3) - p) + C / 3 + D * (mean - p * s))
                    )
                    bound += (
                        lam * (alpha * s - k * min_cap)
                        + h * (2 * alpha * mean - v * min_cap / 3)
                        - nu * (s - mean)
                        - F(1, 10**12)
                    )
                    line.append(p * bound - mu * (1 - 9 * p))
                values.append(line)
            for i, j in product(range(4), range(3)):
                val = sum(
                    inv3[i][a] * inv2[j][b] * values[a][b]
                    for a, b in product(range(4), range(3))
                )
                if val < 0:
                    raise ArithmeticError(
                        f"row {ip, js} negative Bernstein coefficient {val}"
                    )
    count = 0
    active = sorted(
        {(ip + i, js + j) for ip, js in cells for i, j in product(range(2), repeat=2)}
    )
    for n, m in combinations_with_replacement(active, 2):
        i, a = n
        j, b = m
        pl, ul = P[max(0, i - 1)], P[max(0, j - 1)]
        sl, sh = S[max(0, a - 1)], S[min(len(S) - 1, a + 1)]
        tl, th = S[max(0, b - 1)], S[min(len(S) - 1, b + 1)]
        c1 = 1 - 2 * alpha - alpha * tl / sh
        c2 = 1 - 2 * alpha - alpha * sl / th
        if min(c1, c2) < 0 or pl * sl + ul * tl + (1 - pl - ul) * ml > 1:
            continue
        xmax = (
            min(F(1), (1 - 3 * pl) * (1 - 3 * ul) / (9 * pl * ul))
            if pl and ul
            else F(1)
        )
        p, s, u, t = P[i], S[a], P[j], S[b]
        A, B, C, D, la = table[n]
        E, G, H, J, lb = table[m]
        good = alpha * (la * t + lb * s) / 2
        r=F(1,9)-p
        z=F(1,9)-u
        w=1-p-u
        base=plus((s*r+t*z,f1),(s*z+t*r,f2),((s+t)*w,f3),(-A-E-D*t-J*s+good,ONE),(-B-G-good,X))
        one=plus((s*r,g1_),(s*z,g2_),(s*w,g3_),(-C,ONE))
        two=plus((t*z,g1_),(t*r,g2_),(t*w,g3_),(-H,ONE))
        charge = h + (la + lb) / 2

        # Select a rational tilt for the entire neighboring trace rectangle.
        K = F(data["K"])
        k1, d1 = angle(sl, th, K)
        k2, d2 = angle(tl, sh, K)
        # Comparison costs: alpha and lambda terms are already in base.
        # Gain = x/2 (k*sl*y - k*th*z - u*d*(sl*y+th*z)), or reversed.
        ay = k1 * sl - k2 * sh
        az = k2 * tl - k1 * th
        by1 = d1 * sl + d2 * sh
        bz1 = d1 * th + d2 * tl

        def term(a, gain, loss, trace):
            # x = 1-u^2, polar cost -(1-u)*trace/2, plus gain
            x0, x1, x2, x3 = a

            f = charge / 2
            return (
                x0 + x1 + x2 + x3 + f * (gain - trace),
                f * (trace - loss),
                -x1 - 2 * x2 - 3*x3 - f * gain,
                f * loss,
                x2+3*x3,0,-x3,
            )

        b0, b1, b2, b3 = base
        unscaled = (
            (b0 + b1 + b2 + b3, 0, -b1 - 2 * b2 - 3 * b3, 0, b2 + 3 * b3, 0, -b3,0,0)
            + term(one, ay, by1, s)
            + term(two, az, bz1, t)
        )
        coeff = int_coeff(unscaled)
        C0 = coeff[:9]
        C1 = coeff[9:16]
        C2 = coeff[16:23]
        for (f, g1, h1, g2, h2), T in polygon(c1, c2, sl / th, tl / sh, v, xmax):
            # y=(g1+h1*x)/f, z=(g2+h2*x)/f
            g1 += h1
            g2 += h2
            D1 = [a * g1 + b * g2 for a, b in zip(C1, C2)] + [0, 0]
            D2 = [0, 0] + [a * h1 + b * h2 for a, b in zip(C1, C2)]
            Q = [a * f + b - c for a, b, c in zip(C0, D1, D2)]
            controls = [sum(a * b for a, b in zip(row, Q)) for row in T]
            if not positive_controls(controls):
                raise ArithmeticError(f"pair {n},{m} failed")
            count += 1
    print(
        "Verified", v, ml, mh, "cells", len(cells), "pair vertices", count, flush=True
    )
    return v, ml, mh, len(cells), count


@lru_cache(maxsize=4096)
def angle(lo, hi, K):
    k = F(max(0, min(9, round(10 * K * (lo - hi) / (lo + hi)))), 10)
    d = 1 - F(isqrt(int(10**6 * (1 - k * k))), 1000)
    assert 0 <= d <= k <= 1 and k * k <= 2 * d - d * d
    return k, d
