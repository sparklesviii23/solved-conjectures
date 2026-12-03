"""Rational separation for all isotropic clock relabelings of one Parseval frame."""
from itertools import combinations
from pathlib import Path
import gzip
import json
import sys

try:
    import verify_primal as rational
except ModuleNotFoundError as error:
    if error.name != "verify_primal":
        raise
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cert"))
    import verify_primal as rational

F = rational.F


def verify_witness(data):
    frame_data = data | {"denom": data.get("rays_denom", data["denom"])}
    projectors, center_error = rational.frame_certificate(frame_data)
    costs = [[rational.from_tokens(row, data["denom"]) for row in matrix]
             for matrix in data["dual_cost"]]
    assert len(costs) == len(projectors) == 9
    assert all(rational.dagger(cost) == cost for cost in costs)
    norms = [rational.frob_up(cost) for cost in costs]
    visibility = F(data["visibility"])
    assert F(3, 4) < visibility <= F(7931, 10000)

    def pairing(A, B):
        value = rational.trace(rational.dot(A, B))
        assert value.im == 0
        return value.re

    nominal_target = [
        rational.add(rational.scale(visibility/3, projector),
                     rational.scale((1-visibility)/9, rational.identity()))
        for projector in projectors
    ]
    # The difference of two rank-one projectors has rank at most two.
    value = sum(pairing(a, t) for a, t in zip(costs, nominal_target))
    target_lower = value - 2 * center_error * visibility/3 * sum(norms)
    slope = sum(pairing(a, rational.sub(rational.scale(F(1, 3), p),
                                        rational.scale(F(1, 9), rational.identity())))
                for a, p in zip(costs, projectors))
    assert slope > 2 * center_error/3 * sum(norms)

    triples = list(combinations(range(9), 3))
    assert [tuple(row["triple"]) for row in data["clocks"]] == triples
    supports = []
    for row in data["clocks"]:
        basis, spectral_error = rational.verify_clock(projectors, row, center_error,
                                                       data["denom"])
        upper = sum(max(pairing(a, q) for a in costs) for q in basis)
        # Each rank-one spectral-projector displacement has trace norm
        # at most twice its operator norm.
        supports.append(upper + 6 * max(norms) * spectral_error)

    margin = F(data["margin"])
    assert max(supports) + margin < target_lower
    assert margin > 0
    origin = sum(rational.trace(cost).re for cost in costs) / 9
    derivative_lower = slope - 2 * center_error/3 * sum(norms)
    assert max(supports) >= origin
    upper = (max(supports) - origin) / derivative_lower
    ceiling = -(-upper * 10**6 // 1)
    assert upper < visibility
    expected = int(data.get("expected_ceiling", 782031))
    assert ceiling <= expected
    print(f"All {len(supports)} isotropic clocks separated at v={visibility}"
          f" by rational margin > {margin}. Certified visibility upper bound"
          f" {ceiling}/1000000.")
    return margin


if __name__ == "__main__":
    filenames = sys.argv[1:] or [Path(__file__).with_name("sub-hesse-dual.json.gz")]
    for source in filenames:
        with gzip.open(source, "rt") as file:
            verify_witness(json.load(file))
