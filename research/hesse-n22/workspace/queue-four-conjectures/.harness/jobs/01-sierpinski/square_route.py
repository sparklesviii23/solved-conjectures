"""Search by exact factorization. Stop at the first simultaneous obstruction."""
import argparse
import json
from math import isqrt
from harness_cache import cached_exact
from replay import criterion


def factors(n):
    result = []
    q = 2
    while q*q <= n:
        while n % q == 0:
            result.append(q)
            n //= q
        q = 3 if q == 2 else q+2
    if n > 1:
        result.append(n)
    return result


def compute(params):
    # Offset-9 survivors have p = 1 mod 9 and all candidates have p = 1 mod 10.
    for p in range(91, params["limit"]+1, 90):
        if any(p % q == 0 for q in range(2, isqrt(p)+1)):
            continue
        s = (p+4)//5
        if any(q % 5 != 1 for q in factors((p+5)//6)):
            continue
        if any(q % 4 != 1 for q in factors(s)):
            continue
        if any(q % 9 != 1 for q in factors((s+1)//2)):
            continue
        classes = [q % 14 for q in factors(s+2)]
        if any(r not in (1, 3) for r in classes) or classes.count(3) > 1:
            continue
        if any(q % 5 != 1 for q in factors((p*p+5)//6)):
            continue
        assert not any(criterion(p, s+t) for t in range(3))
        return dict(p=p, s=s, factors={str(n): factors(n) for n in
                    (s, s+1, s+2, p+5, p*p+5)})
    return {}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    args = parser.parse_args()
    params = {"limit": 2000000}
    result = compute(params) if args.fresh else cached_exact(
        compute, params, inputs=["replay.py", "offset-obstructions.md", "reduction.md"])
    print(json.dumps(result, sort_keys=True))
