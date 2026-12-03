"""Find simultaneous failure of the two ratio tests and previous constructions."""
import argparse
import json
from math import isqrt
from harness_cache import cached_exact
from four_route import four_fails
from square_route import factors


def compute(params):
    for p in range(181, params["limit"]+1, 180):
        s = (p+4)//5
        linear = ((p+1)//2, (2*p+1)//3, (p+5)//6)
        if any(n % q == 0 for n in linear for q in (7, 13, 17, 19, 23)):
            continue
        if any(q % 5 != 1 for n in linear for q in factors(n)):
            continue
        if any(q % 4 != 1 for q in factors(s)):
            continue
        if any(q % 9 != 1 for q in factors((s+1)//2)):
            continue
        residues = [q % 14 for q in factors(s+2) if q % 14 != 1]
        if residues not in ([], [3]) or not four_fails(p+20):
            continue
        if any(p % q == 0 for q in range(2, isqrt(p)+1)):
            continue
        if not four_fails(p*p+20):
            continue
        if any(q % 5 != 1 for q in factors((p*p+5)//6)):
            continue
        numbers = (s,s+1,s+2,p+5,p*p+5,p+20,p*p+20,p+1,2*p+1)
        return {"p":p, "factors":{str(n):factors(n) for n in numbers}}
    return {"limit":params["limit"], "witness":None}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    args = parser.parse_args()
    params = {"limit": 200000000}
    result = compute(params) if args.fresh else cached_exact(
        compute, params, inputs=["four_route.py","square_route.py","replay.py",
                                 "four-and-ratio.md"])
    print(json.dumps(result, sort_keys=True))
