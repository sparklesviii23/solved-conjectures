"""Exact global-twist filters for the two cubic presentations of powers of 2."""
from itertools import product
import json
from harness_cache import cached_exact
from verify_twist_product import multiply


def compute(params):
    cubes = [a for a in range(31) if a**3 % 31 == 2]
    fifths = {pow(a, 5, 31) for a in range(31)}
    by_twist = [set() for _ in range(5)]
    for g in product(range(5), repeat=3):
        square = multiply(g, g, 25)
        value = multiply(multiply(square, square, 25), g, 25)
        for values in by_twist:
            values.add(value)
            value = multiply(value, (-1, 1, 0), 25)
    rows = []
    for h in params["representatives"]:
        k, r = divmod(h, 3)
        target = tuple(-2**k % 25 if j == r else 0 for j in (1, 2))
        for i, values in enumerate(by_twist):
            small = sorted(c for c, b, d in values if (b, d) == target)
            split = [c for c in range(31) if all(
                (c - 2**k * a**r) * pow(a-1, -i, 31) % 31 in fifths for a in cubes)]
            rows.append(dict(h=h, i=i, mod25=small, mod31=split))
    return rows


if __name__ == "__main__":
    print(json.dumps(cached_exact(compute, {"representatives": [h for h in range(1,15) if h%3]},
                                  inputs=["harness_cache.py", "verify_twist_product.py"]), indent=2))
