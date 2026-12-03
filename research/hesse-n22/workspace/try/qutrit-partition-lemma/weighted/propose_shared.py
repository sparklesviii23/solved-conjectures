"""Use a float polar proposal to select trial bases for the central shared tuple."""

from itertools import combinations, permutations
import json
from pathlib import Path

import numpy as np


AXES = range(3)


def proposals():
    flux = [.48, .35, .63]
    rays = []
    for g in AXES:
        a, b = flux[(g+1)%3], 1-flux[(g+2)%3]
        for phase in AXES:
            ray = np.zeros(3, dtype=complex)
            ray[(g+1)%3] = np.sqrt(a/(a+b))
            ray[(g+2)%3] = np.sqrt(b/(a+b))*np.exp(2j*np.pi*phase/3)
            rays.append(ray)
    values = []
    for triple in combinations(range(9), 3):
        x = np.column_stack([rays[i] for i in triple])
        u, _, vh = np.linalg.svd(x)
        polar = u @ vh
        values.append(np.stack([np.rint(10**10*polar.real), np.rint(10**10*polar.imag)], axis=-1)
                      .astype('int64').reshape(-1, 2).tolist())
    output = Path(__file__).with_name("shared_proposals.json")
    output.write_text(json.dumps(values, separators=(",", ":"))+"\n")


if __name__ == "__main__":
    proposals()
