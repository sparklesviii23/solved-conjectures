"""Fit a rational rescue proposal on the same center as the clock-only dual."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import gzip
import json

import numpy as np
from scipy.linalg import qr

from generate_primal import coords, fit
from verify_primal import frame_certificate
from verify_rescue import verify_basis, verify_data


def simplex(values, denom):
    weights = [max(0, F(float(value))) for value in values]
    if not any(weights):
        return [denom] + [0] * (len(values) - 1)
    quotas = [weight * denom / sum(weights) for weight in weights]
    counts = [quota.numerator // quota.denominator for quota in quotas]
    order = sorted(range(len(quotas)), key=lambda index: quotas[index] - counts[index], reverse=True)
    for index in order[:denom - sum(counts)]:
        counts[index] += 1
    return counts


def build(source):
    denom = source["denom"]

    def vectors(tokens):
        z = np.array(tokens, dtype=float) / denom
        return z[..., 0] + 1j * z[..., 1]

    def quantize(z):
        return np.rint(np.stack((z.real, z.imag), axis=-1) * denom).astype(np.int64).tolist()

    def add_coordinates(row, basis):
        return dict(row, cols=[coords(np.outer(v, v.conj())) for v in basis.T])

    rays = vectors(source["rays"])
    rays /= np.linalg.norm(rays, axis=1)[:, None]
    projectors = [np.outer(ray, ray.conj()) for ray in rays]
    exact_projectors, center_error = frame_certificate(source)
    library = [add_coordinates(row, np.linalg.qr(vectors(row["vectors"]).T, mode="complete")[0])
               for row in source["clocks"]
               if verify_basis(exact_projectors, row, center_error, denom)[1] < F(1, 10**7)]
    for i, j in combinations(range(9), 2):
        values, basis = np.linalg.eigh(projectors[i] - projectors[j])
        if min(np.diff(values)) < 1e-4:
            continue
        row = {"pair": [i, j], "vectors": quantize(basis.T[:2]),
               "eigenvalues": np.rint(values * denom).astype(np.int64).tolist()}
        library.append(add_coordinates(row, basis))
    h, weights = fit(projectors, library)
    print("Numerical pair-augmented fit", h, flush=True)

    retained_indices = [i for i, vector in enumerate(weights) if vector[0] >= 1e-12]
    probabilities = simplex(weights[retained_indices, 0], denom)
    rows = []
    for index, probability in zip(retained_indices, probabilities):
        row = {key: value for key, value in library[index].items() if key != "cols"}
        row["weight"] = probability
        row["responses"] = [simplex(x, denom) for x in weights[index, 1:].reshape(3, 9)]
        rows.append(row)

    _, _, pivots = qr(np.array([col for i in retained_indices for col in library[i]["cols"]]).T,
                      pivoting=True)
    payload = {
        "center_visibility": str(F(81232, 100000)),
        "visibility": str(F(int(h * 10**11), 10**11)),
        "reserve": [divmod(int(j), 3) for j in pivots[:9]],
        "real": False,
        "clocks": rows,
    }
    verify_data(payload, source)
    return payload


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    with gzip.open(here.parent / "search/sub-hesse-dual.json.gz", "rt") as input_file:
        rescue = build(json.load(input_file))
    output = json.dumps(rescue, separators=(",", ":")).encode()
    (here / "rescue.json.gz").write_bytes(gzip.compress(output, mtime=0))
