"""Floating-point diagnostics for the fixed-marginal transport constructions."""
import argparse
import itertools
import json
from pathlib import Path

import numpy as np

TRIPLES = np.array(list(itertools.combinations(range(9), 3)))
TRIPLE_INDEX = {tuple(triple): i for i, triple in enumerate(TRIPLES)}
PARTITIONS = []
for i, triple in enumerate(TRIPLES):
    if triple[0] != 0:
        continue
    remaining = sorted(set(range(9)) - set(triple))
    for tail in itertools.combinations(remaining[1:], 2):
        second = (remaining[0], *tail)
        third = tuple(i for i in remaining if i not in second)
        PARTITIONS.append((i, TRIPLE_INDEX[second], TRIPLE_INDEX[third]))
PARTITIONS = np.array(PARTITIONS)
LABELINGS = np.array(list(itertools.permutations(range(3))))
I = np.eye(3)
OMEGA = np.exp(2j * np.pi / 3)
V = 0.75


def projectors(rays):
    rays = np.asarray(rays, dtype=complex)
    rays = rays / np.linalg.norm(rays, axis=1, keepdims=True)
    return np.einsum("ni,nj->nij", rays, rays.conj())


def plane_frame(bases):
    rows = []
    for a, b in bases:
        rows.extend(((a, b, 0), (-b, a, 0)))
    return np.array([*rows, *[(0, 0, 1)] * 3])


def hesse(phase=0):
    rows = np.array([[0, 1, -OMEGA**k * np.exp(1j * phase)] for k in range(3)])
    return np.concatenate([np.roll(rows, k, axis=1) for k in range(3)])


def decode_frame(record):
    rays = np.array(record["rays"], dtype=float)
    return rays[..., 0] + 1j * rays[..., 1] if rays.ndim == 3 else rays


def read_frame(path):
    path = Path(path)
    if path.suffix == ".npy":
        return np.load(path)
    import gzip

    raw = gzip.decompress(path.read_bytes()) if path.suffix == ".gz" else path.read_bytes()
    return decode_frame(json.loads(raw))


def fixtures():
    archive = Path(__file__).resolve().parents[2]
    yield "Hesse", hesse()
    yield "deformed-Hesse", hesse(0.17)
    yield "three-axis-collisions", plane_frame([(1, 0)] * 3)
    yield "exact-reducible-2211", plane_frame([(1, 0)] * 2 + [(3, 4)])
    yield "exact-reducible-trine", plane_frame([(1, 0), (1, np.sqrt(3)), (1, -np.sqrt(3))])
    yield "archived-0.77128", read_frame(archive / "qutrit-pair-library/joined-0.json")
    yield "archived-0.7627", read_frame(
        archive / "qutrit-clock-84-test/reducible-limit/coupled-frame.json"
    )
    yield "archived-0.76456", read_frame(
        archive / "qutrit-clock-84-test/reducible-limit/record_frame.npy"
    )
    for seed in range(5):
        rng = np.random.default_rng(seed + 1)
        bases = [
            np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))[0].T
            for _ in range(3)
        ]
        yield f"union-of-bases-{seed + 1}", np.concatenate(bases)


def polar(matrix):
    left, _, right = np.linalg.svd(matrix)
    return left @ right


def clock_basis(P):
    contrast = np.einsum("k,kij->ij", [1, OMEGA**2, OMEGA], P)
    _, vectors = np.linalg.eig(polar(contrast))
    vectors, _ = np.linalg.qr(vectors)
    trial_overlaps = np.einsum("dk,ide,ek->ik", vectors.conj(), P, vectors).real
    assignment = max(
        LABELINGS, key=lambda order: (
            min(trial_overlaps[np.arange(3), order]),
            sum(trial_overlaps[np.arange(3), order]),
        )
    )
    return projectors(vectors[:, assignment].T)


def whitened_seed(P, noise=0.15, tolerance=1e-12):
    # Alternating trace normalization and positive congruence normalization.
    # Finite-iterate errors are numerical diagnostics only.
    Q = (1 - noise) * P + noise * I / 3
    for _ in range(2000):
        Q = Q / np.trace(Q, axis1=1, axis2=2)[:, None, None]
        eig, vectors = np.linalg.eigh(Q.sum(axis=0))
        inverse_sqrt = (vectors / np.sqrt(eig)) @ vectors.conj().T
        Q = inverse_sqrt @ Q @ inverse_sqrt
        if np.max(abs(np.trace(Q, axis1=1, axis2=2) - 1)) < tolerance:
            return Q
    raise RuntimeError("full-rank seed normalization failed to converge")


class Transport:
    def __init__(self, rays):
        rays = np.asarray(rays, dtype=complex)
        rays = rays / np.linalg.norm(rays, axis=1, keepdims=True)
        self.P = projectors(rays)
        self.tightness = np.max(abs(self.P.sum(axis=0) - 3 * I))
        determinants = abs(np.linalg.det(rays[TRIPLES])) ** 2
        determinants[determinants < 1e-26] = 0
        weights = np.prod(determinants[PARTITIONS], axis=1)
        weights /= weights.sum()
        masses = np.zeros(len(TRIPLES))
        np.add.at(masses, PARTITIONS.ravel(), np.repeat(weights, 3))
        self.m = masses[masses > 0]
        self.triples = TRIPLES[masses > 0]
        self.rays = rays[self.triples]
        self.labels = self.triples.ravel()
        self.masses = np.repeat(self.m, 3)
        B = np.eye(9)[self.triples]
        self.L = np.eye(9) - (B.sum(axis=1).T * self.m) @ B.sum(axis=1) / 3
        self.inverse = np.linalg.pinv(self.L, hermitian=True)
        self.target = V * self.P + (1 - V) * I / 3

    def marginal(self, Q):
        result = np.zeros((9, 3, 3), complex)
        np.add.at(result, self.labels, self.masses[:, None, None] * Q.reshape(-1, 3, 3))
        return result

    def correct(self, Q, target=None):
        if target is None:
            target = self.target
        Y = np.einsum("ij,jkl->ikl", self.inverse, self.marginal(Q) - target)
        Y = Y[self.triples]
        return Q - (Y - Y.mean(axis=1, keepdims=True))

    def baselines(self):
        P = self.P[self.triples]
        Q_polar = projectors(polar(self.rays).reshape(-1, 3)).reshape(P.shape)
        Q_clock = np.array([clock_basis(triple) for triple in P])

        # Normalize an explicit nonconstant positive diagonal rescaling.
        local_overlap = abs(self.rays @ self.rays.conj().transpose(0, 2, 1)) ** 2
        scale = 1 / np.sqrt(local_overlap.sum(axis=2))
        # Rows hold ray vectors, so ordinary row normalization would undo
        # the rescaling. Use column normalization via the polar directly.
        Q_scaled = projectors(
            polar(self.rays * scale[:, :, None]).reshape(-1, 3)
        ).reshape(P.shape)
        Q_sinkhorn = np.array([whitened_seed(triple) for triple in P])
        Q_isotropic = np.broadcast_to(I / 3, P.shape)
        Q_affine = I / 3 + (P - P.mean(axis=1, keepdims=True)) / 2
        return {
            "polar": Q_polar,
            "clock": Q_clock,
            "scaled-polar": Q_scaled,
            "sinkhorn": Q_sinkhorn,
            "isotropic": Q_isotropic,
            "affine": Q_affine,
        }


def min_eigenvalue(Q):
    return float(np.linalg.eigvalsh(Q).min())


def visibility_sdp(transport, polar_baseline):
    import cvxpy as cp

    size = len(transport.labels)
    # Fourier-style Hermitian coordinate compression is unnecessary here.
    # cp's symmetric cone interface handles each complex 3x3 matrix directly.
    Q = [
        cp.Variable((3, 3), hermitian=True)
        if np.max(abs(transport.P.imag)) > 1e-14
        else cp.Variable((3, 3), symmetric=True)
        for _ in range(size)
    ]
    visibility = cp.Variable()
    constraints = [A >> 0 for A in Q]
    constraints += [cp.trace(A) == 1 for A in Q]
    constraints += [sum(Q[i : i + 3]) == I for i in range(0, size, 3)]
    constraints += [
        sum(transport.masses[j] * Q[j] for j in np.flatnonzero(transport.labels == i))
        == visibility * transport.P[i] + (1 - visibility) * I / 3
        for i in range(8)
    ]
    problem = cp.Problem(cp.Maximize(visibility), constraints)
    problem.solve(solver="CLARABEL")
    if visibility.value is None:
        return {"status": problem.status}

    Q_max = np.array([A.value for A in Q]).reshape(polar_baseline.shape)
    Q_at_target = I / 3 + V / visibility.value * (Q_max - I / 3)
    transported = transport.correct(polar_baseline)
    kernel = Q_at_target - transported
    failing = np.unravel_index(np.linalg.eigvalsh(transported).argmin(), transport.triples.shape + (3,))
    triple_index, label_index, _ = failing
    values, array = np.linalg.eigh(transported[triple_index, label_index])
    vector = array[:, 0]
    return {
        "status": problem.status,
        "max_visibility": float(visibility.value),
        "optimal_min_eigenvalue": min_eigenvalue(Q_max),
        "diluted_min_eigenvalue": min_eigenvalue(Q_at_target),
        "kernel_frobenius": float(np.linalg.norm(kernel)),
        "kernel_marginal_error": float(abs(transport.marginal(kernel)).max()),
        "worst_polar_triple": transport.triples[triple_index].tolist(),
        "worst_polar_label": int(transport.triples[triple_index, label_index]),
        "worst_polar_expectation": float(values[0]),
        "diluted_sdp_same_expectation": float(
            (vector.conj() @ Q_at_target[triple_index, label_index] @ vector).real
        ),
    }


def variable_mix_sdp(transport, polar_baseline):
    """Optimize every triple's polar coefficient and the common PSD slack."""
    import cvxpy as cp

    direction = polar_baseline - I / 3
    num = len(direction)
    base = transport.correct(np.broadcast_to(I / 3, polar_baseline.shape))
    columns = np.zeros((*base.shape, num), dtype=complex)
    for j in range(num):
        this = np.zeros_like(direction)
        this[j] = direction[j]
        columns[..., j] = transport.correct(this, target=np.zeros_like(transport.target))
    coefficients = cp.Variable(num)
    slack = cp.Variable()
    constraints = [coefficients >= 0, coefficients <= 1]
    for j, r in np.ndindex(num, 3):
        value = cp.reshape(columns[j, r].reshape(9, num) @ coefficients, (3, 3), order="C")
        constraints.append(base[j, r] + value - slack * I >> 0)
    problem = cp.Problem(cp.Maximize(slack), constraints)
    problem.solve(solver="CLARABEL")
    return {"status": problem.status, "slack": float(slack.value)}


def run_fixture(name, rays, *, sdp=False, variable_mix=False):
    transport = Transport(rays)
    base = transport.baselines()
    results = {}
    for ansatz, Q in base.items():
        corrected = transport.correct(Q)
        if (
            np.max(abs(corrected.sum(axis=1) - I)) > 1e-9
            or np.max(abs(np.trace(corrected, axis1=2, axis2=3) - 1)) > 1e-9
            or abs(transport.marginal(corrected) - transport.target).max() > 1e-9
        ):
            raise RuntimeError(f"transport equality residual too large on {name}/{ansatz}")
        results[ansatz] = min_eigenvalue(corrected)
    corrected = transport.correct(base["polar"])
    noise = transport.correct(base["isotropic"])
    mixes = [(min_eigenvalue((1 - eta) * corrected + eta * noise), eta)
             for eta in np.linspace(0, 1, 401)]
    results["best-grid-uniform-polar-mix"], results["grid-eta"] = max(mixes)
    if sdp:
        results["full-sdp"] = visibility_sdp(transport, base["polar"])
    if variable_mix:
        results["variable-polar-mix"] = variable_mix_sdp(transport, base["polar"])
    return {"fixture": name, "tightness_residual": transport.tightness,
            "supported_triples": len(transport.triples), "min_eigenvalues": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sdp", action="store_true")
    parser.add_argument("--variable-mix", action="store_true")
    parser.add_argument("--fixture", action="append", default=[])
    parser.add_argument("--lowest-search-row")
    parser.add_argument("extra", nargs="*")
    args = parser.parse_args()
    lowest = ()
    if args.lowest_search_row:
        records = [json.loads(line) for line in Path(args.lowest_search_row).read_text().splitlines()]
        row = min((row for row in records if row.get("v") is not None), key=lambda row: row["v"])
        lowest = [(f"worker-1-lowest-{row['name']}", decode_frame(row))]
    for name, rays in itertools.chain(fixtures(), lowest, ((path, read_frame(path)) for path in args.extra)):
        if args.fixture and name not in args.fixture:
            continue
        print(json.dumps(run_fixture(name, rays, sdp=args.sdp, variable_mix=args.variable_mix)),
              flush=True)


if __name__ == "__main__":
    main()
