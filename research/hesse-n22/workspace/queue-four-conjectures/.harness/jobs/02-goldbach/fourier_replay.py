"""Exact integer certificates for the individual-mode triangle bound."""
import argparse
import json
from math import isqrt

from cube_replay import factors, primes_through
from harness_cache import cached_exact


def summarize(n, primes, rough):
    m = 2 * n
    p, q = len(primes), len(rough)
    diagonal = int(n // 2 in primes) - int(n // 2 in rough)
    parity = (p - 2) ** 2 - q ** 2
    dc = p ** 2 - q ** 2
    energy = m * (p - q)
    cap = p ** 2 + q ** 2
    assert dc > 0 and parity > 0
    return dict(n=n, M=m, primes=p, semiprimes=q, diagonal=diagonal,
                G=sum(n - a in primes for a in primes if a <= n // 2),
                E=sum(n - a in rough for a in rough if a <= n // 2),
                dc=dc, parity=parity, total_magnitude_lower=energy,
                certificate_upper_dc=M_upper(m, diagonal, dc, energy),
                certificate_upper_dc_parity=M_upper(m, diagonal, dc + parity, energy),
                min_retained_for_strict_positivity=(energy - m * diagonal) // (2 * cap) + 1)


def M_upper(m, diagonal, retained, energy):
    return m * diagonal + 2 * retained - energy


def compute(params):
    n = params["n"]
    flags = primes_through(n - 2)
    primes = {p for p in range(2, n - 1) if flags[p]}
    rough = {r * s for r in primes if r <= isqrt(n - 2) and r ** 3 > n - 2
             for s in range(r, (n - 2) // r + 1) if flags[s]}
    return summarize(n, primes, rough)


def independent(n):
    primes, rough = set(), set()
    for a in range(2, n - 1):
        fs = factors(a)
        if len(fs) == 1:
            primes.add(a)
        elif len(fs) == 2 and fs[0] ** 3 > n - 2:
            rough.add(a)
    return summarize(n, primes, rough)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--independent", action="store_true")
    args = parser.parse_args()
    result = independent(1024) if args.independent else cached_exact(
        compute, {"n": 1024}, inputs=["cube_replay.py", "harness_cache.py"])
    print(json.dumps(result, indent=2))
