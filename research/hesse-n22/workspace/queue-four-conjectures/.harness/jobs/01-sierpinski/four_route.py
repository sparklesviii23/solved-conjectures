"""Search the residual prime class for a joint obstruction."""
import argparse
import json
from math import isqrt
from harness_cache import cached_exact
from square_route import factors


def four_fails(n):
    return sorted(q % 10 for q in factors(n) if q % 10 != 1) == [3, 7]


def compute(params):
    for p in range(181, params["limit"]+1, 180):
        s = (p+4)//5
        if any(q % 4 != 1 for q in factors(s)):
            continue
        if any(q % 9 != 1 for q in factors((s+1)//2)):
            continue
        residues = [q % 14 for q in factors(s+2) if q % 14 != 1]
        if residues not in ([], [3]):
            continue
        if any(q % 5 != 1 for q in factors((p+5)//6)):
            continue
        if not four_fails(p+20):
            continue
        if any(p % q == 0 for q in range(2, isqrt(p)+1)):
            continue
        if not four_fails(p*p+20):
            continue
        if any(q % 5 != 1 for q in factors((p*p+5)//6)):
            continue
        numbers = [s, s+1, s+2, p+5, p*p+5, p+20, p*p+20]
        return dict(p=p, factorizations={str(n): factors(n) for n in numbers})
    return {}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    args = parser.parse_args()
    params = {"limit": 10000000}
    result = compute(params) if args.fresh else cached_exact(
        compute, params, inputs=["square_route.py", "replay.py", "variable-offset.md",
                                 "offset-obstructions.md"])
    print(json.dumps(result, sort_keys=True))
