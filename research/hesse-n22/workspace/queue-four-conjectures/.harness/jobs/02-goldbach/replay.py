"""Exact replay for the four-divisor obstruction."""
from fractions import Fraction
from math import gcd, isqrt, prod
import json
from harness_cache import cached_exact


def compute(params):
    primes = params["divisors"]
    modulus = prod(primes)
    units = [a for a in range(modulus) if gcd(a, modulus) == 1]
    hits = [sum(a % r == 2 % r for r in primes) for a in units]
    density = Fraction(sum(hits), len(units))
    assert density == sum(Fraction(1, r - 1) for r in primes) > 1
    n = params["n"]
    assert n % (2 * modulus) == 2 and max(primes) <= isqrt(n - 2)
    sieve = bytearray([1]) * (n // 2 + 1)
    sieve[:2] = bytes(2)
    for d in range(2, isqrt(n // 2) + 1):
        if sieve[d]:
            for k in range(d * d, len(sieve), d):
                sieve[k] = 0
    counts = [sum(sieve[n % r::r]) for r in primes]
    return dict(n=n, candidates=sum(sieve), counts=counts,
                residue_hits=sum(hits), units=len(units), density=str(density),
                surviving_units=hits.count(0))


if __name__ == "__main__":
    params = {"divisors": [3, 5, 7, 11], "n": 2310002}
    print(json.dumps(cached_exact(compute, params, inputs=["harness_cache.py"]), indent=2))
