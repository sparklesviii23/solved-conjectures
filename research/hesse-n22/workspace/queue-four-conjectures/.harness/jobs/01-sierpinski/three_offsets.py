"""Find the first prime missed by the proposed three offsets."""
import argparse
import json
from math import isqrt
from harness_cache import cached_exact
from replay import criterion


def compute(params):
    for p in range(11, params["limit"]+1, 10):
        if any(p % j == 0 for j in range(2, isqrt(p)+1)):
            continue
        s = (p+4)//5
        if any(criterion(p, x) for x in range(s, s+3)):
            continue
        return {"p": p, "s": s}
    return {}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fresh", action="store_true")
    args = parser.parse_args()
    params = {"limit": 100000}
    result = compute(params) if args.fresh else cached_exact(
        compute, params, inputs=["replay.py", "reduction.md"])
    print(json.dumps(result, sort_keys=True))
