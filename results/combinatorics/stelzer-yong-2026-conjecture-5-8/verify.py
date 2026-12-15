"""Exact finite proof checks for the RSK operator, using only the standard library.

Run sh verify.sh.  The C++17 helper enumerates the walk templates and
expands generating series. No floating-point arithmetic is used.
"""

import os
import subprocess
import tempfile
from array import array
from bisect import bisect_right
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, prod
from pathlib import Path

rows = defaultdict(list)


def digits(x, d):
    return tuple(map(int, str(x).zfill(d)))


def load_templates(exe):
    table = subprocess.check_output([exe], text=True)
    for line in table.splitlines():
        d, L, g, z, p, extra, cap, s, e, w = map(int, line.split())
        cv, powers = digits(cap, d), digits(e, d)
        assert 1 <= d <= L <= 4 and len(cv) == len(powers) == d
        assert sum(powers) <= L and all(1 <= i <= 9 for i in cv)
        assert sum(i if i <= 4 else 9 - i for i in cv) <= L
        assert all(i <= 5 - j or i > 4 and 10 - i <= 6 - j for j, i in enumerate(cv, 1))
        assert s in (0, 1, 2, 3, 6, 7, 8, 9, 10)
        rows[d, g, z, p].append((L, extra, cv, s, powers, w))
    print("Nonzero walk terms", sum(map(len, rows.values())))


def matches(code, value):
    return value == code if code <= 4 else value >= 10 - code


@lru_cache(None)
def terms(f, g, z, p):
    """Terms at f holes, with full gaps g, zeros z, positive suffix p."""
    values = []
    for d in range(1, min(4, f) + 1):
        m = (1 << d) - 1
        after = int(p or bool(g >> d) or z >> d != (1 << (f - d)) - 1)
        for L, extra, cap, s, e, w in rows[d, g & m, z & m, after]:
            if extra or d == f:
                values.append((L, cap, s, e + (0,) * (f - d), w))
    return values


def at_caps(f, g, z, p):
    """All different local polynomials for D4-8D2 in the binomial basis."""
    R = terms(f, g, z, p)
    limits = [1] * f
    for _, cap, _, _, _ in R:
        for i, k in enumerate(cap):
            limits[i] = max(limits[i], k + 1 if k <= 4 else 10 - k)
    for c in product(*(range(1, l + 1) for l in limits)):
        T = [Counter({(0,) * f: 7 * f}) for _ in range(5)]
        for L, cap, s, e, w in R:
            if all(matches(t, x) for t, x in zip(cap, c)):
                for h in range(5):
                    if matches(s, h):
                        T[h][e] += w * (-8 if L == 2 else 1)
        for h, U in enumerate(T):
            yield c, h, U


def local_checks():
    number = 0
    for f in range(1, 6):
        for g, z, p in product(range(1 << f), range(1 << f), range(2)):
            if f + g.bit_count() + p < 4 and g == p == 0:
                continue
            if f == 5 and (p or g & 16 or not z & 16):
                # Already covered by f=4 with a positive suffix, plus 7.
                continue
            for c, h, D in at_caps(f, g, z, p):
                number += 1
                zero = (0,) * f
                if not p and g <= 1:
                    if f == 3 and not z & 4:
                        assert min(D.values()) >= 0
                    else:
                        # Keep only values at 1 for the positive tail entries.
                        assert all(v >= 0 for e, v in D.items() if any(e[2:]))
                    continue
                if not p and f == 3 and g == 4:
                    assert all(v >= 0 for e, v in D.items() if any(e[:2]))
                    continue
                bound = 0
                if not p and (f, g) == (2, 2):
                    bound = -3
                if not p and (f, g) in [(3, 2), (2, 3)]:
                    bound = 4
                if p and g == 1 and f <= 2:
                    bound = 7 * f
                assert D[zero] >= bound and all(v >= 0 for e, v in D.items() if any(e))
    print("Local polynomial checks", number)


def factor(cap=9, e=0, zero=False, full=False):
    """Numerator per column. Terms are (power of b variable, power of u variable, weight)."""
    if full:
        return [
            (j + 1 + i, j + 1, comb(4, j) * (-1) ** (j + i))
            for j in range(5)
            for i in [0, 1]
        ]
    t = 0 if zero else e + 1
    assert 0 <= t <= 5 and (not zero or e == 0)
    k = cap if cap <= 4 else 10 - cap
    return [
        (k + i + j + t, j + t, comb(5 - t, j) * (-1) ** (i + j))
        for j in range(6 - t)
        for i in range(2 if cap <= 4 else 1)
    ]


def short_rows(r):
    """Trace numerators for all pairs with two or three columns after column zero."""
    for mask in range(1, 1 << r):
        holes = [j for j in range(r) if mask >> j & 1]
        f = len(holes)
        g = sum(
            1 << i for i, j in enumerate(holes) if j > 0 and not mask >> (j - 1) & 1
        )
        p = int(holes[-1] != r - 1)
        base = factor() + factor(zero=True)
        for L in (2, 4):
            yield (
                L,
                -f,
                10,
                [base if j in holes else factor(full=True) for j in range(r)],
            )
        for z in range(1 << f):
            for L, cap, s, e, w in terms(f, g, z, p):
                vec = [factor(full=True)] * r
                for i, j in enumerate(holes):
                    vec[j] = factor(cap[i] if i < len(cap) else 9, e[i], z >> i & 1)
                yield L, w, s, vec


def consecutive_rows(f, g, tail_c, tail_a):
    """Sum over the first one or two holes, keeping later holes fixed."""
    count = min(2, f)
    for L in (2, 4):
        yield L, -f, 10, [factor() + factor(zero=True)] * count
    for mask in range(1 << count):
        z = mask + sum(1 << i for i in range(2, f) if i >= 4 or not tail_a[i - 2])
        for L, cap, s, e, w in terms(f, g, z, 0):
            if not all(matches(t, x) for x, t in zip(tail_c, cap[2:])):
                continue
            if any(e[2:]):
                continue
            yield (
                L,
                w,
                s,
                [
                    factor(cap[i] if i < len(cap) else 9, e[i], z >> i & 1)
                    for i in range(count)
                ],
            )


def gap_rows(z0, c1, c2):
    """Three holes with a full gap only before the last. Sum over the last."""
    for L in (2, 4):
        yield L, -3, 10, [factor() + factor(zero=True)]
    for bit in (0, 1):
        for L, cap, s, e, w in terms(3, 4, z0 + 4 * bit, 0):
            if not all(matches(t, x) for x, t in zip((c1, c2), cap)):
                continue
            if any(e[:2]):
                continue
            yield L, w, s, [factor(cap[2] if len(cap) > 2 else 9, e[2], bit)]


def make_grid(exe, r, N, U, expansion):
    """Generate the numerator and sum it with checked integer additions."""
    numerator = Counter()
    for L, val, s, parts in expansion:
        assert len(parts) == r
        for data in product(*parts):
            i = 0
            for exponent, _, _ in data:
                assert 0 <= exponent < N
                i = i * N + exponent
            y = sum(t[1] for t in data) + (s if s <= 4 else 10 - s)
            assert 0 <= y and y + 1 < U
            j = 2 * (i * U + y) + L // 2 - 1
            w = val * prod(t[2] for t in data)
            numerator[j] += w
            if s <= 4:
                numerator[j + 2] -= w
    lines = [f"{r} {N} {U}"]
    for i, w in numerator.items():
        assert abs(w) < 2**63
        if w:
            lines.append(f"{i} {w}")
    buf = subprocess.check_output(
        [exe, "grid"], input=("\n".join(lines) + "\n").encode()
    )
    data = array("q")
    data.frombytes(buf)
    assert data.itemsize == 8 and len(data) == 2 * U * N**r

    def read(b, v):
        assert len(b) == r and 0 <= v < U
        i = 0
        for x in b:
            assert 0 < x < N
            i = i * N + x
        j = 2 * (i * U + v)
        return data[j], data[j + 1]

    return read


@lru_cache(None)
def indices(k, degree):
    if k == 0:
        return [()]
    return [(v, *w) for v in range(degree + 1) for w in indices(k - 1, degree - v)]


@lru_cache(None)
def differences(k, degree):
    """Weights of the multivariate forward differences at zero."""
    out = []
    for a in indices(k, degree):
        coefs = []
        for e in product(*(range(v + 1) for v in a)):
            w = (-1) ** (sum(a) - sum(e)) * prod(comb(i, j) for i, j in zip(a, e))
            coefs.append((e, w))
        out.append((a, coefs))
    return out


def coefficients(pt, fn, degree):
    axes = tuple(i for i, v in enumerate(pt) if v == 5)
    k = len(axes)
    table = {}
    for e in indices(k, degree):
        w = list(pt)
        for i, v in zip(axes, e):
            w[i] += v
        table[e] = fn(*w)
    result = {}
    for q, formula in differences(k, degree):
        a, b = 0, 0
        for e, w in formula:
            x, y = table[e]
            a += x * w
            b += y * w
        if a or b:
            result[q] = (a, b)
    return result


@lru_cache(None)
def expand(p, i, j):
    """Translate variable i by one if i=j. Otherwise add variable j to i."""
    if i == j:
        if not p[i]:
            return [(p, 1)]
        q = list(p)
        q[i] -= 1
        return [(p, 1), (tuple(q), 1)]
    out = []
    for s in range(p[i] + 1):
        for r in range(min(s, p[j]) + 1):
            q = list(p)
            q[i] -= s
            q[j] += s - r
            out.append((tuple(q), comb(q[j], r) * comb(q[j] - r, s - r)))
    return out


def substitute(A, i, j):
    Z = {}
    for q, (x, y) in A.items():
        for t, p in expand(q, i, j):
            a, b = Z.get(t, (0, 0))
            Z[t] = (a + p * x, b + p * y)
    return {q: w for q, w in Z.items() if w != (0, 0)}


def separated(A):
    if not A:
        return False
    zero = (0,) * len(next(iter(A)))
    x, y = A.get(zero, (0, 0))
    if not x and not y:
        return False
    # Seek the functional (x,y) + t(-y,x).
    lo = hi = None
    for v, w in A.values():
        a = x * v + y * w
        b = x * w - y * v
        if not b and a < 0:
            return False
        if b > 0 and (lo is None or -a * lo[1] > lo[0] * b):
            lo = (-a, b)
        if b < 0 and (hi is None or a * hi[1] < hi[0] * (-b)):
            hi = (a, -b)
    return lo is None or hi is None or lo[0] * hi[1] <= hi[0] * lo[1]


def separate(A, steps=3):
    if separated(A):
        return True
    if not steps or not A:
        return False
    for i, j in combinations(range(len(next(iter(A)))), 2):
        X, Y = substitute(A, i, j), substitute(A, j, i)
        if (separated(X) and separate(Y, steps - 1)) or (
            separated(Y) and separate(X, steps - 1)
        ):
            return True
    return False


def nonnegative(A, steps=50):
    bad = next((k for k, (v, _) in A.items() if v < 0), None)
    if bad is None:
        return True
    if not steps or not any(bad):
        return False
    k = len(bad)
    for i in range(k):
        if any(
            v > 0 and q[i] > bad[i] and all(x >= y for x, y in zip(q, bad))
            for q, (v, _) in A.items()
        ):
            # The face x_i=0 and the half-space x_i>=1.
            face = {q: r for q, r in A.items() if not q[i]}
            return nonnegative(face, steps - 1) and nonnegative(
                substitute(A, i, i), steps - 1
            )
    for i, j in combinations(range(k), 2):
        if bad[i] and bad[j]:
            return nonnegative(substitute(A, i, j), steps - 1) and nonnegative(
                substitute(A, j, i), steps - 1
            )
    return False


def short_chambers(r):
    # Sorted b's followed by u. The last coordinate in the returned tuple is u.
    if r == 2:
        yield 2, lambda x, y: (x, x + y, x + y - 1)
        yield 3, lambda c, d, y: (c + d, c + d + y, 2 * c + d + y)
        return
    yield 3, lambda x, y, z: (x + z, x + y + z, x + y + 2 * z, x + y + 2 * z - 1)
    yield 3, lambda x, y, z: (x, x + y, 2 * x + y + z, 2 * x + y + z - 1)
    for narrow in (True, False):
        for t in range(3) if narrow else range(1, 4):

            def chamber(c, d, u, v, narrow=narrow, t=t):
                j = ([0, 2, 1] if narrow else [-1, 0, 1, 0])[t]
                w = [u, v]
                w.insert(j, c + d)
                x, y, z = w
                a, b, e = (
                    (x + z, x + y + z, x + y + 2 * z)
                    if narrow
                    else (x, x + y, 2 * x + y + z)
                )
                return (a, b, e, [e, a + b if narrow else e, a + e, b + e][t] + c)

            yield 4, chamber
    # The final interval in the narrow case has length x+z.
    yield (
        4,
        lambda c, d, y, z: (
            c + d + z,
            c + d + z + y,
            c + d + 2 * z + y,
            2 * (c + d) + 3 * z + 2 * y + c,
        ),
    )
    yield (
        4,
        lambda c, d, y, x: (
            x + c + d,
            x + c + d + y,
            x + 2 * (c + d) + y,
            3 * x + 3 * (c + d) + 2 * y + c,
        ),
    )


def short_check(exe, r):
    n, U = (22, 33) if r == 2 else (45, 89)
    read = make_grid(exe, r, n, U, short_rows(r))
    boxes = 0
    for k, ray in short_chambers(r):
        for pt in product(range(6), repeat=k):
            if min(ray(*pt)) <= 0:
                continue
            for perm in permutations(range(r)):

                def evaluate(*args, ray=ray, perm=perm):
                    z = ray(*args)
                    return read(tuple(z[j] for j in perm), z[-1])

                assert separate(coefficients(pt, evaluate, r + 4)), (r, pt, perm)
                boxes += 1
    print("Short tails of length", r, "boxes", boxes)
    return read


def pair_chambers():
    yield lambda c, d, y: (c + d, c + d + y, c)
    yield lambda c, d, x: (x, x + c + d, x + c)
    yield lambda c, d, y: (c + d, c + d + y, 2 * c + d + y)
    yield lambda x, y, c: (x, x + y, 2 * x + y + c)


def single_chambers():
    yield lambda x, y: (x + y, x)
    yield lambda x, y: (x, x + y)


def reserve(a, t):
    return comb(max(0, min(a, t) - 3), 4)


def pair_checks(exe):
    boxes = 0
    for f in (2, 3, 4, 5):
        for g in [1] if f <= 3 else [0, 1]:
            for cs in product(*(range(1, 6 - j) for j in range(2, min(f, 4)))):
                for tail in product(range(2), repeat=min(2, f - 2)):
                    if f == 3 and tail[0]:
                        continue
                    read = make_grid(exe, 2, 23, 35, consecutive_rows(f, g, cs, tail))
                    for ray in pair_chambers():
                        for pt in product(range(6), repeat=3):
                            if not ray(*pt)[0]:
                                continue
                            for flip in (0, 1):

                                def evaluate(
                                    *args,
                                    ray=ray,
                                    flip=flip,
                                    read=read,
                                    tail=tail,
                                    f=f,
                                    g=g,
                                ):
                                    a, b, t = ray(*args)
                                    if flip:
                                        a, b = b, a
                                    x, y = read((a, b), t)
                                    v = y - 8 * x
                                    if not any(tail):
                                        v += reserve(b, t - a) - reserve(a, t)
                                    if f == 2 and t >= a + b and b == 1:
                                        v += 21 * a + 19
                                    if f == 3 and a <= 2 and b == 1 and t == a:
                                        v += 1
                                    if f >= 4 and not g and not any(tail):
                                        v -= 1
                                    return v, 0

                                assert nonnegative(coefficients(pt, evaluate, 6)), (
                                    f,
                                    g,
                                    cs,
                                    tail,
                                    pt,
                                    flip,
                                )
                                boxes += 1
    print("Consecutive holes, two varying sizes, boxes", boxes)


def single_checks(exe):
    boxes = 0
    for gap in [None] + list(product(range(4), range(1, 6), range(1, 5))):
        events = gap_rows(*gap) if gap else consecutive_rows(1, 1, (), ())
        read = make_grid(exe, 1, 20, 26, events)
        for ray in single_chambers():
            for pt in product(range(6), repeat=2):
                size, t = ray(*pt)
                if not size or (gap is None and t > size):
                    continue

                def evaluate(*args, ray=ray, read=read, gap=gap):
                    a, t = ray(*args)
                    x, y = read((a,), t)
                    v = y - 8 * x
                    if gap is None:
                        v -= reserve(a, t)
                        v += 3 if t < a else -21
                    return v, 0

                assert nonnegative(coefficients(pt, evaluate, 5)), (gap, pt)
                boxes += 1
    print("Single varying size, boxes", boxes)


def recorded_values():
    # The exceptional two-row quotient.
    M = [
        [
            (-1) ** i * (comb(7, i) if j == 7 else (comb(j, i - 1) if i else 0))
            for j in range(8)
        ]
        for i in range(8)
    ]

    def square(M):
        return [[sum(x * y for x, y in zip(row, col)) for col in zip(*M)] for row in M]

    def trace(M):
        return sum(row[i] for i, row in enumerate(M))

    assert trace(square(M)) == 8 and trace(square(square(M))) == 92
    print("Two-row exception: traces 8 and 92")


def direct_column(u, columns, a, label):
    """Row insertion, followed by Leibniz expansion of the minors."""
    P = [[], [], []]
    Q = [[], [], []]
    for j, f in enumerate((u - sum(a), *a)):
        mult = (f, columns[j] - f - int(label == j), int(label == j))
        for letter, n in enumerate(mult):
            for _ in range(n):
                y = letter
                for r in range(3):
                    i = bisect_right(P[r], y)
                    if i == len(P[r]):
                        P[r].append(y)
                        Q[r].append(j)
                        break
                    P[r][i], y = y, P[r][i]
    values = {((0,) * len(a), None): 1}
    for i in range(len(P[0])):
        h = 1 + int(i < len(P[1])) + int(i < len(P[2]))
        new = Counter()
        for perm in permutations(range(h)):
            sign = (-1) ** sum(x > y for t, x in enumerate(perm) for y in perm[t + 1 :])
            col = None
            inc = 0
            for r, j in enumerate(perm):
                if P[r][i] == 0:
                    inc = Q[j][i]
                if P[r][i] == 2:
                    col = Q[j][i]
            for (p, s), z in values.items():
                w = p
                if inc:
                    w = p[: inc - 1] + (p[inc - 1] + 1,) + p[inc:]
                new[w, col if col is not None else s] += sign * z
        values = new
    return {k: v for k, v in values.items() if v}


def direct_moments(u, delta, b):
    T = {}
    columns = (u + delta,) + b
    for a in product(*(range(v + 1) for v in b)):
        if sum(a) > u:
            continue
        for l, v in enumerate((u - sum(a), *a)):
            if v < columns[l]:
                T[a, l] = direct_column(u, columns, a, l)
    T2 = {}
    for i, col in T.items():
        w = Counter()
        for j, y in col.items():
            for k, z in T[j].items():
                w[k] += y * z
        T2[i] = {k: v for k, v in w.items() if v}
    D = len(T)
    return sum(T2[i].get(i, 0) for i in T) - D, sum(
        y * T2[j].get(i, 0) for i in T for j, y in T2[i].items()
    ) - D


def evaluate_local(u, b):
    totals = {2: 0, 4: 0}
    for a in product(*(range(v + 1) for v in b)):
        if sum(a) > u:
            continue
        holes = [j for j, y in enumerate(a) if y < b[j]]
        f = len(holes)
        if not f:
            continue
        g = sum(1 << l for l, j in enumerate(holes) if j > 0 and a[j - 1] == b[j - 1])
        z = sum(1 << l for l, j in enumerate(holes) if a[j] == 0)
        p = int(holes[-1] != len(b) - 1)
        totals[2] -= f
        totals[4] -= f
        for L, cap, s, e, w in terms(f, g, z, p):
            if matches(s, u - sum(a)) and all(
                matches(q, b[j] - a[j]) for q, j in zip(cap, holes)
            ):
                totals[L] += w * prod(
                    comb(max(0, a[j] - 1), v) for j, v in zip(holes, e)
                )
    return totals[2], totals[4]


def cross_check(r, read):
    count = 0
    for b in product(range(1, 5), repeat=r):
        if sum(b) > 6:
            continue
        for u in range(max(max(b) - 1, 1), min(sum(b), 4) + 1):
            X = direct_moments(u, 0, b)[0]
            assert X > 0 if r == 2 else X < 0
            direct = direct_moments(u, 1, b)
            assert direct == evaluate_local(u, b)
            if read is not None:
                assert direct == read(b, u)
            count += 2
    print("Direct insertion comparisons for tail length", r, count)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    recorded_values()
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp) / "walks")
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-std=c++17",
                "-O2",
                "-ftrapv",
                "walks.cpp",
                "-o",
                exe,
            ],
            check=True,
        )
        load_templates(exe)
        local_checks()
        single_checks(exe)
        pair_checks(exe)
        for r in (2, 3):
            cross_check(r, short_check(exe, r))
        for r in (4, 5):
            cross_check(r, None)
    print("All integer checks passed.")


if __name__ == "__main__":
    main()
