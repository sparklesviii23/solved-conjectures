"""Check the join example with rational arithmetic, without external data."""
import json
from fractions import Fraction as F
from itertools import combinations

from harness_cache import cached_exact


def norm2(v):
    return sum(x * x for x in v)


def dist2(v, w):
    return norm2([a - b for a, b in zip(v, w)])


def compute(params):
    mass = F(params["apex_weight"])
    p, q = [], []
    for k in range(10):
        is_tip = k < 4
        layer = k // 2 if is_tip else (k - 4) // 3
        pos = [F(0)] * 7
        pos[0] = F(2 * layer - 1, 2)
        start = 1 + 3 * layer
        if is_tip:
            pos[start + 2] = F((-1) ** k, 10)
        else:
            pos[start:start + 2] = [(2, 0), (0, 2), (-2, -2)][(k - 4) % 3]
        p.append(pos)
        v = [F(0)] * 8
        if is_tip:
            v[layer] = F(2 * (-1) ** k, 3)
        else:
            v[k - 2] = F(1, 10)
        q.append(v)

    weights = [(1 - 6 * mass) / 4] * 4 + [mass] * 6
    y = [sum(w * v[j] for w, v in zip(weights, q)) for j in range(8)]
    moment_p = sum(w * norm2(v) for w, v in zip(weights, p))
    var_q = sum(w * norm2(v) for w, v in zip(weights, q)) - norm2(y)
    assert all(sum(w * v[j] for w, v in zip(weights, p)) == 0 for j in range(7))
    defects = {(i, j): dist2(p[i], p[j]) - dist2(q[i], q[j])
               for i, j in combinations(range(10), 2)}
    assert {ij for ij, d in defects.items() if d <= 0} == {(0, 1), (2, 3)}
    center = [(a + b) / 2 for a, b in zip(q[4], q[5])]
    radius2 = defects[4, 5] / 4
    margin = radius2 - max(dist2(v, center) for v in q)
    assert margin > 0 and moment_p < var_q
    return {"pairs": len(defects), "strict_edge_contractions": 43,
            "maximum_centered_defect": str(moment_p - var_q),
            "off_center_squared_radius": str(radius2),
            "minimum_power_on_Q": str(margin)}


if __name__ == "__main__":
    print(json.dumps(cached_exact(compute, {"apex_weight": "1/1000"},
                                  inputs=["harness_cache.py"]), indent=2))
