"""Floating-point visibility search and dual/primal proposals for certification."""
import argparse
import gzip
import json
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.linalg import schur
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

TRIPLES = np.array(list(combinations(range(9), 3)))
PAIRS = np.array(list(combinations(range(9), 2)))
OFFDIAGONAL = np.array(list(combinations(range(3), 2)))
OMEGA = np.exp(2j * np.pi / 3)
ROOT = Path(__file__).resolve().parent


def outer(rays):
    return rays[..., :, None] * rays[..., None, :].conj()


def coords(matrices):
    off = matrices[..., OFFDIAGONAL[:, 0], OFFDIAGONAL[:, 1]]
    return np.concatenate((matrices.diagonal(axis1=-2, axis2=-1).real,
                           np.sqrt(2) * off.real, np.sqrt(2) * off.imag), axis=-1)


def hermitian(vectors):
    matrices = np.zeros((*vectors.shape[:-1], 3, 3), complex)
    matrices[..., np.arange(3), np.arange(3)] = vectors[..., :3]
    upper = (vectors[..., 3:6] + 1j * vectors[..., 6:9]) / np.sqrt(2)
    matrices[..., OFFDIAGONAL[:, 0], OFFDIAGONAL[:, 1]] = upper
    matrices[..., OFFDIAGONAL[:, 1], OFFDIAGONAL[:, 0]] = upper.conj()
    return matrices


def clock_bases(matrices):
    contrast = (matrices[TRIPLES]
                * np.array([1, OMEGA**2, OMEGA])[None, :, None, None]).sum(axis=1)
    left, singular, right = np.linalg.svd(contrast)
    unitary = left @ right
    eigenvalues, bases = np.linalg.eig(unitary)
    diffs = np.abs(eigenvalues[:, :, None] - eigenvalues[:, None, :])
    gaps = np.min(diffs[:, OFFDIAGONAL[:, 0], OFFDIAGONAL[:, 1]], axis=1)
    for index in np.flatnonzero(gaps < 1e-5):
        bases[index] = schur(unitary[index], output="complex")[1]
    return bases, singular[:, -1], gaps


def mapping(number, dim):
    ids = np.arange(number * 27).reshape(number, 3, 9)
    marginal_rows = np.broadcast_to(np.arange(2 * number).reshape(number, 2, 1),
                                    (number, 2, 9)).ravel()
    normalization_row = np.full(9 * number, 2 * number)
    effect_rows = np.broadcast_to(
        2 * number + 1 + np.arange(8 * dim).reshape(1, 1, 8, dim),
        (number, 3, 8, dim)).ravel()
    effect_cols = np.broadcast_to(ids[:, :, :8, None], (number, 3, 8, dim)).ravel()
    effect_indices = np.arange(2 * number + 1, 2 * number + 1 + 8 * dim)
    rows = np.r_[marginal_rows, marginal_rows, normalization_row, effect_rows, effect_indices]
    cols = np.r_[ids[:, 1:].ravel(), np.repeat(ids[:, :1], 2, axis=1).ravel(),
                 ids[:, 0].ravel(), effect_cols, np.full(8 * dim, number * 27)]
    values = np.r_[np.ones(18 * number), -np.ones(18 * number), np.ones(9 * number)]
    return rows, cols, values


MAPPING_CACHE = {(n, d): mapping(n, d) for n in (84, 120, 168, 204) for d in (6, 7, 8, 9)}


def lp(projectors, bases):
    bases = np.asarray(bases)
    number = len(bases)
    data = coords(outer(bases.swapaxes(-1, -2)))
    direction = coords(projectors[:8] / 3 - np.eye(3) / 9)
    uniform = coords(np.eye(3) / 9)
    scale = np.maximum(np.max(np.abs(data), axis=(0, 1)), np.max(np.abs(direction), axis=0))
    active = scale > 2e-11
    d = int(active.sum())
    scale = scale[active]
    values = np.broadcast_to(data[:, :, None, active], (number, 3, 8, d)) / scale
    rows, cols, fixed = MAPPING_CACHE[number, d]
    matrix_data = np.r_[fixed, values.ravel(), -(direction[:, active] / scale).ravel()]
    matrix = coo_matrix((matrix_data, (rows, cols)),
                        shape=(2 * number + 1 + 8 * d, number * 27 + 1)).tocsc()
    rhs = np.r_[np.zeros(2 * number), 1, np.tile(uniform[active] / scale, 8)]
    objective = np.r_[np.zeros(number * 27), -1]
    solution = linprog(objective, A_eq=matrix, b_eq=rhs,
                       bounds=(0, None), method="highs",
                       options={"primal_feasibility_tolerance": 1e-8,
                                "dual_feasibility_tolerance": 1e-8})
    if not solution.success:
        raise RuntimeError(solution.message)
    normal = np.zeros((9, 9))
    normal[:8, active] = solution.eqlin.marginals[-8 * d:].reshape(8, d) / scale
    return solution.x[-1], hermitian(normal), solution.x[:-1].reshape(number, 3, 9)


def dual_value(projectors, bases, cost):
    scores = np.einsum("bkl,ikm,bml->bli", bases.conj(), cost, bases).real
    support = scores.max(axis=2).sum(axis=1)
    origin = cost.trace(axis1=1, axis2=2).real.sum() / 9
    slope = np.einsum("ijk,ikj->", cost, projectors / 3 - np.eye(3) / 9).real
    return (support.max() - origin) / slope, origin, slope


def random_array(rng, shape, real):
    value = rng.normal(size=shape)
    return value if real else value + 1j * rng.normal(size=shape)


def alternate(rays, limit):
    rays = np.array(rays, copy=True)
    for _ in range(limit):
        rays /= np.linalg.norm(rays, axis=1)[:, None]
        gram = rays.conj().T @ rays
        if np.max(np.abs(gram - 3 * np.eye(3))) < 4e-13:
            return rays
        values, vectors = np.linalg.eigh(gram)
        rays = (rays @ (vectors * np.sqrt(3 / values))) @ vectors.conj().T
    return None


def project(rays, limit=200):
    result = alternate(rays, limit)
    if result is not None:
        return result
    # Newton correction within the manifold of unit rays. Traceless
    # Hermitian generators remove the scalar nullspace of the derivative.
    real = not np.iscomplexobj(rays)
    units = np.eye(9)
    units[0] -= units[2]
    units[1] -= units[2]
    generators = hermitian(units[[0, 1, *range(3, 6 if real else 9)]])
    if real:
        generators = generators.real
    rays = rays / np.linalg.norm(rays, axis=1)[:, None]
    dim = 6 if real else 9
    for _ in range(40):
        residual = coords((rays.conj().T @ rays - 3 * np.eye(3)).T)[:dim]
        error = np.linalg.norm(residual)
        if error < 4e-13:
            return rays
        motions = np.einsum("nj,kij->kni", rays, generators)
        expectations = np.einsum("ni,kni->kn", rays.conj(), motions).real
        motions -= expectations[:, :, None] * rays[None]
        derivative = np.einsum("kni,nj->kij", motions, rays.conj())
        derivative += derivative.conj().swapaxes(-1, -2)
        jacobian = coords(derivative)[:, :dim].T
        coefficients = np.linalg.lstsq(jacobian, -residual, rcond=1e-13)[0]
        step = coefficients @ motions.reshape(len(coefficients), -1)
        step = step.reshape(9, 3)
        for t in 0.5 ** np.arange(16):
            candidate = rays + t * step
            candidate /= np.linalg.norm(candidate, axis=1)[:, None]
            if np.linalg.norm(coords((candidate.conj().T @ candidate -
                                      3 * np.eye(3)).T)[:dim]) < error:
                rays = candidate
                break
        else:
            return None
    return None


def hesse(theta):
    base = np.array([0, 1, -np.exp(1j * theta)]) / np.sqrt(2)
    return np.array([np.roll(base * [1, 1, OMEGA**k], j)
                     for j in range(3) for k in range(3)])


def pair_mix(rays, indices, t):
    """Act by a norm-and-frame-preserving two-ray unitary."""
    a, b = indices
    x, y = rays[[a, b]]
    z = np.vdot(x, y)
    scale = 1 + np.abs(z * t)**2
    cosine = (1 - np.abs(z * t)**2) / scale
    sine = 2j * t / scale
    rays[a] = cosine * x + sine * z.conjugate() * y
    rays[b] = sine * z * x + cosine * y


def combine(rng, k):
    rays = hesse(rng.uniform(0, 2 * np.pi / 9))
    for _ in range(k):
        pair_mix(rays, rng.choice(9, size=2, replace=False), rng.normal())
    return rays


def planar(rng, real):
    if real:
        return np.array([np.roll([0., np.cos(t), np.sin(t)], j)
                         for j in range(3)
                         for t in rng.uniform(0, 2 * np.pi / 3) + np.arange(3) * np.pi / 3])
    return hesse(rng.uniform(0, 2 * np.pi / 9))


def icosahedron():
    phi = (1 + np.sqrt(5)) / 2
    six = np.array([np.roll([0., 1., sign * phi], j)
                    for j in range(3) for sign in (-1, 1)])
    six /= np.sqrt(1 + phi**2)
    return np.vstack((six, np.eye(3)))


def reducible(rng, real):
    axis = np.tile([1., 0, 0], (3, 1))
    if real:
        angles = np.arange(6) * np.pi / 6 + rng.uniform(0, 2 * np.pi / 6)
        plane = np.column_stack((np.zeros(6), np.cos(angles), np.sin(angles)))
    else:
        f = rng.uniform(.12, .88, 2)
        phase = rng.uniform(0, 2 * np.pi, 2)
        base = np.r_[f[0], 1-f[0], f[1], 1-f[1], .5, .5]
        complex_phase = np.exp(1j * np.r_[phase[0], phase[0] + np.pi, phase[1],
                                        phase[1] + np.pi, 0, np.pi])
        plane = np.column_stack((np.zeros(6), np.sqrt(base),
                                 complex_phase * np.sqrt(1 - base)))
    return np.vstack((axis, plane))


def perturb(rays, rng, size, real):
    noise = random_array(rng, rays.shape, real)
    # Remove first-order projective radial and phase directions from each row.
    noise -= np.sum(rays.conj() * noise, axis=1)[:, None] * rays
    # An orthogonal projection to the common tangent of the row norms and the frame operator.
    for _ in range(10):
        gram = rays.conj().T @ noise
        noise -= rays @ (gram + gram.conj().T) / 6
        noise -= np.sum(rays.conj() * noise, axis=1)[:, None] * rays
    result = project(rays + size * noise)
    if result is None:
        result = alternate(rays + size * noise, limit=5000)
    return result


def complex_data(values):
    return np.stack((values.real, values.imag), axis=-1).tolist()


def proposal(rays, make_witness=False, record_dual=False):
    projectors = outer(rays)
    bases, singular, gaps = clock_bases(projectors)
    pair = np.linalg.eigh(projectors[PAIRS[:, 0]] - projectors[PAIRS[:, 1]])[1]
    value, cost, weights = lp(projectors, bases)
    pair_value, _, _ = lp(projectors, np.concatenate((bases, pair)))
    upper, origin, slope = dual_value(projectors, bases, cost)
    if abs(upper - value) > 1e-6:
        raise RuntimeError(f"LP and explicit dual disagree: {value}, {upper}")
    overlaps = np.abs(rays @ rays.conj().T)
    triple_worst = np.max(np.stack((overlaps[TRIPLES[:, 0], TRIPLES[:, 1]],
                                  overlaps[TRIPLES[:, 0], TRIPLES[:, 2]],
                                  overlaps[TRIPLES[:, 1], TRIPLES[:, 2]])), axis=0)
    result = dict(clock=value, pair=pair_value, upper=upper, origin=origin, slope=slope,
                  min_singular=float(singular.min()), min_gap=float(gaps.min()),
                  min_triple_max=float(triple_worst.min()),
                  max_pair=float(np.max(overlaps[PAIRS[:, 0], PAIRS[:, 1]])),
                  frame_residual=float(np.max(np.abs(rays.conj().T @ rays - 3 * np.eye(3)))))
    if record_dual or make_witness:
        result["rays"] = complex_data(rays)
        result["dual_cost"] = complex_data(cost)
    if make_witness:
        centered = -cost + cost.trace(axis1=1, axis2=2)[:, None, None] * np.eye(3) / 3
        cost_bases, _, _ = clock_bases(centered)
        result["cost_pair_dual"] = dual_value(projectors, pair, cost)[0]
        result["cost_clock_dual"] = dual_value(projectors, cost_bases, cost)[0]
        result["with_cost_clock"] = lp(projectors, np.concatenate((bases, cost_bases)))[0]
        result["with_both"] = lp(projectors, np.concatenate((bases, pair, cost_bases)))[0]
        result["primal"] = [dict(triple=TRIPLES[k].tolist(),
                                 basis=complex_data(bases[k]),
                                 weights=weights[k].tolist())
                            for k in np.flatnonzero(weights.sum(axis=(1, 2)) > 1e-10)]
    return result


def cyclic_orbits(rng, strength):
    probabilities = np.exp(strength * rng.normal(size=(3, 3)))
    for _ in range(50):
        probabilities /= probabilities.sum(axis=0)
        probabilities /= probabilities.sum(axis=1)[:, None]
    phases = np.exp(2j * np.pi * rng.random((3, 3)))
    seeds = np.sqrt(probabilities) * phases
    return project(np.array([seed * OMEGA**(j * np.arange(3))
                             for seed in seeds for j in range(3)]))


def harmonic_frames():
    root = np.exp(2j * np.pi / 9)
    for i, j in combinations(range(1, 9), 2):
        yield np.array([root**(k * np.array([0, i, j])) for k in range(9)]) / np.sqrt(3)


def singular_candidates(rng, rounds):
    for k in range(rounds):
        t = [1/100, 1/300, 1/1000, 1/3000, 1/10000][k % 5]
        pairs = rng.permutation(9)
        for real_neighborhood in (False, True):
            if real_neighborhood:
                seed = icosahedron().astype(complex)
                rays = perturb(seed, rng, t, False)
                yield "near-icosahedral-rank-singularity", k, rays
                continue
            rays = hesse(0)
            for a, b in zip(pairs[::2], pairs[1::2]):
                pair_mix(rays, (a, b), t * rng.choice([-1, 1]) * rng.integers(1, 10))
            yield "near-Hesse-rank-singularity", k, rays


def clustered_candidates(rng, rounds):
    for k in range(rounds):
        real = k % 2 == 0
        tag = "real" if real else "complex"
        f = 1 + k % 3
        centers = random_array(rng, (9 - f, 3), real)
        rays = np.vstack((centers, centers[:f]))
        size = 10 ** (-4 + 3 * ((k // 3) % 17) / 16)
        ray_norms = np.linalg.norm(rays, axis=1)
        rays /= ray_norms[:, None]
        rays += size * random_array(rng, rays.shape, real)
        yield f"irregular-clustered-{tag}", k, project(rays)


def partitions(rng, rounds):
    choices = ((3, 2, 2, 2), (3, 2, 2, 1, 1), (3, 2, 1, 1, 1, 1),
               (2, 2, 2, 1, 1, 1), (2, 2, 2, 2, 1))
    for k in range(rounds):
        real = (k // len(choices)) % 5 == 0
        structure = choices[k % len(choices)]
        tag = "_".join(map(str, structure))
        centers = random_array(rng, (len(structure), 3), real)
        if structure == (3, 2, 2, 2):
            angles = np.arange(3) * np.pi/3 + rng.uniform(0, np.pi/3)
            centers = np.vstack(([1, 0, 0], np.column_stack((
                np.zeros(3), np.cos(angles), np.sin(angles)))))
            if not real:
                centers = centers.astype(complex)
        rays = np.repeat(centers / np.linalg.norm(centers, axis=1)[:, None],
                         structure, axis=0)
        spread = 10 ** (-3.2 + 2 * ((k // len(choices)) % 13) / 12)
        rays += spread * random_array(rng, rays.shape, real)
        yield f"partition-{tag}-{'real' if real else 'complex'}", k, project(rays)


def reducible_partitions(rng, rounds):
    for k in range(rounds):
        c = .49 * ((k * 17) % 53) / 52 + .005
        azimuth = np.pi * ((k * 19) % 47) / 46
        bias = np.array([c, c, -2*c, -2*c])
        angles = np.array([0, np.pi, azimuth, azimuth + np.pi])
        plane = np.column_stack((np.zeros(4), np.sqrt((1+bias)/2),
                                np.exp(1j*angles)*np.sqrt((1-bias)/2)))
        centers = np.vstack(([1, 0, 0], plane))
        rays = np.repeat(centers, [3, 2, 2, 1, 1], axis=0)
        spread = 10 ** (-3.0 + 1.7 * ((k * 37) % 32) / 31)
        noise = random_array(rng, rays.shape, False)
        yield "structured-reducible-clusters", k, project(rays + spread * noise)


def candidates(rng, rounds):
    for k, theta in enumerate(np.linspace(0, 2 * np.pi / 9, 25)):
        yield "phased-SIC", k, hesse(theta)
    for k, rays in enumerate(harmonic_frames()):
        yield "cyclic-harmonic", k, rays
    for k in range(rounds):
        yield "cyclic-orbits", k, cyclic_orbits(rng, (k % 20) / 9)
        real = k % 2 == 0
        tag = "real" if real else "complex"
        yield f"projected-{tag}", k, project(random_array(rng, (9, 3), real))
        yield "pair-deformed-SIC", k, combine(rng, 1 + k % 15)
        family = k % 4
        real = (k // 4) % 2 == 0
        tag = "real" if real else "complex"
        size = 10 ** (-4 + 3.7 * ((k // 4) % 20) / 19)
        if family == 0:
            seed = planar(rng, True)
            label = "three-plane"
        elif family == 1:
            seed = icosahedron()
            label = "icosahedral-subset"
        elif family == 2:
            seed = reducible(rng, real)
            label = "near-reducible"
        else:
            seed = np.vstack([np.linalg.qr(np.eye(3) + size * random_array(rng, (3, 3), real))[0]
                              for _ in range(3)])
            label = "clustered"
        yield f"{label}-{tag}", k, perturb(seed.astype(float if real else complex),
                                          rng, size, real)


def write_best(prefix, name, offset, rays):
    result = proposal(rays, make_witness=True)
    result.update(family=name, sample=offset)
    with (ROOT / f"{prefix}.json").open("w") as file:
        json.dump(result, file, separators=(",", ":"))
        file.write("\n")
    return result


def search(args):
    rng = np.random.default_rng(args.seed)
    leaders = {}
    best = np.inf
    prefix = args.prefix
    with ((ROOT / f"{prefix}-landscape.jsonl").open("w", buffering=1) as file,
          gzip.open(ROOT / f"{prefix}-rays-and-duals.jsonl.gz", "wt") as duals):
        def evaluate(name, index, rays, kind="panel"):
            nonlocal best
            if rays is None:
                file.write(json.dumps(dict(kind=kind, family=name, sample=index,
                                           error="projection did not converge")) + "\n")
                return np.inf
            stats = proposal(rays, record_dual=True)
            metadata = dict(kind=kind, family=name, sample=index)
            record = {key: stats.pop(key) for key in ("rays", "dual_cost")}
            duals.write(json.dumps(metadata | record, separators=(",", ":")) + "\n")
            stats.update(metadata)
            file.write(json.dumps(stats) + "\n")
            value = stats["clock"]
            if (name.startswith("near-Hesse") and
                1e-9 < stats["min_singular"] < 1e-3 and
                value < leaders.get("near-Hesse-full-rank", (np.inf, None))[0]):
                leaders["near-Hesse-full-rank"] = (value, rays.copy())
                write_best(f"{prefix}-near-Hesse-full-rank", name, index, rays)
            if value < leaders.get(name, (np.inf, None))[0]:
                leaders[name] = (value, rays.copy())
                if value < best - 1e-10:
                    best = value
                    result = write_best(f"{prefix}-best", name, index, rays)
                    print(f"{name} {index}: clock={value:.12f} pair={result['pair']:.12f}"
                          f" cost={result['with_cost_clock']:.12f}", flush=True)
            return value

        families = {"singular": singular_candidates, "clusters": clustered_candidates,
                    "full": candidates, "partitions": partitions,
                    "reducible": reducible_partitions}
        family = families[args.panel]
        for name, index, rays in family(rng, args.rounds):
            evaluate(name, index, rays)
        seeds = sorted(leaders.items(), key=lambda entry: entry[1][0])
        for name, (_, seed) in seeds:
            if name != "near-Hesse-full-rank":
                write_best(f"{prefix}-{name}", name, -1, seed)
        for name, (value, rays) in seeds[:args.refine_families]:
            for index in range(args.refine):
                real = name.endswith("-real")
                step = 10 ** (-3 + 2.6 * ((index * 17) % 37) / 36)
                trial = perturb(rays.real if real else rays.astype(complex), rng, step, real)
                score = evaluate(name, index, trial, kind="refine")
                if score < value - 1e-12:
                    rays, value = trial, score
                    write_best(f"{prefix}-{name}", name, index, rays)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--panel", choices=("full", "singular", "clusters", "partitions", "reducible"), default="full")
    parser.add_argument("--seed", type=int, default=841693)
    parser.add_argument("--rounds", type=int, default=100)
    parser.add_argument("--refine", type=int, default=100)
    parser.add_argument("--refine-families", type=int, default=6)
    parser.add_argument("--prefix", default="adversarial")
    search(parser.parse_args())
