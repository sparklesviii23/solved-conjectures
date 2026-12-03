"""Check the relaxed semiprime bound at powers of two."""
import argparse
import json
from math import gcd, isqrt

from harness_cache import cached_exact


def primes_through(n):
    flags = [True] * (n + 1)
    flags[:2] = [False, False]
    for d in range(2, isqrt(n) + 1):
        if flags[d]:
            for k in range(d * d, n + 1, d):
                flags[k] = False
    return flags


def count(n, flags):
    z = 0
    while (z + 1) ** 3 <= n - 2:
        z += 1
    small = [r for r in range(2, z + 1) if flags[r]]
    survivors = sum(flags[p] and all((n - p) % r for r in small)
                    for p in range(2, n // 2 + 1))
    exact = relaxed = 0
    for r in range(z + 1, isqrt(n - 2) + 1):
        if not flags[r]:
            continue
        for s in range(max(r, (n // 2 + r - 1) // r), (n - 2) // r + 1):
            if flags[s]:
                p = n - r * s
                exact += flags[p]
                relaxed += p % 2 == 1 and gcd(p, n) == 1
    goldbach = sum(flags[p] and flags[n - p] for p in range(2, n // 2 + 1))
    assert survivors == exact + goldbach
    return dict(n=n, cutoff=z, survivors=survivors, exact=exact,
                relaxed=relaxed, goldbach=goldbach)


def compute(params):
    flags = primes_through(2 ** params["max_exponent"])
    return [count(2 ** k, flags) for k in range(4, params["max_exponent"] + 1)]


def factors(m):
    result = []
    d = 2
    while d * d <= m:
        while m % d == 0:
            result.append(d)
            m //= d
        d += 1
    if m > 1:
        result.append(m)
    return result


def independent(n):
    survivors = exact = relaxed = goldbach = 0
    for p in range(2, n // 2 + 1):
        fs = factors(n - p)
        if fs[0] ** 3 <= n - 2:
            continue
        prime = len(factors(p)) == 1
        survivors += prime
        exact += prime and len(fs) == 2
        relaxed += p % 2 == 1 and gcd(p, n) == 1 and len(fs) == 2
        goldbach += prime and len(fs) == 1
    return survivors, exact, relaxed, goldbach


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--independent", action="store_true")
    args = parser.parse_args()
    rows = cached_exact(compute, {"max_exponent": 16}, inputs=["harness_cache.py"])
    witness = next(row for row in rows if row["relaxed"] >= row["survivors"])
    if args.independent:
        values = independent(witness["n"])
        assert values == tuple(witness[k] for k in ("survivors", "exact", "relaxed", "goldbach"))
        print(values)
    else:
        print(json.dumps(witness, indent=2))
