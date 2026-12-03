"""Exact score bound and rescue for the coarsened clock library."""

import gzip
from itertools import combinations
import json
from pathlib import Path

from verify_primal import (
    F, add, dot, final_bounds, frame_certificate, frob_up, from_coords, from_tokens,
    identity, matrix_sum, polar_bound, rounded_basis, scale, sqrt_down,
    sqrt_up, sub, trace,
)


def score(W, P):
    value = trace(dot(W, P))
    assert not value.im
    return value.re


def checked_clock(P, row, radius, denom, cutoff):
    U, polar_error = polar_bound(P, row["triple"], row, radius, denom)
    basis = rounded_basis(row["vectors"], denom)
    phases = from_tokens(row["eigenvalues"], denom)
    nominal = matrix_sum(scale(phase, Q) for phase, Q in zip(phases, basis))
    rho = frob_up(sub(U, nominal)) + polar_error
    gaps = {(a, b): sqrt_down((phases[a] - phases[b]).abs2())
            for a, b in combinations(range(3), 2)}
    assert min(gaps.values()) > 2 * rho
    close = []
    for (a, b), gap in gaps.items():
        if sqrt_up((phases[a] - phases[b]).abs2()) + 2 * rho < cutoff:
            close.append((a, b))
            upper = sqrt_up((phases[a] - phases[b]).abs2()) + 2 * rho
        else:
            assert gap - 2 * rho > cutoff
    assert len(close) <= 1
    merged = (close[0], gaps[close[0]] - 2 * rho, upper) if close else None
    return basis, rho, gaps, merged


def verify(data):
    denom = data["denom"]
    P, radius = frame_certificate(data)
    rows = data["clocks"]
    assert [tuple(row["triple"]) for row in rows] == list(combinations(range(9), 3))
    W = [from_coords([F(x, denom) for x in row]) for row in data["scores"]]
    assert len(P) == len(W) == 9
    norm = 3 * max(map(frob_up, W))
    cutoff = F(193, 1000)
    v = F(91, 125)
    roof = []
    coarsened = {}
    for row in rows:
        basis, rho, gaps, merged = checked_clock(P, row, radius, denom, cutoff)
        if merged:
            pair, lower, upper = merged
            lone = 3 - sum(pair)
            basis = (basis[lone], sub(identity(), basis[lone]))
            gap = min(gap for pair, gap in gaps.items() if lone in pair)
            coarsened[tuple(row["triple"])] = (lower, upper)
        else:
            gap = min(gaps.values())
        error = rho / (gap - rho)
        roof.append(sum(max(score(Wa, Q) for Wa in W) for Q in basis)
                    + len(basis) * norm * error)

    assert len(coarsened) == 30
    isotropic = scale((1-v)/9, identity())
    target = sum(score(Wa, add(scale(v/3, Pa), isotropic))
                 - norm * v * radius / 3 for Wa, Pa in zip(W, P))
    assert target - max(roof) > F(1, 2000)
    print("All 84 clocks checked, 30 coarsened at chord gap 193/1000.")
    print("At visibility 91/125, target score exceeds the coarse roof by > 1/2000.")
    fine = data["fine"]
    final_bounds(fine, P, radius, F(0), F(39009, 50000))
    print("Fine clock simulator verified at visibility 39009/50000.")

    rescue = data["rescue"]
    exception = (0, 4, 7)
    lower, upper = coarsened[exception]
    assert F(19234, 100000) < lower < upper < F(19235, 100000)
    other_merges = set(coarsened) - {exception}
    assert all(coarsened[triple][1] < lower for triple in other_merges)
    all_triples = set(combinations(range(9), 3))
    for row in rescue["clocks"]:
        triple = tuple(row["triple"])
        assert triple in all_triples
        if triple in other_merges:
            _, _, _, merged = checked_clock(P, row, radius, rescue["denom"], cutoff)
            assert merged
            a, b = merged[0]
            assert row["responses"][a] == row["responses"][b]
    for b, _ in rescue["reserve"]:
        assert tuple(rescue["clocks"][b]["triple"]) not in other_merges
    final_bounds(rescue, P, radius, F(0), F(77, 100))
    print("Restoring only triple (1, 5, 8) verifies a simulator at visibility 77/100.")
    print("Its chord gap is the largest of the 30 merged gaps, in (0.19234, 0.19235).")


if __name__ == "__main__":
    fixture = Path(__file__).with_name("coarse-roof.json.gz")
    verify(json.loads(gzip.decompress(fixture.read_bytes())))
