"""Float scan of the unrestricted four-label lock on three seven-ray geometries."""

import json
import sys
from itertools import combinations
from pathlib import Path

import clarabel
import numpy as np
import scipy

EXPERIMENTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPERIMENTS / "qutrit-dual-game-k7"))
from lock import Lock


def load_rays(source):
    data = json.loads((EXPERIMENTS / source).read_bytes())
    if "r" in data:
        real, imag = np.asarray(data["r"], dtype=float)
        rays = real + 1j * imag
    else:
        # Reconstruct the boundary geometry as in qutrit-close-k7/verify.py.
        rays = np.zeros((7, 3), dtype=complex)
        rays[:, 0] = 1
        for i, (a, b, c) in enumerate(data["points"]):
            axis = 1 if i in (0, 1, 5) else 2
            amplitude = 1 if i < 5 else 0.5
            rays[i, axis] = amplitude * complex(a, b) / c
    return rays / np.linalg.norm(rays, axis=1, keepdims=True)


def scan(name, source):
    rays = load_rays(source)
    if rays.shape != (7, 3):
        raise ValueError(f"{source} must encode seven qutrit rays")
    lock = Lock(4)
    tolerance = 1e-8
    solved = []
    print(f"\nfloat geometry={name} source={source}")
    for labels in combinations(range(len(rays)), 4):
        lock.prepare(rays[list(labels)])
        solution = lock.solve(1 / 12)
        status = str(solution.status)
        epsilon = solution.x[lock.ie] if solution.x is not None else float("nan")
        print(f"labels={labels} status={status} eps={epsilon:+.11f}")
        if status in ("Solved", "AlmostSolved") and np.isfinite(epsilon):
            solved.append((epsilon, labels))
    if not solved:
        raise RuntimeError(f"No usable solver results for {name}")
    best, labels = max(solved)
    positive = sum(epsilon > tolerance for epsilon, _ in solved)
    print(f"summary {name}: solved={len(solved)}/35 eps>1e-8={positive} "
          f"max_eps={best:+.11f} best_labels={labels}")


if __name__ == "__main__":
    print(f"float unrestricted four-label lock at tau=1/12, zero-based labels; "
          f"numpy={np.__version__} scipy={scipy.__version__} "
          f"clarabel={clarabel.__version__}")
    scan("triple-survivor", "qutrit-three-ray-selflock/survivor.json")
    scan("boundary-0", "qutrit-close-k7/counterexample.json")
    scan("box", "qutrit-close-k7/box.json")
