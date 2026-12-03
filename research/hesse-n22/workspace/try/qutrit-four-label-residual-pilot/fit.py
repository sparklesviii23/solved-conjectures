"""Float discovery. The exact proof is verify.py with certificate.json."""
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "qutrit-four-label-theorem"))
from lock import B, Lock

LABELS = (0, 2, 5, 6)
GRID = 10**9


def pack(matrix, mass):
    # Regularize strictly inside the positive cone before rounding.
    matrix = 0.9999 * matrix + 0.0001 * mass * np.eye(3) / 3
    entries = [matrix[0, 0].real, matrix[1, 1].real]
    for i, j in combinations(range(3), 2):
        entries.extend([matrix[i, j].real, matrix[i, j].imag])
    return np.rint(GRID * np.array(entries)).astype(int).tolist()


def fit_rays(coordinates, labels):
    rays = np.array([np.array(re) + 1j * np.array(im) for re, im in coordinates])
    solver = Lock(4)
    solver.prepare(rays / np.linalg.norm(rays, axis=1)[:, None])
    solution = solver.solve(1 / 15)
    if str(solution.status) not in {"Solved", "AlmostSolved"}:
        raise RuntimeError(solution.status)
    x = np.array(solution.x)
    blocks = []

    def store(assignments, mass, first, second):
        if mass > 1e-5:
            blocks.append({"labels": assignments, "mass": round(mass * GRID),
                           "first": pack(first, mass), "second": pack(second, mass)})

    def effect(mass, coords):
        return mass * np.eye(3) / 3 + np.einsum("i,ijk->jk", coords, B[1:])

    triples = list(combinations(labels, 3))
    for k, triple in enumerate(triples):
        offset = 17 * k
        mass = x[offset]
        first = effect(mass, x[offset + 1:offset + 9])
        second = effect(mass, x[offset + 9:offset + 17])
        store(triple, mass, first, second)
    pairs = list(permutations(labels, 2))
    for k, (single, double) in enumerate(pairs):
        offset = 17 * len(triples) + 9 * k
        mass = x[offset]
        first = effect(mass, x[offset + 1:offset + 9])
        store((single, double, double), mass, first, (mass * np.eye(3) - first) / 2)
    for k, label in enumerate(labels):
        mass = x[17 * len(triples) + 9 * len(pairs) + k]
        store((label,) * 3, mass, mass * np.eye(3) / 3, mass * np.eye(3) / 3)

    return {"rays": coordinates, "blocks": blocks}, x[-1]


def fit():
    with (HERE.parent / "qutrit-three-ray-selflock" / "survivor.json").open() as source:
        real, imag = json.load(source)["r"]
    data, margin = fit_rays([[real[j], imag[j]] for j in LABELS], LABELS)
    (HERE / "certificate.json").write_text(json.dumps(data, indent=2) + "\n")
    print(f"float solver margin {margin:.9g}; wrote {len(data['blocks'])} blocks")


if __name__ == "__main__":
    fit()
