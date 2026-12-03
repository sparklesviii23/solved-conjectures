"""Replay the fixed-law frame stress test and multi-direction local descent."""

import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import gzip
from itertools import combinations
import json
from pathlib import Path
import warnings

import numpy as np
from scipy.optimize import minimize

from partition_sdp import (
    BASIS, PARTITIONS, TRIPLES, PartitionSDP, coordinates, dual_diagnostics,
    marginals, projectors,
)

HERE = Path(__file__).resolve().parent
TRY = HERE.parent.parent
CLOCK = TRY / "qutrit-clock-84-test"
OMEGA = np.exp(2j * np.pi / 3)
SOLVER = None


def unit(rays):
    return rays / np.linalg.norm(rays, axis=1, keepdims=True)


def gaussian(rng, shape, real=False):
    x = rng.normal(size=shape)
    return x if real else x + 1j*rng.normal(size=shape)


def tangent_generators(rays):
    """Adjoint of the derivative of sum_i |r_i><r_i| on normalized rays."""
    action = np.einsum("kij,aj->kai", BASIS, rays)
    expected = np.einsum("aj,kaj->ka", rays.conj(), action).real
    projected = action - expected[..., None] * rays
    return projected if np.iscomplexobj(rays) else projected.real


def tangent_gram(generators):
    flat = generators.reshape(8, -1)
    return 2 * (flat.conj() @ flat.T).real


def retract(rays):
    """Nearest-direction Newton steps to equal-weight Parseval tolerance."""
    rays = unit(rays)
    for _ in range(60):
        residual = coordinates(projectors(rays).sum(axis=0))
        if abs(residual).max() < 2e-12:
            return rays
        generators = tangent_generators(rays)
        gram = tangent_gram(generators)
        correction = np.linalg.lstsq(gram, residual, rcond=1e-13)[0] @ generators.reshape(8, -1)
        correction = correction.reshape(9, 3)
        base = np.linalg.norm(residual)
        for fraction in (1, .5, .25, .125, .0625, .03125):
            candidate = unit(rays - fraction * correction)
            if np.linalg.norm(coordinates(projectors(candidate).sum(axis=0))) < base:
                rays = candidate
                break
        else:
            return None
    return None


def weyl(fiducial):
    fiducial = fiducial / np.linalg.norm(fiducial)
    return np.array([
        np.roll(fiducial * OMEGA**(q*np.arange(3)), p)
        for p in range(3) for q in range(3)
    ])


def hesse():
    return weyl(np.array([0, 1, -1]))


def plane_frame(parameters, multiplicities):
    independent = []
    for a, b in np.asarray(parameters[:-1]).reshape(-1, 2):
        independent.append(np.array([np.sin(a)*np.cos(b), np.sin(a)*np.sin(b), np.cos(a)]))
    total = np.asarray(multiplicities[:-2]) @ np.array(independent)
    norm = np.linalg.norm(total)
    if norm >= 2:
        return None
    axis = total/norm if norm > 1e-12 else np.array([0, 0, 1.])
    u = np.cross(axis, np.eye(3)[np.argmin(abs(axis))])
    u /= np.linalg.norm(u)
    phase = parameters[-1]
    transverse = np.sqrt(1-norm**2/4) * (np.cos(phase)*u+np.sin(phase)*np.cross(axis,u))
    points = np.array(independent + [-total/2+transverse, -total/2-transverse])
    theta = np.arccos(np.clip(points[:, 2], -1, 1))
    phi = np.arctan2(points[:, 1], points[:, 0])
    plane = np.column_stack((np.cos(theta/2), np.sin(theta/2)*np.exp(1j*phi), np.zeros(len(points))))
    return np.vstack((np.tile([0, 0, 1], (3, 1)), np.repeat(plane, multiplicities, axis=0)))


def archive_plane_fixture():
    # Match the archived transverse-axis convention.
    path = CLOCK / "reducible-limit" / "obl_2211_True.npy"
    x = np.load(path)
    n = np.array([[np.sin(a)*np.cos(b), np.sin(a)*np.sin(b), np.cos(a)] for a, b in x[:-1].reshape(-1, 2)])
    axis = n.sum(axis=0)
    axis /= np.linalg.norm(axis)
    u = np.cross(axis, [1, 0, 0])
    if np.linalg.norm(u) < 1e-6:
        u = np.cross(axis, [0, 1, 0])
    u /= np.linalg.norm(u)
    new_u = np.cross(axis, np.eye(3)[np.argmin(abs(axis))])
    new_u /= np.linalg.norm(new_u)
    x[-1] += np.arctan2(u @ np.cross(axis, new_u), u @ new_u)
    return plane_frame(x, [2,2,1,1])


def decode(rays, denominator=1):
    a = np.asarray(rays, dtype=float) / float(denominator)
    return a[..., 0] + 1j*a[..., 1]


def encode(rays):
    return np.stack((rays.real, rays.imag), axis=-1).tolist()


def fixtures():
    yield ("hesse", "controls", hesse())
    yield ("three-orthobases-aligned", "controls", np.tile(np.eye(3), (3, 1)))
    p = TRY/"qutrit-pair-library"/"joined-certificate.json.gz"
    obj = json.loads(gzip.decompress(p.read_bytes()))
    yield ("joined-0.77128", "archived-danger", decode(obj["rays"], obj["rays_denom"]))
    yield ("reducible-2211-0.7699", "archived-danger", archive_plane_fixture())
    for name in ("record", "coupled"):
        obj = json.loads((CLOCK/"reducible-limit"/f"{name}-frame.json").read_text())
        rays = decode(obj["rays"])
        yield (f"two-pair-{name}", "archived-danger", rays)
    archive = CLOCK / "reducible-limit" / "coupled_best_coupled_0.npy"
    x = np.load(archive)
    r = (x[:21] + 1j*x[21:42]).reshape(7, 3)
    critical = retract(r[[0, 0, 1, 1, 2, 3, 4, 5, 6]])
    yield ("two-pair-0.7627-limit", "archived-danger", critical)
    for exponent in range(1, 5):
        d = (x[42:48]+1j*x[48:54]).reshape(2,3)
        d -= np.einsum("ai,ai->a", critical[[0,2]].conj(), d)[:, None] * critical[[0,2]]
        perturb = critical.copy()
        perturb[:4] += np.repeat(unit(d), 2, axis=0)*np.array([1,-1,1,-1])[:,None]*10.**(-exponent)
        yield (f"two-pair-0.7627-split-1e-{exponent}", "archived-danger", retract(perturb))
    for p in sorted((CLOCK/"search").glob("*.json")):
        obj = json.loads(p.read_text())
        if isinstance(obj, dict) and "rays" in obj:
            rays = decode(obj["rays"])
            if rays.shape == (9, 3):
                yield (p.stem, "archive", rays)


def random_frame(rng, family):
    if family == "weyl":
        fiducial = gaussian(rng, (3,))
        if rng.random() < .5:
            fiducial = np.array([0, 1, -1]) + 10.**rng.uniform(-3, -.25)*fiducial
        return weyl(fiducial)
    if family == "phase-deformed":
        x = np.array([np.roll([0, 1, -OMEGA**k * np.exp(1j*phi)], i)
                      for i, phi in enumerate(rng.uniform(0, 2*np.pi, size=3)) for k in range(3)])
        return x/np.sqrt(2)
    if family == "hesse-perturbed":
        return retract(hesse() + 10.**rng.uniform(-4, -.2)*gaussian(rng, (9, 3)))
    if family == "three-pair":
        labels = [0,0,1,1,2,2,3,4,5]
        return retract(gaussian(rng, (6,3))[labels])
    if family == "clustered":
        multiplicity = ([2,2,2,1,1,1], [3,2,1,1,1,1], [3,3,2,1], [2,2,2,2,1])[rng.integers(4)]
        draws = gaussian(rng, (len(multiplicity), 3), real=rng.random() < .3)
        return retract(np.repeat(draws, multiplicity, axis=0) + 10.**rng.uniform(-3,-.1)*gaussian(rng, (9,3)))
    if family in ("near-coplanar", "reducible"):
        multiplicity = ([2,2,1,1], [2,1,1,1,1], [1,1,1,1,1,1])[rng.integers(3)]
        rays = plane_frame(rng.uniform(0, 2*np.pi, 2*len(multiplicity)-3), multiplicity)
        if rays is None or family == "reducible":
            return rays
        return retract(rays + 10.**rng.uniform(-4,-.3)*gaussian(rng, (9,3)))
    return retract(gaussian(rng, (9,3), real=family == "real"))


def tasks(seed, per_family):
    families = ("complex", "real", "clustered", "three-pair", "near-coplanar", "reducible",
                "weyl", "phase-deformed", "hesse-perturbed")
    rng = np.random.default_rng(seed)
    yield from fixtures()
    for k in range(per_family):
        for family in families:
            for _ in range(200):
                rays = random_frame(rng, family)
                if rays is not None:
                    yield (f"{family}-{k:03d}", family, rays)
                    break
            else:
                raise RuntimeError(f"could not generate {family}")


def gradient(rays, res):
    """Derivative of the normalized fixed-law dual objective along tangent directions."""
    w = res["witness"]
    h = np.trace(res["support"], axis1=-2, axis2=-1).real + res["support_shifts"].sum(axis=1)
    packed = rays[TRIPLES]
    det = np.linalg.det(packed)
    ds = abs(det)**2
    raw = np.prod(ds[PARTITIONS], axis=1)
    zp = raw.sum()
    partition_scores = h[PARTITIONS].sum(axis=1)
    center = raw @ partition_scores / zp
    gradient_d = np.zeros(len(TRIPLES))
    for k in range(3):
        complement = [j for j in range(3) if j != k]
        values = (partition_scores - center) * np.prod(ds[PARTITIONS[:, complement]], axis=1)/zp
        np.add.at(gradient_d, PARTITIONS[:,k], values)
    grad = np.zeros_like(rays, dtype=complex)
    for k in range(3):
        a, b = (k+1)%3, (k+2)%3
        vectors = np.cross(packed[:,a], packed[:,b]).conj()
        np.add.at(grad, TRIPLES[:,k], (2*det*gradient_d)[:,None]*vectors)
    grad -= 2*res["v"]*np.einsum("aij,aj->ai", w, rays)
    if not np.iscomplexobj(rays):
        grad = grad.real
    grad -= np.einsum("ai,ai->a", rays.conj(), grad).real[:,None] * rays
    gt = tangent_generators(rays)
    gg = tangent_gram(gt)
    coeff = np.linalg.lstsq(gg, 2*(gt.reshape(8,-1).conj() @ grad.ravel()).real, rcond=1e-13)[0]
    return grad - (coeff @ gt.reshape(8,-1)).reshape(9,3)


def descent(task):
    name, family, rays, steps = task
    solver = PartitionSDP(tolerance=2e-7)
    accepted = []
    step = 0.08
    rays = retract(rays)
    result = solver.solve(rays, details=True)
    values = [result["v"]]
    for _ in range(steps):
        g = gradient(rays, result)
        norm = np.linalg.norm(g)
        if norm < 1e-9:
            break
        candidate = retract(rays - step * g / norm)
        trial = solver.solve(candidate, details=True) if candidate is not None else None
        if trial is not None and trial["v"] < result["v"] - max(7e-8, .005*norm*step):
            rays, result = candidate, trial
            values.append(result["v"])
            accepted.append(step)
            step = min(.20, 1.25*step)
        else:
            step *= .45
            if step < 1e-6:
                break
    return {"name": name, "family": family, **numerical_record(rays, result),
            "accepted_steps": accepted, "accepted_values": values}


def numerical_record(rays, res):
    p = projectors(rays)
    diagnostics = dual_diagnostics(p, res)
    w = res["witness"].reshape(9, 9)
    w = w - w.mean(axis=0)
    return {
        **{k: res[k] for k in ("v", "dual_v", "solve_time", "residuals", "status")},
        "rays": encode(rays),
        "dual_slack_min": diagnostics["minimum_slack"],
        "dual_reconstructed_upper": diagnostics["upper"],
        "dual_trace_pairing": diagnostics["slope"],
        "dual_direction_singular_values": np.linalg.svd(w, compute_uv=False).tolist(),
        "frame_max_residual": float(abs(p.sum(axis=0)-3*np.eye(3)).max()),
        "minimum_triple_determinant": (abs(np.linalg.det(rays[TRIPLES])) ** 2).min(),
    }


def score(task):
    global SOLVER
    if SOLVER is None:
        SOLVER = PartitionSDP(tolerance=2e-7)
    name, family, rays = task
    try:
        result = SOLVER.solve(rays, details=True)
    except RuntimeError:
        result = PartitionSDP(tolerance=1e-8).solve(rays, details=True)
    return {"name": name, "family": family, **numerical_record(rays, result)}


def scout(args):
    minima = defaultdict(lambda: float("inf"))
    with ProcessPoolExecutor(max_workers=args.workers) as pool, args.output.open("w") as f:
        for k, row in enumerate(pool.map(score, tasks(args.seed, args.per_family), chunksize=1), 1):
            f.write(json.dumps(row, allow_nan=False) + "\n")
            f.flush()
            name, family, v = row["name"], row["family"], row["v"]
            if v < minima[family]:
                minima[family] = v
                print(f"{k:3d} {family:22s} {v:.9f} {name}", flush=True)


def read_rows(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8") as file:
        return [json.loads(line) for line in file]


def descend(args):
    rows = read_rows(args.input)
    groups = defaultdict(list)
    for row in rows:
        groups[row["family"]].append(row)
    picked = []
    for family, group in groups.items():
        picked.extend(sorted(group, key=lambda r: r["v"])[:args.starts])
    cases = [(row["name"], row["family"], decode(row["rays"]), args.steps) for row in picked]
    with ProcessPoolExecutor(max_workers=args.workers) as pool, args.output.open("w") as f:
        for row in pool.map(descent, cases, chunksize=1):
            f.write(json.dumps(row, allow_nan=False) + "\n")
            f.flush()
            print(f"{row['name']:30s} {row['accepted_values'][0]:.9f} -> {row['v']:.9f}", flush=True)


def weyl_descent(task):
    """Refine directly in the complex-projective two-dimensional Weyl fiducial chart."""
    row, steps = task
    fiducial = decode(row["rays"])[0]
    pivot = np.argmax(abs(fiducial))
    free = np.arange(3) != pivot
    x = fiducial[free] / fiducial[pivot]
    solver = PartitionSDP(tolerance=1e-9)
    values = []

    def objective(x):
        raw = np.ones(3, dtype=complex)
        raw[free] = x[:2] + 1j*x[2:]
        rays = weyl(raw)
        res = solver.solve(rays, details=True)
        derivative = gradient(rays, res)
        derivative = np.sum([
            np.roll(derivative[3*p+q], -p)*OMEGA**(-q*np.arange(3))
            for p in range(3) for q in range(3)
        ], axis=0)
        derivative -= np.vdot(rays[0], derivative).real * rays[0]
        derivative = derivative[free]/np.linalg.norm(raw)
        values.append(res["v"])
        return res["v"], np.r_[derivative.real, derivative.imag]

    fit = minimize(objective, np.r_[x.real, x.imag], jac=True, method="L-BFGS-B",
                   options={"maxiter": steps, "ftol": 1e-12, "gtol": 1e-7})
    raw = np.ones(3, dtype=complex)
    raw[free] = fit.x[:2] + 1j*fit.x[2:]
    rays = weyl(raw)
    result = solver.solve(rays, details=True)
    return {"name": row["name"], "family": row["family"], **numerical_record(rays, result),
            "evaluation_values": values, "optimizer_status": fit.message}


def refine_weyl(args):
    rows = read_rows(args.input)
    rows = sorted((r for r in rows if r["family"] == "weyl"), key=lambda r: r["v"])
    cases = [(row, args.steps) for row in rows[:args.starts]]
    with ProcessPoolExecutor(max_workers=args.workers) as pool, args.output.open("w") as f:
        for row in pool.map(weyl_descent, cases, chunksize=1):
            f.write(json.dumps(row, allow_nan=False) + "\n")
            f.flush()
            print(f"{row['name']:30s} {row['evaluation_values'][0]:.9f} -> {row['v']:.9f}", flush=True)


def audit(args):
    solver = PartitionSDP(tolerance=1e-9)
    adaptive = PartitionSDP(adaptive=True, tolerance=1e-9)
    rows = read_rows(args.input)
    with args.output.open("w") as f:
        for row in rows:
            rays = decode(row["rays"])
            vals = {}
            for alpha in (.5, 1., 2.):
                fit = solver.solve(rays, alpha, details=True)
                vals[str(alpha)] = numerical_record(rays, fit)
            fit = adaptive.solve(rays, details=True)
            vals["adaptive"] = numerical_record(rays, fit)
            f.write(json.dumps({"name": row["name"], "family": row["family"], "fits": vals}, allow_nan=False) + "\n")
            print(row["name"], {k: round(r["v"],9) for k,r in vals.items()}, flush=True)


if __name__ == "__main__":
    warnings.filterwarnings("ignore", message="overflow encountered")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode", choices=("scout", "descend", "refine-weyl", "audit"))
    ap.add_argument("output", type=Path)
    ap.add_argument("--input", type=Path)
    ap.add_argument("--seed", type=int, default=323172)
    ap.add_argument("--per-family", type=int, default=100)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--steps", type=int, default=35)
    ap.add_argument("--starts", type=int, default=3)
    options = ap.parse_args()
    {"scout": scout, "descend": descend, "refine-weyl": refine_weyl, "audit": audit}[options.mode](options)
