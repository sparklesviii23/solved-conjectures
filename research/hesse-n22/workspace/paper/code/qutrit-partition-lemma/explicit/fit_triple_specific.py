"""Generate proposals for the interval replay on the archived two-pair frame."""
import gzip
import json
from pathlib import Path

import cvxpy as cp
import numpy as np

from fit_mixture_obstruction import run_rays
from screen_transport import I, Transport

ROOT = Path(__file__).resolve().parent
CENTER = ROOT.parents[1] / "qutrit-clock-84-test/reducible-limit/coupled-dual.json.gz"


def encode(matrix, denominator):
    return [
        [round(matrix[i, j].real * denominator), round(matrix[i, j].imag * denominator)]
        for i, j in zip(*np.triu_indices(3))
    ]


def fit_primal(t):
    size = len(t.labels)
    Q = [cp.Variable((3, 3), hermitian=True) for _ in range(size)]
    slack = cp.Variable()
    constraints = [A - slack * I >> 0 for A in Q]
    constraints += [cp.trace(A) == 1 for A in Q]
    constraints += [sum(Q[i : i + 3]) == I for i in range(0, size, 3)]
    constraints += [
        sum(t.masses[j] * Q[j] for j in np.flatnonzero(t.labels == i)) == t.target[i]
        for i in range(8)
    ]
    problem = cp.Problem(cp.Maximize(slack), constraints)
    problem.solve(solver="CLARABEL")
    print("Full PSD slack", problem.status, slack.value, flush=True)
    return [encode(A.value, 10**10) for A in Q]


def build():
    archive = json.loads(gzip.decompress(CENTER.read_bytes()))
    frame = {key: archive[key] for key in ("rays", "rays_denom", "center_radius")}
    frame["denom"] = frame["rays_denom"]
    tokens = np.array(frame["rays"], dtype=float) / frame["rays_denom"]
    rays = tokens[..., 0] + 1j * tokens[..., 1]
    t = Transport(rays)
    minimum = np.linalg.svd(t.rays, compute_uv=False)[:, -1].min()
    print("Minimum ray singular value", minimum, flush=True)
    bound, _, conditions = run_rays(rays, iterations=28, negative_stop=-0.002)
    print("Finite LP obstruction", bound, len(conditions), flush=True)
    assert bound < -0.001
    roots = []
    for triple in t.triples:
        X = rays[triple]
        unitary, singular, _ = np.linalg.svd(X)
        H = (unitary * singular) @ unitary.conj().T
        roots.append(encode(H, 10**15))
    tests = []
    for triple, i, vector, weight in conditions:
        tests.append([triple, i, [
            [round(x.real * 10**7), round(x.imag * 10**7)] for x in vector
        ], round(weight * 10**10)])
    data = dict(frame=frame, roots=roots, tests=tests, primal=fit_primal(t))
    path = ROOT / "triple-specific.json.gz"
    path.write_bytes(gzip.compress(json.dumps(data, separators=(",", ":")).encode(), mtime=0))


if __name__ == "__main__":
    build()
