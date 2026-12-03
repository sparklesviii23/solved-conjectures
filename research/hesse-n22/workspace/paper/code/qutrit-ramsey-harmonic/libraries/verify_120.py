"""Exact upper bound on the visibility of the 120-basis library (84 isotropic clock bases plus the
36 pair bases eig(P_i - P_j)) on one exact equal-weight Parseval frame, over every relabelling.

Clock enclosures reuse verify_primal.verify_clock. For a pair basis: H0 = P_i^0 - P_j^0 (nominal,
rational) has eigenvalues s0, 0, -s0 with s0^2 = 1 - tr(P_i^0 P_j^0). For a rational vector x with
Rayleigh quotient mu and residual r = |H0 x - mu x|/|x|, if every other eigenvalue is at distance
>= delta > r from mu then the angle to the true eigenvector has sine <= r/delta (Davis-Kahan).
The exact centre moves H by at most 2*center_error in operator norm; with eigenvalue gap s0 this adds
sine <= 2e/(s0 - 2e). A rank-one projector difference has trace norm twice that sine. The third
projector is the complement."""
from itertools import combinations
import gzip, json, sys
from pathlib import Path
try:
    import verify_primal as rational
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "qutrit-clock-84-test" / "cert"))
    import verify_primal as rational
F = rational.F

def pairing(A, B):
    value = rational.trace(rational.dot(A, B))
    assert value.im == 0
    return value.re

def matvec(A, x):
    return [sum((a*b for a, b in zip(row, x)), rational.Complex()) for row in A]

def pair_support(projectors, row, costs, max_norm, center_error, denom):
    i, j = row["pair"]
    H0 = rational.sub(projectors[i], projectors[j])
    q = 1 - pairing(projectors[i], projectors[j])
    assert q > 0
    s_low = rational.sqrt_down(q)
    assert 100 * center_error < s_low
    shift = 2 * center_error / (s_low - 2 * center_error)
    nominal, sines = [], []
    for sign, tokens in zip((1, -1), row["vectors"]):
        x = rational.from_tokens(tokens, denom)
        n = rational.inner(x, x).re
        assert n > 0
        Hx = matvec(H0, x)
        mu = rational.inner(x, Hx)
        assert mu.im == 0
        mu = mu.re / n
        assert sign * mu > 0                      # other eigenvalues 0 and -sign*s0 are at distance >= |mu|
        res2 = sum((h - mu * z).abs2() for h, z in zip(Hx, x)) / n
        sine = rational.sqrt_up(res2 / (mu * mu))
        assert sine < F(1, 2)
        nominal.append([[a * b.conj() / n for b in x] for a in x])
        sines.append(sine + shift)
    nominal.append(rational.sub(rational.identity(), rational.add(nominal[0], nominal[1])))
    upper = sum(max(pairing(a, qp) for a in costs) for qp in nominal)
    return upper + max_norm * 4 * (sines[0] + sines[1])

def verify_120(data):
    frame_data = data | {"denom": data.get("rays_denom", data["denom"])}
    projectors, center_error = rational.frame_certificate(frame_data)
    costs = [[rational.from_tokens(r, data["denom"]) for r in m] for m in data["dual_cost"]]
    assert len(costs) == len(projectors) == 9
    assert all(rational.dagger(c) == c for c in costs)
    norms = [rational.frob_up(c) for c in costs]
    v = F(data["visibility"])
    target = sum(pairing(a, rational.add(rational.scale(v/3, p), rational.scale((1-v)/9, rational.identity())))
                 for a, p in zip(costs, projectors))
    target_lower = target - 2 * center_error * v/3 * sum(norms)
    slope = sum(pairing(a, rational.sub(rational.scale(F(1, 3), p), rational.scale(F(1, 9), rational.identity())))
                for a, p in zip(costs, projectors))
    derivative_lower = slope - 2 * center_error/3 * sum(norms)
    assert derivative_lower > 0
    assert [tuple(r["triple"]) for r in data["clocks"]] == list(combinations(range(9), 3))
    supports = []
    for r in data["clocks"]:
        basis, err = rational.verify_clock(projectors, r, center_error, data["denom"])
        supports.append(sum(max(pairing(a, qp) for a in costs) for qp in basis) + 6 * max(norms) * err)
    assert [tuple(r["pair"]) for r in data["pairs"]] == list(combinations(range(9), 2))
    for r in data["pairs"]:
        supports.append(pair_support(projectors, r, costs, max(norms), center_error, data["denom"]))
    assert len(supports) == 120
    margin = F(data["margin"])
    assert margin > 0 and max(supports) + margin < target_lower
    origin = sum(rational.trace(c).re for c in costs) / 9
    assert max(supports) >= origin
    upper = (max(supports) - origin) / derivative_lower
    assert upper < v
    ceiling = -(-upper * 10**6 // 1)
    assert ceiling <= int(data["expected_ceiling"])
    print(f"All 120 bases (84 clock + 36 pair) separated at v={v} by rational margin > {margin}. "
          f"Certified 120-basis visibility upper bound {ceiling}/1000000.")
    return ceiling

if __name__ == "__main__":
    for name in sys.argv[1:]:
        with gzip.open(name, "rt") as f:
            verify_120(json.load(f))
