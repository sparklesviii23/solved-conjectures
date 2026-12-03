"""Build a proposal for the exact rational sub-Hesse separating witness."""
from pathlib import Path
import argparse
import gzip
import json
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cert"))
import generate_primal as primal
from verify_sub_hesse import rational, verify_witness


def refine_rays(rays):
    denom = 10**28
    tokens = primal.quantize(rays)
    vectors = [rational.from_tokens(row, primal.DENOM) for row in tokens]
    axes = [0, 1, 3, 4, 5, 6, 7, 8]
    for _ in range(2):
        projectors = [rational.projector(vector) for vector in vectors]
        robust_identity = rational.identity()
        defect = rational.sub(rational.matrix_sum(projectors),
                              rational.scale(3, robust_identity))
        columns = []
        for j in axes:
            coords = [int(i == j) for i in range(9)]
            coords[2] = -sum(coords[:2])
            H = rational.from_coords(coords)
            derivatives = []
            for P in projectors:
                HP = rational.dot(H, P)
                derivatives.append(rational.sub(rational.add(HP, rational.dagger(HP)),
                                                rational.scale(2 * rational.trace(HP), P)))
            derivative = rational.hermitian_coords(rational.matrix_sum(derivatives))
            columns.append([derivative[i] for i in axes])
        inverse = rational.invert([list(row) for row in zip(*columns)])
        residual = rational.hermitian_coords(defect)
        delta = [0] * 9
        for axis, row in zip(axes, inverse):
            delta[axis] = -sum(a * residual[i] for a, i in zip(row, axes))
        delta[2] = -sum(delta[:2])
        transformation = rational.add(robust_identity, rational.from_coords(delta))
        moved = [rational.dot(transformation, [[z] for z in vector]) for vector in vectors]
        tokens = [[[round(z.re * denom), round(z.im * denom)] for (z,) in vector]
                  for vector in moved]
        vectors = [rational.from_tokens(row, denom) for row in tokens]
    candidates = np.array([[complex(float(z.re), float(z.im)) for z in row]
                           for row in vectors])
    candidates /= np.linalg.norm(candidates, axis=1)[:, None]
    return tokens, denom, candidates


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("sub-hesse-dual.json.gz"))
    parser.add_argument("--visibility", default="7931/10000")
    parser.add_argument("--expected-ceiling", type=int, default=782031)
    parser.add_argument("--refine-center", action="store_true")
    args = parser.parse_args()
    source = json.loads(args.source.read_text())
    radial_data = np.array(source["rays"])
    rays = radial_data[..., 0] + 1j * radial_data[..., 1]
    for _ in range(300):
        rays /= np.linalg.norm(rays, axis=1)[:, None]
        gram = rays.conj().T @ rays
        values, vectors = np.linalg.eigh(gram)
        rays = (rays @ (vectors * np.sqrt(3/values))) @ vectors.conj().T
    rays /= np.linalg.norm(rays, axis=1)[:, None]
    raw_costs = np.array(source["dual_cost"])
    costs = raw_costs[..., 0] + 1j * raw_costs[..., 1]
    costs = (costs + costs.conj().swapaxes(-1, -2))/2
    primal.DENOM = 10**16
    if args.refine_center:
        ray_tokens, ray_denom, rays = refine_rays(rays)
    else:
        ray_tokens, ray_denom = primal.quantize(rays), primal.DENOM
    clocks = primal.clocks([np.outer(x, x.conj()) for x in rays], 1e-10, False)
    clocks = [{key: value for key, value in row.items() if key not in ("stability", "cols")}
              for row in clocks]
    result = dict(denom=primal.DENOM, rays=ray_tokens, rays_denom=ray_denom, clocks=clocks,
                  dual_cost=primal.quantize(costs), visibility=args.visibility,
                  expected_ceiling=args.expected_ceiling)
    for exponent in range(25 if args.refine_center else 17, 9, -1):
        result["center_radius"] = f"1e-{exponent}"
        try:
            primal.frame_certificate(result | {"denom": ray_denom})
            break
        except AssertionError:
            continue
    else:
        raise ValueError("Could not certify Parseval correction")
    for margin in ("1/100", "1/200", "1/500", "1/2000", "1/10000"):
        result["margin"] = margin
        try:
            verify_witness(result)
            break
        except AssertionError:
            if margin == "1/10000":
                raise
    else:
        raise ValueError("Could not certify separation")
    with gzip.open(args.output, "wt") as file:
        json.dump(result, file, separators=(",", ":"))


if __name__ == "__main__":
    main()
