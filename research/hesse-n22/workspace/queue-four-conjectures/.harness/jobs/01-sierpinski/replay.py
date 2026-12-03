"""Compare two exact tests for a distinguished first denominator."""
import argparse
import json
from math import isqrt
from harness_cache import cached_exact


def direct(p, x):
    # Order only the other two denominators, so y <= z.
    r, d = 5*x-p, p*x
    for y in range(d//r + 1, 2*d//r + 1):
        if d*y % (r*y-d) == 0:
            return True
    return False


def criterion(p, x):
    r = 5*x-p
    for a in range(1, x+1):
        if x*x % a:
            continue
        for v in (a, x*x//a):
            if (x+v) % r == 0 or (5*v+1) % r == 0:
                return True
    return False


def compute(params):
    primes = pairs = hits = 0
    for p in range(2, params["limit"]+1):
        if p == 5 or any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        primes += 1
        for x in range(p//5+1, 3*p//5+1):
            pairs += 1
            actual = direct(p, x)
            if actual != criterion(p, x):
                raise ArithmeticError((p, x))
            if 5*x-p == 4:
                predicted = x % 2 == 0 or any(
                    x % j == 0 and j % 4 == 3 for j in range(1, x+1))
                if actual != predicted:
                    raise ArithmeticError(("offset four", p, x))
            hits += actual
    return dict(limit=params["limit"], primes=primes, pairs=pairs,
                soluble_pairs=hits, insoluble_pairs=pairs-hits, mismatches=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    args = parser.parse_args()
    params = {"limit": 500}
    result = compute(params) if args.fresh else cached_exact(
        compute, params, inputs=["claim.lean", "FourConjectureAttempts.lean"])
    print(json.dumps(result, sort_keys=True))
