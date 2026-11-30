"""Replay the six-label example using coordinates multiplied by four."""
import json
from itertools import combinations

from harness_cache import cached_exact


def squared_distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def compute(params):
    scale = params["scale"]
    q = [[scale * int(i == j) for j in range(5)] for i in range(4)]
    q += [[-4, -4, 0, 0, 0], [0, 0, -4, -4, 0]]
    p = q[:4] + [[-1, -1, 3, 3, 6], q[5]]
    defects = {}
    for i, j in combinations(range(6), 2):
        delta = squared_distance(p[i], p[j]) - squared_distance(q[i], q[j])
        if delta:
            defects[f"{i + 1},{j + 1}"] = delta
    assert defects == {"5,6": 72}
    assert [sum(v[:4]) for v in q] == [4, 4, 4, 4, -8, -8]
    assert p[4][4] == 6 and all(p[i][4] == 0 for i in (0, 1, 2, 3, 5))
    # At the selected point, the six weights have numerators 5,5,5,5,2,2.
    weights = [5, 5, 5, 5, 2, 2]
    assert [sum(w * v[j] for w, v in zip(weights, q)) for j in range(5)] == [12] * 4 + [0]
    return {"coordinate_scale": scale, "pairs_checked": 15, "nonzero_scaled_squared_defects": defects}


if __name__ == "__main__":
    print(json.dumps(cached_exact(compute, {"scale": 4}, inputs=["harness_cache.py"]), indent=2))
