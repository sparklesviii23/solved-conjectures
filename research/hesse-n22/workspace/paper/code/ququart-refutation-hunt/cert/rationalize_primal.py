"""Generate an exact primal certificate from a numerical LP and exact input effects."""

import argparse
from fractions import Fraction
import gzip
import json
from pathlib import Path

import numpy as np

from exact_candidate import verify_candidate


def rational_chart(unitary, denom):
    eye = np.eye(4)
    phases = np.exp(2j * np.pi * np.arange(64) / 64)
    trial = phases[:, None, None] * unitary
    U = trial[np.linalg.svd(trial + eye, compute_uv=False)[:, -1].argmax()]
    K = np.linalg.solve(U + eye, U - eye)
    chart = np.rint(denom * np.stack([K.real, K.imag], axis=-1)).astype(np.int64)
    for i in range(4):
        chart[i, i, 0] = 0
        for j in range(i):
            chart[i, j] = chart[j, i] * [-1, 1]
    return chart.tolist()


def convert(effects, weights, bases, labels, v, scale, denom=10**10):
    rounded = np.rint(denom * weights).astype(np.int64)
    total = int(rounded.sum())
    strategies = [
        {"chart": rational_chart(U, denom), "weight": str(Fraction(int(weight), total)),
         "labels": pat.tolist()}
        for weight, U, pat in zip(rounded, bases, labels) if weight > 0
    ]
    return {"effects": effects, "primal": {"scale": str(scale), "visibility": str(v),
                                           "chart_denominator": denom, "strategies": strategies}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("effects", type=Path)
    parser.add_argument("numerical", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--visibility", type=Fraction, required=True)
    parser.add_argument("--scale", type=Fraction, required=True)
    args = parser.parse_args()
    effects = json.loads(args.effects.read_text())["effects"]
    with np.load(args.numerical, allow_pickle=False) as fixture:
        data = convert(effects, fixture["weights"], fixture["bases"], fixture["labels"],
                       args.visibility, args.scale)
    print("Certified", *(str(endpoint) for endpoint in verify_candidate(data)))
    args.output.write_bytes(gzip.compress(json.dumps(data, separators=(",", ":")).encode(), mtime=0))
