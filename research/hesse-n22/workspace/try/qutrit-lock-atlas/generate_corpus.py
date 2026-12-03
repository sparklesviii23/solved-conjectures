"""Deterministic qutrit POVM corpus and quotient-Grassmann geodesics."""
import argparse
from collections import Counter
from dataclasses import dataclass
import gzip
from itertools import combinations
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
TRY = ROOT.parent
OMEGA = np.exp(2j * np.pi / 3)
SCALES = (0.001, 0.01, 0.05, 0.1, 0.2, 0.4)


@dataclass
class Frame:
    rays: np.ndarray
    weights: np.ndarray

    @property
    def rows(self):
        return self.rays * np.sqrt(self.weights[:, None])

    @property
    def effects(self):
        rows = self.rows
        return rows[:, :, None] * rows[:, None, :].conj()


def noise(rng, shape, real=False):
    z = rng.standard_normal(shape)
    return z if real else (z + 1j * rng.standard_normal(shape)) / np.sqrt(2)


def unit(rows):
    return rows / np.linalg.norm(rows, axis=1, keepdims=True)


def polar(rows):
    left, _, right = np.linalg.svd(rows, full_matrices=False)
    return left @ right


def from_rows(rows):
    return Frame(unit(rows), (abs(rows) ** 2).sum(axis=1))


def tight(rows):
    return from_rows(polar(rows))


def hermitian_basis():
    basis = [np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)]
    for j, k in combinations(range(3), 2):
        e = np.zeros((3, 3), complex)
        e[j, k] = 1 / np.sqrt(2)
        basis.extend([e + e.conj().T, 1j * (e - e.conj().T)])
    return np.array(basis)


HERM = hermitian_basis()


def balance_rows(rows, target):
    """Newton correction using the traceless Hermitian column-map chart."""
    rows = unit(rows)
    for _ in range(65):
        moment = rows.conj().T @ rows
        error = target**2 * moment - np.eye(3)
        residual = np.linalg.norm(error)
        if residual < 1.5e-12:
            return rows
        ex = np.einsum("ni,aij,nj->na", rows, HERM, rows.conj()).real
        derivative = np.einsum("aij,bji->ab", HERM, HERM @ moment + moment @ HERM).real
        jacobian = target**2 * (derivative - 2 * ex.T @ ex)
        rhs = np.einsum("aij,ji->a", HERM, error).real
        step = np.linalg.lstsq(jacobian, -rhs, rcond=1e-13)[0]
        length = np.linalg.norm(step)
        if length > 1:
            step /= length
        eigenvalues, V = np.linalg.eigh(np.einsum("a,aij->ij", step, HERM))
        for power in range(18):
            trial = unit(rows @ ((V * np.exp(eigenvalues / 2**power)) @ V.conj().T))
            if np.linalg.norm(target**2 * trial.conj().T @ trial - np.eye(3)) < residual:
                rows = trial
                break
        else:
            break
    raise ValueError("equal-weight projection did not converge")


def equal_frame(rows, iterations=220):
    """Alternate row normalization and polar projection to a tight frame."""
    n = len(rows)
    target = np.sqrt(3 / n)
    for _ in range(iterations):
        rows = polar(unit(rows) * target)
        if np.max(abs(np.linalg.norm(rows, axis=1) - target)) < 4e-13:
            return Frame(unit(rows), np.full(n, 3 / n))
    real = np.isrealobj(rows)
    rows = balance_rows(rows, target)
    if real:
        rows = rows.real
    return Frame(rows, np.full(n, 3 / n))


def weyl(fiducial):
    rays = np.array([
        np.roll(fiducial * OMEGA ** (q * np.arange(3)), p)
        for p in range(3) for q in range(3)
    ])
    return Frame(unit(rays), np.full(9, 1 / 3))


def hesse(t=0.0):
    return weyl(np.array([0, 1, -np.exp(1j * t)]))


def flagged_tetrahedron():
    fixture = TRY / "ququart-refutation-hunt/search/calibration/qutrit-flag-tetra.npz"
    with np.load(fixture) as data:
        effects = data["E"]
    eigenvalues, eigenvectors = np.linalg.eigh(effects)
    return Frame(eigenvectors[:, :, -1], eigenvalues[:, -1])


def split(frame, copies, fractions=None):
    if fractions is None:
        fractions = [np.full(k, 1 / k) for k in copies]
    return Frame(np.repeat(frame.rays, copies, axis=0),
                 np.concatenate([c * f for c, f in zip(frame.weights, fractions)]))


def decode(values, scale=1):
    values = np.asarray(values, dtype=float) / float(scale)
    return values[..., 0] + 1j * values[..., 1]


def read_json(path):
    loader = gzip.open if path.suffix == ".gz" else open
    with loader(path, "rt") as source:
        return json.load(source)


def two_pair_limit(source):
    raw = np.load(source)
    seven = (raw[:21] + 1j * raw[21:42]).reshape(7, 3)
    rays = seven[[0, 0, 1, 1, 2, 3, 4, 5, 6]]
    return equal_frame(rays)


def shared_tuple():
    flux = np.array([0.48, 0.35, 0.63])
    rows = np.zeros((9, 3), complex)
    for g in range(3):
        i, j = (g + 1) % 3, (g + 2) % 3
        rows[3*g:3*g+3, i] = np.sqrt(flux[i] / 3)
        rows[3*g:3*g+3, j] = np.sqrt((1 - flux[j]) / 3) * OMEGA ** np.arange(3)
    return from_rows(rows)


def archive_landmarks():
    nullstellensatz = "qutrit-three-quarters-nullstellensatz/"
    clock = "qutrit-clock-84-test/reducible-limit/"
    sources = [
        ("relabel_low_frame", nullstellensatz + "relabel_low_frame.npy"),
        ("0.74725 intended polar", nullstellensatz + "leakage_low_frame.npy"),
        ("0.7627 two-pair split t=3e-4", clock + "coupled_best_coupled_0.npy"),
        ("0.77128 joined pair-clock", "qutrit-pair-library/joined-certificate.json.gz"),
        ("0.7899 Gurvits alpha=1", "qutrit-partition-lemma/search/exact_weyl.json.gz"),
        ("0.6232 squared determinant", "qutrit-d2-global/counterexample.json.gz"),
        ("m=63/100 shared_tuple", "qutrit-moment-profile/moments/shared_tuple.py"),
        ("Flagged Tetrahedron", "ququart-refutation-hunt/search/calibration/qutrit-flag-tetra.npz"),
        ("0.7627 two-pair collision limit", clock + "coupled_best_coupled_0.npy"),
        ("0.76325 coupled finite split", clock + "coupled-frame.json"),
    ]
    for idx, (name, source) in enumerate(sources):
        path = TRY / source
        if idx < 2:
            rays = unit(np.load(path))
            projectors = rays[:, :, None] * rays[:, None, :].conj()
            matrix = projectors.reshape(len(rays), 9).T
            rhs = np.eye(3).reshape(9)
            weights = np.linalg.lstsq(
                np.vstack((matrix.real, matrix.imag)), np.r_[rhs.real, rhs.imag], rcond=None
            )[0]
            frame = Frame(rays, weights)
        elif idx == 2:
            frame = two_pair_limit(path)
            raw = np.load(path)
            directions = (raw[42:48] + 1j * raw[48:54]).reshape(2, 3)
            centers = frame.rays[[0, 2]]
            directions -= np.einsum("ni,ni->n", centers.conj(), directions)[:, None] * centers
            rays = frame.rays.copy()
            rays[:4] += 3e-4 * np.repeat(unit(directions), 2, axis=0) * np.array([1, -1, 1, -1])[:, None]
            frame = equal_frame(rays)
        elif idx in (3, 5):
            data = read_json(path)
            frame = Frame(unit(decode(data["rays"], data["rays_denom"])), np.full(9, 1 / 3))
        elif idx == 4:
            f = np.asarray(read_json(path)["fiducial"], float)
            frame = weyl(f[:, 0] + 1j * np.sqrt(3) * f[:, 1])
        elif idx == 6:
            frame = shared_tuple()
        elif idx == 7:
            frame = flagged_tetrahedron()
        elif idx == 8:
            frame = two_pair_limit(path)
        else:
            frame = Frame(unit(decode(read_json(path)["rays"])), np.full(9, 1 / 3))
        yield name, source, frame


def reducible(multiplicities, rng, equal):
    if equal:
        # Closed weighted polygon on the equator of the qubit Bloch sphere.
        # Every group is assigned one or more of the six equal cone weights.
        circle = {
            (2, 2, 1, 1): [0, np.pi, np.pi / 2, 3 * np.pi / 2],
            (2, 2, 2): [0, 2 * np.pi / 3, 4 * np.pi / 3],
            (2, 1, 1, 1, 1): [0, np.pi - np.pi / 3, np.pi + np.pi / 3,
                              np.pi - np.pi / 3 - 0.27, np.pi + np.pi / 3 + 0.27],
            (1, 1, 1, 1, 1, 1): np.arange(6) * np.pi / 3,
        }
        angles = circle[multiplicities]
        if multiplicities == (2, 1, 1, 1, 1):
            theta = 0.63
            phi = np.arccos(1 - np.cos(theta))
            angles = [0, np.pi - theta, np.pi + theta, np.pi - phi, np.pi + phi]
        q = np.column_stack((np.ones(len(multiplicities)), np.exp(1j * np.asarray(angles))))
        plane = np.c_[np.repeat(unit(q), multiplicities, axis=0) @ polar(noise(rng, (2, 2))), np.zeros(6)]
        return Frame(np.vstack((plane, np.tile([0, 0, 1], (3, 1)))), np.full(9, 1 / 3))
    q = polar(noise(rng, (len(multiplicities), 2)))
    frame = from_rows(np.vstack((np.c_[q, np.zeros(len(q))], [0, 0, 1])))
    return split(frame, (*multiplicities, 3),
                 [rng.dirichlet(np.full(k, 4.0)) for k in (*multiplicities, 3)])


def perturb(frame, rng, eps, equal=False):
    if eps == 0:
        return frame
    tangent = noise(rng, frame.rays.shape)
    tangent -= np.einsum("ni,ni->n", frame.rays.conj(), tangent)[:, None] * frame.rays
    rows = frame.rays + eps * tangent
    return equal_frame(rows) if equal else tight(rows * np.sqrt(frame.weights[:, None]))


def collision(frame, rng, eps, pairs, equal):
    while True:
        try:
            z = perturb(frame, rng, eps, equal)
        except ValueError:
            continue
        overlap = abs(np.sum(z.rays[0:2*pairs:2].conj() * z.rays[1:2*pairs:2], axis=1)) ** 2
        all_pairs = abs(z.rays @ z.rays.conj().T) ** 2
        if np.all((0.90 <= overlap) & (overlap <= 0.9999)) and np.count_nonzero(np.triu(all_pairs > 0.90, 1)) == pairs:
            return z, overlap


def random_equal(rng, n=9, real=False):
    while True:
        try:
            return equal_frame(noise(rng, (n, 3), real))
        except ValueError:
            continue


def validate(frame):
    if frame.rays.ndim != 2 or frame.rays.shape[1] != 3 or not 4 <= len(frame.rays) <= 10:
        raise ValueError("unsupported frame shape")
    if not np.all(np.isfinite(frame.rays)) or not np.all(np.isfinite(frame.weights)):
        raise ValueError("nonfinite frame")
    if frame.weights.min() <= 0 or frame.weights.max() > 1 + 2e-10:
        raise ValueError("invalid cone weights")
    if not np.allclose(np.linalg.norm(frame.rays, axis=1), 1, rtol=0, atol=2e-10):
        raise ValueError("non-unit ray")
    residual = np.linalg.norm(frame.effects.sum(axis=0) - np.eye(3))
    if residual > 2e-9:
        raise ValueError(f"non-Parseval frame, residual {residual:g}")
    return float(residual)


def corpus(rng):
    arch = list(archive_landmarks())
    h = hesse()
    yield 1, h, {"landmark": "Hesse SIC", "epsilon": 0.0}
    for eps in SCALES:
        for j in range(13):
            equal = j % 2 == 0
            yield 1, perturb(h, rng, eps, equal), {"epsilon": eps, "equal_weight": equal}
    for t in np.linspace(0, np.pi / 9, 30):
        yield 2, hesse(t), {"phase_t": float(t), "equal_weight": True}
    for name, source, frame in arch:
        for eps in (0, 0.0003, 0.001, 0.003, 0.01, 0.03):
            equal = np.ptp(frame.weights) < 1e-10
            yield 3, perturb(frame, rng, eps, equal), {
                "landmark": name, "archive": source, "epsilon": eps, "exact_landmark": eps == 0,
                "equal_weight": bool(equal),
            }
    for counts in ((2, 2, 1, 1), (2, 2, 2), (2, 1, 1, 1, 1), (1, 1, 1, 1, 1, 1)):
        for equal in (True, False):
            for eps in (0, 0.001, 0.005, 0.025, 0.075, 0.15, 0.25, 0.35):
                frame = reducible(counts, rng, equal)
                yield 4, perturb(frame, rng, eps, equal), {
                    "multiplicities": counts, "epsilon": eps, "equal_weight": equal,
                }
    for pairs in (2, 3):
        for equal in (True, False):
            for eps in np.geomspace(0.009, 0.14, 20):
                if pairs == 2:
                    center = arch[8][2]
                    if not equal:
                        center = tight(center.rows * rng.uniform(0.7, 1.3, (9, 1)))
                else:
                    basis = polar(noise(rng, (3, 3)))
                    frame = Frame(np.vstack((basis, (np.fft.fft(np.eye(3)) / np.sqrt(3)) @ basis)),
                                  np.repeat([2 / 3, 1 / 3], [3, 3]))
                    fractions = None if equal else [
                        rng.dirichlet([3, 3]) for _ in range(3)
                    ] + [np.ones(1)] * 3
                    center = split(frame, [2, 2, 2, 1, 1, 1], fractions)
                frame, x = collision(center, rng, float(eps), pairs, equal)
                yield 5, frame, {"collision_pairs": pairs, "overlaps": x.tolist(),
                                 "epsilon": float(eps), "equal_weight": equal}
    for equal in (True, False):
        for _ in range(30):
            frame = random_equal(rng, real=True) if equal else tight(noise(rng, (9, 3), True))
            yield 6, frame, {"equal_weight": equal, "jointly_real": True}
    for i in range(80):
        while True:
            width = rng.uniform(1.5, 4.5)
            scales = np.exp(rng.uniform(-width, width, size=(9, 1)))
            frame = tight(noise(rng, (9, 3)) * scales)
            if frame.weights.min() < 0.01 and frame.weights.max() > 0.9:
                break
        yield 7, frame, {"scale_log_range": width, "equal_weight": False, "skew_index": i}
    for _ in range(100):
        yield 8, random_equal(rng), {"equal_weight": True}
    for _ in range(100):
        yield 9, tight(noise(rng, (9, 3))), {"equal_weight": False}
    for n in (4, 5, 6, 7, 8, 10):
        for i in range(17):
            if i < 6:
                frame = random_equal(rng, n)
                kind = "equal"
            elif i < 14:
                frame = tight(noise(rng, (n, 3)))
                kind = "unequal"
            else:
                frame = tight(noise(rng, (n, 3), True))
                kind = "real"
            yield 10, frame, {"outcomes": n, "sampling": kind}


def grassmann(start, end, npts=25):
    """Shortest Grassmann path, horizontally lifted to a Parseval matrix.

    Endpoint gauge unitaries act on all rays simultaneously. Principal bases
    remove right gauge freedom. No rowwise interpolation or normalization is
    needed to establish tightness.
    """
    A, B = start.rows, end.rows
    U, cosines, Vh = np.linalg.svd(A.conj().T @ B)
    P = A @ U
    Q = B @ Vh.conj().T
    transverse = Q - P * cosines
    sines = np.linalg.norm(transverse, axis=0)
    theta = np.arctan2(sines, cosines)
    directions = np.divide(transverse, sines, out=np.zeros_like(transverse), where=sines > 3e-14)
    for t in np.linspace(0, 1, npts):
        rows = P * np.cos(t * theta) + directions * np.sin(t * theta)
        yield float(t), from_rows(rows @ U.conj().T), theta


def paths(rng):
    flag = split(flagged_tetrahedron(), [2, 2, 2, 2, 1])
    # The quotient path ends at an overall qutrit-unitary copy of each target.
    endpoints = [
        ("G1", "Flagged Tetrahedron", flag),
        ("G2", "Reducible 1 + 2", reducible((2, 2, 1, 1), rng, True)),
        ("G3", "Jointly Real 9-Ray", random_equal(rng, real=True)),
        ("G4", "Two-Pair Collision", list(archive_landmarks())[8][2]),
    ]
    for path, label, end in endpoints:
        for t, frame, theta in grassmann(hesse(), end):
            yield path, t, frame, {"endpoint": label, "principal_angles": theta.tolist()}


def pack_frames(frames, ids, **attributes):
    rays = np.zeros((len(frames), 10, 3), complex)
    weights = np.zeros((len(frames), 10))
    sizes = np.array([len(f.rays) for f in frames])
    for i, frame in enumerate(frames):
        rays[i, :sizes[i]], weights[i, :sizes[i]] = frame.rays, frame.weights
    return dict(rays=rays, weights=weights, n=sizes, frame_id=np.array(ids), **attributes)


REGIMES = {
    1: "hesse_perturbation", 2: "phased_sic", 3: "archived_landmark",
    4: "reducible_1_plus_2", 5: "near_collision", 6: "jointly_real",
    7: "extreme_unequal", 8: "random_equal", 9: "random_unequal",
    10: "outcome_census",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261130)
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    data = ROOT / "data"
    data.mkdir(exist_ok=True)
    frames, metadata, ids = [], [], []
    counts = Counter()
    for regime, frame, meta in corpus(rng):
        index = counts[regime]
        counts[regime] += 1
        frame_id = f"R{regime:02d}-{index:03d}"
        residual = validate(frame)
        ids.append(frame_id)
        frames.append(frame)
        metadata.append(dict(frame_id=frame_id, regime=REGIMES[regime], regime_id=regime,
                             seed=args.seed, parseval_residual=residual, **meta))
    np.savez_compressed(data / "corpus.npz", **pack_frames(frames, ids))
    (data / "corpus_meta.jsonl").write_text("".join(json.dumps(m) + "\n" for m in metadata))
    frames, metadata, ids, path_ids, ts = [], [], [], [], []
    for k, (path, t, frame, meta) in enumerate(paths(rng)):
        frame_id = f"{path}-{k % 25:02d}"
        residual = validate(frame)
        frames.append(frame)
        ids.append(frame_id)
        path_ids.append(path)
        ts.append(t)
        metadata.append(dict(frame_id=frame_id, path=path, t=t, seed=args.seed,
                             parseval_residual=residual, **meta))
    np.savez_compressed(data / "geodesics.npz",
                         **pack_frames(frames, ids, path=np.array(path_ids), t=np.array(ts)))
    (data / "geodesics_meta.jsonl").write_text("".join(json.dumps(m) + "\n" for m in metadata))
    print(f"{sum(counts.values())} corpus frames ({dict(counts)}) and {len(frames)} geodesic points")


if __name__ == "__main__":
    main()
