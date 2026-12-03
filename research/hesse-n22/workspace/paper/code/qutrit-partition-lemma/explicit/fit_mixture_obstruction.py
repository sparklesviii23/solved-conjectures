"""Generate a rational witness proposal for all triple-dependent polar mixtures."""
import argparse
from pathlib import Path
import json

import numpy as np
from scipy.optimize import linprog

from screen_transport import I, Transport, polar, projectors

QUATERNIONS = ((-3, -5, 5, -5), (3, -4, 0, -1))


def rotation(q):
    a, b, c, d = map(int, q)
    return np.array([
        [a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)],
        [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)],
        [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d],
    ]) / (a*a+b*b+c*c+d*d)


def run(quaternions, iterations=18):
    rays = np.concatenate([np.eye(3), *map(rotation, quaternions)])
    return run_rays(rays, iterations)


def run_rays(rays, iterations=18, *, negative_stop=-1e-7):
    t = Transport(rays)
    pure = projectors(polar(t.rays).reshape(-1, 3)).reshape(-1, 3, 3, 3)
    direction = pure - I / 3
    num = len(direction)
    base = t.correct(np.broadcast_to(I / 3, pure.shape)).reshape(-1, 3, 3)
    directions = np.zeros((*base.shape, num), dtype=complex)
    for j in range(num):
        this = np.zeros_like(direction)
        this[j] = direction[j]
        directions[..., j] = t.correct(
            this, target=np.zeros_like(t.target)
        ).reshape(-1, 3, 3)
    constraints = []
    data = []
    constants = []
    coefficients = np.ones(num) * 0.7
    for _ in range(iterations):
        matrices = base + np.einsum("aijc,c->aij", directions, coefficients)
        eigenvalues, vectors = np.linalg.eigh(matrices)
        low = np.flatnonzero(eigenvalues[:, 0] < max(0.001, eigenvalues[:,0].min() + 0.03))
        if len(low) == 0:
            return eigenvalues[:,0].min(), coefficients, []
        vectors = vectors[low, :, 0]
        data.extend(zip(low.tolist(), vectors.tolist()))
        constraints.extend(np.einsum("ai,aijc,aj->ac", vectors.conj(), directions[low], vectors).real.tolist())
        constants.extend(np.einsum("ai,aij,aj->a", vectors.conj(), base[low], vectors).real.tolist())
        res = linprog(
            np.r_[np.zeros(num), -1], A_ub=np.c_[-np.array(constraints), np.ones(len(constraints))],
            b_ub=constants, bounds=[(0, 1)] * num + [(None, None)], method="highs",
        )
        if not res.success:
            raise RuntimeError(res.message)
        coefficients = res.x[:-1]
        if res.x[-1] < negative_stop or res.x[-1] - eigenvalues[:, 0].min() < 1e-7:
            break
    weights = -res.ineqlin.marginals
    return res.x[-1], coefficients, [
        (t.triples[j // 3].tolist(), int(t.labels[j]), v, float(weight))
        for (j, v), weight in zip(data, weights) if weight > 1e-12
    ]


def write_proposal(path, quaternions, coefficients):
    rays = np.concatenate([np.eye(3), *map(rotation, quaternions)])
    t = Transport(rays)
    root_matrices = []
    pure = projectors(polar(t.rays).reshape(-1, 3)).reshape(-1, 3, 3, 3).real
    conditioned = t.correct(pure).real.reshape(-1, 3, 3)
    noise = t.correct(np.broadcast_to(I / 3, pure.shape)).real.reshape(-1, 3, 3)
    baseline = conditioned - noise
    uniform = []
    for eta in np.linspace(0, 1, 201):
        eig, vectors = np.linalg.eigh(noise + eta * baseline)
        j = eig[:, 0].argmin()
        uniform.append((j, vectors[j, :, 0]))
    intercepts = np.array([v @ noise[j] @ v for j, v in uniform])
    slopes = np.array([v @ baseline[j] @ v for j, v in uniform])
    limit = linprog(
        [0, -1], A_ub=np.c_[-slopes, np.ones(len(uniform))], b_ub=intercepts,
        bounds=[(0, 1), (None, None)], method="highs",
    )
    weights = -limit.ineqlin.marginals
    uniform = [
        (t.triples[j // 3].tolist(), int(t.labels[j]), v, round(weight * 10**8))
        for (j, v), weight in zip(uniform, weights) if weight > 1e-12
    ]

    for X in t.rays.real:
        eig, vectors = np.linalg.eigh(X @ X.T)
        root = (vectors * np.sqrt(eig)) @ vectors.T
        root_matrices.append(np.rint(root[np.triu_indices(3)] * 10**12).astype(int).tolist())
    proposal = dict(
        quaternions=quaternions,
        root_matrices=root_matrices,
        polar_coefficients=np.rint(coefficients * 10**8).astype(int).tolist(),
        uniform_tests=[
            (triple, label, np.rint(vector * 10**5).astype(int).tolist(), weight)
            for triple, label, vector, weight in uniform
        ],
    )
    from verify_explicit import uniform_mixture

    uniform_mixture(proposal)
    Path(path).write_text(json.dumps(proposal, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output")
    parser.add_argument("quaternions", type=int, nargs="*")
    args = parser.parse_args()
    quaternions = (args.quaternions[:4], args.quaternions[4:]) if args.quaternions else QUATERNIONS
    bound, coefficients, conditions = run(quaternions)
    print(f"Numerical outer bound {bound:.10g}, {len(conditions)} dual terms")
    if args.output:
        write_proposal(args.output, quaternions, coefficients)
