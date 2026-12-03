"""Independent polynomial product replay of the quartic twist obstruction."""
from itertools import product
import json
from harness_cache import cached_exact


from verify_twist_product import multiply


def compute(params):
    modulus = params["modulus"]
    counts = [0] * 4
    for gamma in product(range(modulus), repeat=3):
        value = (1, 0, 0)
        for _ in range(4):
            value = multiply(value, gamma, modulus)
        for twist in range(4):
            a, b, c = value
            if a % 2 == 1 and b == 0 and c == (-2) % modulus:
                counts[twist] += 1
            value = multiply(value, (-1, 1, 0), modulus)
    return {"modulus": modulus, "counts_by_twist": counts}


if __name__ == "__main__":
    print(json.dumps([cached_exact(compute, {"modulus": m}, inputs=["harness_cache.py", "verify_twist_product.py"])
                      for m in (2, 4)]))
