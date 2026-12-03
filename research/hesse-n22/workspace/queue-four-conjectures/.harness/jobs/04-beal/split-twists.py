"""Test all cubic components above one split prime at the same value of C."""
import json
from harness_cache import cached_exact


def compute(params):
    q = params["prime"]
    roots = [a for a in range(q) if pow(a, 3, q) == 2]
    assert len(roots) == 3
    powers = {pow(a, 5, q) for a in range(q)}
    survivors = {}
    for i in range(5):
        allowed = [c for c in range(q)
                   if all((c - 4*a) * pow(a-1, -i, q) % q in powers for a in roots)]
        survivors[str(i)] = allowed
    return {"prime": q, "roots": roots, "surviving_c_by_twist": survivors}


def search(params):
    from math import isqrt
    tested = []
    for q in range(11, params["bound"] + 1, 5):
        if any(q % d == 0 for d in range(2, isqrt(q) + 1)):
            continue
        if sum(pow(a, 3, q) == 2 for a in range(q)) != 3:
            continue
        result = compute({"prime": q})
        tested.append(q)
        if not result["surviving_c_by_twist"]["3"]:
            return {"tested": tested, "obstruction": result}
    return {"tested": tested, "obstruction": None}


def exponent_prime(params):
    from itertools import product
    from verify_twist_product import multiply

    modulus = params["modulus"]
    surviving = set()
    for gamma in product(range(modulus), repeat=3):
        square = multiply(gamma, gamma, modulus)
        fifth = multiply(multiply(square, square, modulus), gamma, modulus)
        # (α−1)^3 = 1+3α−3α².
        a, b, c = multiply((1, 3, -3), fifth, modulus)
        if b == (-4) % modulus and c == 0:
            surviving.add(a)
    return sorted(surviving)


if __name__ == "__main__":
    print(json.dumps({
        "first": cached_exact(compute, {"prime": 31}, inputs=["harness_cache.py"]),
        "remaining": cached_exact(search, {"bound": 2000}, inputs=["harness_cache.py"]),
        "twist_3_c_mod_25": cached_exact(exponent_prime, {"modulus": 25},
                                         inputs=["verify_twist_product.py", "harness_cache.py"])
    }))
