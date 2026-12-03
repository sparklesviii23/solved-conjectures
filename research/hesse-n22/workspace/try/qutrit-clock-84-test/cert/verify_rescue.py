"""Verify a pair-plane rescue on the exact center of the clock-only dual."""
from itertools import combinations
import gzip
import json
from pathlib import Path
import pkgutil
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import verify_primal as rational

F = rational.F


def verify_basis(projectors, row, center_error, denom):
    if "pair" not in row:
        return rational.verify_clock(projectors, row, center_error, denom)
    i, j = row["pair"]
    assert 0 <= i < j < 9
    basis = rational.rounded_basis(row["vectors"], denom)
    phases = [F(value, denom) for value in row["eigenvalues"]]
    assert len(phases) == 3 and phases[0] < phases[1] < phases[2]
    contrast = rational.sub(projectors[i], projectors[j])
    approximation = rational.matrix_sum(
        rational.scale(value, projector) for value, projector in zip(phases, basis)
    )
    # Both matrices are Hermitian. Disjoint Weyl intervals separate all
    # three actual eigenvalues, including the perpendicular null line.
    radius = rational.frob_up(rational.sub(contrast, approximation)) + 2 * center_error
    gap = min(phases[1] - phases[0], phases[2] - phases[1])
    assert 2 * radius < gap
    return basis, radius / (gap - radius)


def verify_data(payload, upper):
    data = {**payload, **{key: upper[key] for key in ("rays", "denom", "center_radius")}}
    assert len(data["rays"]) == 9 and data["real"] is False
    assert "exact_hesse" not in data
    pairs = [tuple(row["pair"]) for row in data["clocks"] if "pair" in row]
    triples = [tuple(row["triple"]) for row in data["clocks"] if "triple" in row]
    assert pairs and len(data["clocks"]) == len(pairs) + len(triples)
    assert set(pairs) <= set(combinations(range(9), 2))
    assert set(triples) <= set(combinations(range(9), 3))
    assert len(pairs) == len(set(pairs)) and len(triples) == len(set(triples))
    projectors, center_error = rational.frame_certificate(data)
    v = F(data["center_visibility"])
    assert v > F("0.79312842")
    residual, ratio = rational.final_bounds(data, projectors, center_error, F(0), v,
                                            basis_verifier=verify_basis)
    assert ratio < 1
    residual_report = F(-(-residual * 10**12 // 1), 10**12)
    print(f"Same exact sub-Hesse center: with pair-plane bases v >= {v}, "
          f"{len(triples)} clocks, {len(pairs)} pairs, residual <= {residual_report}.")
    return v


def verify():
    def load(name):
        resource = pkgutil.get_data(__name__, name)
        assert resource is not None, f"Missing certificate data {name}"
        return json.loads(gzip.decompress(resource))

    verify_data(load("rescue.json.gz"), load("sub-hesse-dual.json.gz"))


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    with gzip.open(here / "rescue.json.gz", "rt") as rescue:
        with gzip.open(here.parent / "search/sub-hesse-dual.json.gz", "rt") as upper:
            verify_data(json.load(rescue), json.load(upper))
