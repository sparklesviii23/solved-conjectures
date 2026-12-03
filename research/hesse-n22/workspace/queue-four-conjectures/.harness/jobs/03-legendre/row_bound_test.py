"""Find the first failed two-per-row sufficient bound in the specified range."""
import argparse
import json
from math import gcd, isqrt

from harness_cache import cached_exact


def prime(m):
    return m >= 2 and all(m % d for d in range(2, isqrt(m) + 1))


def first_failure(params):

    for n in range(params["first"], params["last"] + 1):
        small = [p for p in range(2, n // 2 + 1) if prime(p)]
        rows = [p for p in range(n // 2 + 1, n + 1) if prime(p)]
        survivors = [m for m in range(n*n + 1, (n+1)**2)
                     if all(m % p for p in small)]
        if len(survivors) <= 2 * len(rows):
            return {"n": n, "rows": rows, "survivors": survivors}
    return None


def wheel_test(params):
    primes = [p for p in range(2, 2*params["last"] + 2) if prime(p)]
    prime_set = set(primes)
    result = {"first_failure": None, "first_overcount": None, "minimum": None}
    for n in range(params["first"], params["last"] + 1):
        base = n*n + 1
        survivors = bytearray([1]) * (2*n)
        wheel = exact = 0
        extra = []
        for p in primes:
            if p > n:
                break
            if p <= n//2:
                start = (-base) % p
                survivors[start::p] = bytes(len(survivors[start::p]))
                continue
            for q in range(n*n//p + 1, ((n+1)**2 - 1)//p + 1):
                if gcd(q, 30) == 1:
                    wheel += 1
                    if q in prime_set:
                        exact += 1
                    else:
                        extra.append([p, q])
        count = sum(survivors)
        margin = count - wheel
        if result["minimum"] is None or margin < result["minimum"]["margin"]:
            result["minimum"] = dict(n=n, margin=margin, survivors=count, wheel=wheel)
        if margin <= 0 and result["first_failure"] is None:
            result["first_failure"] = n
        if wheel > exact and result["first_overcount"] is None:
            result["first_overcount"] = dict(n=n, extra=extra, wheel=wheel, exact=exact)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--wheel", action="store_true")
    if parser.parse_args().wheel:
        print(json.dumps(cached_exact(wheel_test, {"first": 10, "last": 2000}, inputs=[])))
    else:
        print(cached_exact(first_failure, {"first": 10, "last": 300}, inputs=[]))
