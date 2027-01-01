#!/usr/bin/env python3
"""Independent counts and integer checks for OEIS A344640.

The small check reads poly-Cauchy permutations literally as words.
The large check recovers the cycle polynomial by multiplying its linear factors,
then compares its moments to a recurrence on the array entries alone.
"""

from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
from math import comb, factorial

PUBLISHED = (
    1, 2, 5, 16, 63, 297, 1649, 10641, 78823, 662315, 6241889, 65294039,
    751035233, 9420926879, 127958645921, 1870319380463, 29263787708393,
    487891616911031, 8632986776222945, 161555987833199807, 3187606376603319017,
    66128414623822131863, 1438861202348688524897, 32763278185929878499887,
)


def require(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)


def legal(word, m):
    """Definition 1 of Bényi and Ramírez. Values 1 through m are red."""
    last_blue = local_max = last_record = 0
    for v in word:
        if v > m:
            if v < last_blue:
                return False
            last_blue, local_max = v, 0
        else:
            last_blue = 0
            if v > local_max:
                if v < last_record:
                    return False
                local_max = last_record = v
    return True


def literal(n):
    counts = [0] * (n + 1)
    for word in permutations(range(1, n + 1)):
        for k in range(n + 1):
            counts[k] += legal(word, n - k)
    return counts


def moments(m, end):
    """Expand product x(x+1)...(x+m-1) using its integer roots.

    Evaluate by balanced multiplication. No cycle-insertion recurrence
    enters this coefficient computation.
    """
    polys = [[j, 1] for j in range(m)] or [[1]]
    while len(polys) > 1:
        row = []
        for i in range(0, len(polys)-1, 2):
            a, b = polys[i:i+2]
            c = [0] * (len(a) + len(b) - 1)
            for u, x in enumerate(a):
                for v, y in enumerate(b):
                    c[u+v] += x*y
            row.append(c)
        if len(polys) % 2:
            row.append(polys[-1])
        polys = row
    a = polys[0]
    require(sum(a) == factorial(m), "total", m)
    require(sum(c * 2**i for i, c in enumerate(a)) == factorial(m+1), "double", m)
    return [sum(c * (i+1)**k for i, c in enumerate(a)) for k in range(end+1)]


def array(end):
    rows = [[1] * (end + 1)]
    for m in range(1, end + 1):
        prev = rows[-1]
        # Bényi–Ramírez, Theorem 15.
        row = [(m-1)*prev[k] + sum(comb(k, j)*prev[k-j] for j in range(k+1))
               for k in range(end-m+1)]
        rows.append(row)
    return rows


def extended_table():
    """Reconstruct https://oeis.org/A344640/b344640.txt through index 448."""
    expected = "4adf37ebda97545f6ebd97f04ac834edba039d1d8d105084bfd80a1e48875837"
    digest = sha256()
    cycles, columns = [1], [1]
    for n in range(449):
        if n:
            cycles = [(n-1)*x + y for x, y in zip(cycles+[0], [0]+cycles)]
            # With j cycles fixed, the older terms gain one blue label.
            # The new term has n red labels and no blue labels.
            columns = [x+(j+1)*v for j, (x, v) in enumerate(zip(cycles, columns+[0]))]
        total = sum(columns)
        if n < len(PUBLISHED):
            require(total == PUBLISHED[n], "column sum", n)
        digest.update(f"{n} {total}\n".encode("ascii"))
    require(digest.hexdigest() == expected, "A344640 extended table")
    print("A344640 extended table matched: n=0..448, SHA256", digest.hexdigest())


def verify(full):
    if full:
        extended_table()
    limit, small = (128, 8) if full else (32, 6)
    rows = array(limit)
    for m, row in enumerate(rows):
        require(row == moments(m, limit-m), "array", m)
    evaluations = certificates = 0
    harmonic = Fraction()
    for n in range(limit+1):
        ds = [rows[n-k][k] for k in range(n+1)]
        a = sum(ds)
        if n < len(PUBLISHED):
            require(a == PUBLISHED[n], "published value", n)
        if n <= small:
            require(ds == literal(n), "permutation counts", n)
            evaluations += (n+1)*factorial(n)
            print(f"n={n}  entries={ds}  total={a}")
        f = factorial(n)
        if n:
            require(ds[1] == (1+harmonic)*factorial(n-1), "one blue", n)
            harmonic += Fraction(1, n)
        if n >= 3:
            require(sum(ds[2:]) <= 16*factorial(n-1), "remainder", n)
            for t in range(2*n+1):
                require(t*a <= (t+8)*f + (t*t+16*t)*factorial(n-1), "bound", n, t)
                certificates += 1
        for s in range(1, n+1):
            if 32*(s*s+s) <= n:
                require(f <= a and s*a <= (s+1)*f, "quantitative limit", n, s)
    print(f"Direct permutation and color-cut tests passed: {evaluations}")
    print(f"Published A344640 terms matched: {len(PUBLISHED)}")
    print(f"Cycle polynomial and array recurrence agree for {(limit+1)*(limit+2)//2} entries, m+k <= {limit}")
    print(f"First correction and remainder checked through n={limit}")
    print(f"Integer bounds checked for {certificates} pairs (n,t)")


if __name__ == "__main__":
    cli = ArgumentParser()
    cli.add_argument("--full", action="store_true")
    verify(cli.parse_args().full)
