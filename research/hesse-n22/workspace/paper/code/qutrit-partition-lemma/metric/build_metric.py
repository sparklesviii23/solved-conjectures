"""Generate rational root, potential, and slot proposals for the metric replay."""
import gzip
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from transport import proposed

HERE = Path(__file__).resolve().parent
CENTER = HERE.parent / "explicit/triple-specific.json.gz"
UPPER = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))


def encode(matrix, denominator):
    return [
        [int(mp.nint(mp.re(matrix[i, j]) * denominator)),
         int(mp.nint(mp.im(matrix[i, j]) * denominator))]
        for i, j in UPPER
    ]


def root_proposals(frame):
    from itertools import combinations

    mp.mp.dps = 75
    normalized = []
    for row in frame["rays"]:
        ray = [mp.mpc(a, b) for a, b in row]
        norm = mp.sqrt(sum(abs(z)**2 for z in ray))
        normalized.append([z / norm for z in ray])
    roots = []
    for triple in combinations(range(9), 3):
        X = mp.matrix([normalized[i] for i in triple])
        vals, vecs = mp.eighe(X * X.H)
        root = vecs * mp.diag([mp.sqrt(x) for x in vals]) * vecs.H
        roots.append(encode(root, 10**32))
    return roots


def build():
    frame = json.loads(gzip.decompress(CENTER.read_bytes()))["frame"]
    tokens = np.array(frame["rays"], dtype=float) / frame["rays_denom"]
    rays = tokens[..., 0] + 1j * tokens[..., 1]
    slots, Y = proposed(rays, eta=0.2, power=1, return_details=True)
    print("Numerical matrix-metric PSD slack", np.linalg.eigvalsh(slots).min())
    encoded = []
    for potential in Y[:8]:
        row = encode(potential, 10**13)
        row[5][0] = -row[0][0] - row[3][0]
        encoded.append(row)
    data = {
        "frame": frame,
        "roots": root_proposals(frame),
        "potentials": encoded,
        "slots": [encode(Q, 10**13) for Q in slots.reshape(-1, 3, 3)],
    }
    destination = HERE / "metric-certificate.json.gz"
    destination.write_bytes(gzip.compress(json.dumps(data, separators=(",", ":")).encode(), mtime=0))


if __name__ == "__main__":
    build()
