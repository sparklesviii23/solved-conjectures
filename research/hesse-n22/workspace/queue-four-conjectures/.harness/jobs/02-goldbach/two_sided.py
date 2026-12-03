"""Compare unordered prime pairs and rough semiprime pairs."""
import argparse
import json
from math import isqrt

from cube_replay import count, factors, primes_through
from harness_cache import cached_exact


def indicator(values):
    return sum(1 << v for v in values)


def compute(params):
    limit = params["limit"]
    flags = primes_through(limit)
    primes = [p for p in range(2, limit + 1) if flags[p]]
    prime_bits = indicator(primes)
    reverse_primes = indicator(limit - p for p in primes)
    cutoff = 0
    least = None
    totals = [0, 0]
    for n in range(10, limit + 1, 2):
        if (cutoff + 1) ** 3 <= n - 2:
            while (cutoff + 1) ** 3 <= n - 2:
                cutoff += 1
            rough = [r * s for r in primes if cutoff < r <= isqrt(limit)
                     for s in primes if r <= s <= limit // r]
            rough_bits = indicator(rough)
            reverse_rough = indicator(limit - m for m in rough)
        left = (1 << (n // 2 + 1)) - 1
        g = (prime_bits & (reverse_primes >> (limit - n)) & left).bit_count()
        e = (rough_bits & (reverse_rough >> (limit - n)) & left).bit_count()
        if least is None or g - e < least["gap"]:
            least = dict(n=n, G=g, E=e, gap=g-e)
        if n > limit // 2:
            totals[0] += g
            totals[1] += e
    return dict(limit=limit, minimum_gap=least, upper_half_GE=totals)


def independent(limit):
    fs = [factors(m) if m >= 2 else [] for m in range(limit + 1)]
    flags = primes_through(limit)
    least = None
    totals = [0, 0]
    for n in range(10, limit + 1, 2):
        g = e = 0
        for a in range(2, n // 2 + 1):
            b = n - a
            g += len(fs[a]) == len(fs[b]) == 1
            e += (len(fs[a]) == len(fs[b]) == 2 and
                  min(fs[a][0], fs[b][0]) ** 3 > n - 2)
        if least is None or g - e < least["gap"]:
            least = dict(n=n, G=g, E=e, gap=g-e)
        if n > limit // 2:
            totals[0] += g
            totals[1] += e
    assert count(least["n"], flags)["goldbach"] == least["G"]
    return dict(limit=limit, minimum_gap=least, upper_half_GE=totals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--independent", action="store_true")
    args = parser.parse_args()
    bound = 4096
    if args.independent:
        result = independent(bound)
    else:
        result = cached_exact(compute, {"limit": bound}, inputs=["cube_replay.py", "harness_cache.py"])
    print(json.dumps(result, indent=2))
