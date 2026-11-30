"""Exact geometry control for the two simultaneous nonedge intersections."""
import json
from fractions import Fraction as F
from itertools import product
from harness_cache import cached_exact


def compute(params):
    # Barycentric coordinates in the affine span of the six aligned labels.
    anchors = [[F(i == j) for j in range(6)] for i in range(6)]
    p = [[F(c, 3) for c in row] for row in
         [(-6,-3,4,4,2,2), (-3,-6,2,2,4,4)]] + anchors
    gale = [(2,-1), (-1,2), (3,0), (0,3), (-2,0), (-2,0), (0,-2), (0,-2)]
    assert all(sum(v) == 1 for v in p)
    for axis in range(2):
        for coordinate in range(6):
            assert sum(g[axis]*v[coordinate] for g,v in zip(gale,p)) == 0
    # The six anchor columns are independent. The two displayed relations
    # therefore describe the whole affine kernel. The proof in the note
    # classifies every real direction; this grid independently probes it.
    exceptional = set()
    bound = params["direction_bound"]
    for x,y in product(range(-bound,bound+1), repeat=2):
        if (x,y) == (0,0):
            continue
        positive = tuple(i for i,(a,b) in enumerate(gale) if a*x+b*y > 0)
        assert len(positive) >= 2
        if len(positive) == 2:
            exceptional.add(positive)
    assert exceptional == {(0,2),(1,3)}
    assert p[0][1] == p[1][0] == -1
    return {"affine_dimension":5, "nonedges_zero_based":sorted(exceptional),
            "ratios":["1/2","1/2"], "integer_directions_checked":(2*bound+1)**2-1}


if __name__ == "__main__":
    print(json.dumps(cached_exact(compute, {"direction_bound": 6},
                                  inputs=["harness_cache.py"]), indent=2))
