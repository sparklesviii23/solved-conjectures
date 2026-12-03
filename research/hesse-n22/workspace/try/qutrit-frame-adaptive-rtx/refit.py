"""Independent NumPy/Clarabel primal refit at v=3/4, with physical mixture reconstruction."""

import argparse
import itertools
import json
from pathlib import Path

import clarabel as cl
import numpy as np
from scipy import sparse
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
SIGMA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def basis(rays):
    return np.linalg.qr(rays[..., None], mode="complete")[0][..., 1:]


def unpack(record):
    x = np.array(record)
    return x[..., 0] + 1j * x[..., 1]


def solve(frame, anchors=True):
    c = np.sum(abs(frame) ** 2, axis=1)
    n = len(c)
    rays = frame / np.sqrt(c[:, None])
    eye = np.eye(3)
    assert np.max(abs(frame.conj().T @ frame - eye)) < 1e-8
    p = rays[:, :, None] * rays[:, None, :].conj()
    q = eye - p
    U = basis(rays)
    profile = (1 + 2 * 0.7577) / 3
    z = (
        1e-5
        + (1 - (0.72139 - 0.055703) * c)
        * np.maximum(
            0,
            np.sqrt(profile / (1 - profile))
            - 1 / np.sqrt(2 * np.maximum(1 - c, 1e-30)),
        )
        ** 2
    )
    triples = list(itertools.combinations(range(n), 3))
    vol = np.zeros_like(p)
    for tri in triples:
        idx = list(tri)
        T = rays[idx].T
        l, _, r = np.linalg.svd(T * np.sqrt(z[idx]))
        cols = (l @ r).T
        vol[idx] += (
            abs(np.linalg.det(T)) ** 2
            * np.prod(c[idx])
            * cols[:, :, None]
            * cols[:, None, :].conj()
        )
    pair = []
    for i, j in itertools.permutations(range(n), 2):
        plane, sv, _ = np.linalg.svd(rays[[i, j]].T, full_matrices=False)
        w = c[j] * np.prod(sv) ** 2 / 2
        if w > 1e-18:
            pair.append((i, j, w, plane))
    anchored = (
        [(a, *[v for v in tri if v != a]) for tri in triples for a in tri]
        if anchors
        else []
    )
    D = 1 + n * n
    A = D + 3 * len(pair)
    N = A + 4 * len(anchored) + 1
    E = np.zeros((n, N, 3, 3), complex)
    E[:, 0] = vol
    mass = np.zeros(N)
    mass[:D] = 1
    soc = []
    cones = [cl.ZeroConeT(1), cl.NonnegativeConeT(D)]

    def block(weight, sl):
        B = np.zeros((4, N))
        B[0, weight] = 1
        B[1:, sl] = np.eye(3)
        soc.append(B)
        cones.append(cl.SecondOrderConeT(4))

    for i in range(n):
        for b in range(n):
            E[b, 1 + i * n + b] += q[i] / 2
    for s, (i, j, w, L) in enumerate(pair):
        defaults = slice(1 + i * n, 1 + (i + 1) * n)
        sl = slice(D + 3 * s, D + 3 * s + 3)
        plane = w * (L @ L.conj().T) / 2
        split = w * (L @ SIGMA @ L.conj().T) / 2
        E[i, defaults] += plane
        E[j, defaults] += plane
        E[i, sl] += split
        E[j, sl] -= split
        block(defaults, sl)
    for s, (a, j, k) in enumerate(anchored):
        off = A + 4 * s
        sl = slice(off + 1, off + 4)
        mass[off] = 1
        E[a, off] = p[a]
        E[j, off] = E[k, off] = q[a] / 2
        E[j, sl] = U[a] @ SIGMA @ U[a].conj().T / 2
        E[k, sl] = -E[j, sl]
        block(off, sl)
    tr = E.trace(axis1=-2, axis2=-1).real
    comp = U[:, None].conj().swapaxes(-2, -1) @ E @ U[:, None]
    H = tr[:, :, None, None] * np.eye(2) / 12 - comp
    H[:, -1] = -c[:, None, None] * np.eye(2)
    blocks = np.stack(
        (
            H.trace(axis1=-2, axis2=-1).real / 2,
            H[:, :, 0, 1].real,
            H[:, :, 0, 1].imag,
            (H[:, :, 0, 0] - H[:, :, 1, 1]).real / 2,
        ),
        axis=1,
    )
    M = sparse.vstack(
        [
            sparse.csr_matrix(mass),
            -sparse.eye(D, N),
            -sparse.csr_matrix(np.vstack(soc)),
            -sparse.csr_matrix(blocks.reshape(4 * n, N)),
        ],
        format="csc",
    )
    cones.extend(cl.SecondOrderConeT(4) for _ in range(n))
    b = np.zeros(M.shape[0])
    b[0] = 1
    obj = np.zeros(N)
    obj[-1] = -1
    settings = cl.DefaultSettings()
    settings.verbose = False
    settings.max_iter = 200
    settings.tol_gap_abs = settings.tol_gap_rel = settings.tol_feas = 2e-9
    result = cl.DefaultSolver(
        sparse.csc_matrix((N, N)), obj, M, b, cones, settings
    ).solve()
    assert str(result.status) in ("Solved", "AlmostSolved"), result.status
    x = np.array(result.x)
    x[:D] = np.maximum(x[:D], 0)
    x[A:-1:4] = np.maximum(x[A:-1:4], 0)
    for s, (i, j, w, L) in enumerate(pair):
        sl = slice(D + 3 * s, D + 3 * s + 3)
        r = np.linalg.norm(x[sl])
        lam = x[1 + i * n : 1 + (i + 1) * n].sum()
        if r > lam:
            x[sl] *= lam / r
    for s in range(len(anchored)):
        off = A + 4 * s
        sl = slice(off + 1, off + 4)
        r = np.linalg.norm(x[sl])
        lam = x[off]
        if r > lam:
            x[sl] *= lam / r
    x /= mass @ x
    x[-1] = 0
    F = np.einsum("t,itkl->ikl", x, E)
    G = U.conj().transpose(0, 2, 1) @ F @ U
    gamma = np.linalg.eigvalsh((tr @ x)[:, None, None] * np.eye(2) / 12 - G)[:, 0] / c
    assert np.max(abs(F.sum(0) - eye)) < 1e-8 and np.linalg.eigvalsh(F).min() > -1e-8
    assert abs(gamma.min() + result.obj_val) < 2e-6
    return {
        "gamma": float(gamma.min()),
        "solver_gamma": -result.obj_val,
        "status": str(result.status),
        "volume": float(x[0]),
        "pair": float(x[1:D].sum()),
        "anchored": float(x[A:-1:4].sum()),
        "normalization_error": float(np.max(abs(F.sum(0) - eye))),
    }


def replay_frames(data):
    from search import parseval, random_frame

    seeds = json.loads((HERE / "seeds.json").read_text())
    for n in range(4, 10):
        rng = np.random.default_rng(data["seed"] + n)
        frames = {}
        for row in (r for r in data["rows"] if r["n"] == n):
            name = row["name"]
            key = f"{n}/{name}"
            if name in seeds:
                frame = unpack(seeds[name])
            elif name == "hesse":
                h = [[0, 1, -np.exp(2j * np.pi * k / 3)] for k in range(3)]
                frame = np.concatenate(
                    [np.roll(h, l, axis=1) for l in range(3)]
                ) / np.sqrt(6)
            elif name.startswith("round"):
                parent = name.split("-from-", 1)[1]
                noise = rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3))
                frame = parseval(
                    frames[parent] + 10 ** rng.uniform(-2.8, -0.65) * noise / np.sqrt(n)
                )
            else:
                frame = random_frame(n, name.split("-")[0], rng)
            if key in data["finalists"]:
                assert np.max(abs(frame - unpack(data["finalists"][key]))) < 1e-10, key
            frames[name] = frame
            yield key, row, frame


def run(args):
    data = json.loads(args.input.read_text())
    rows = []
    hard = {}
    for key, old, frame in replay_frames(data):
        n = old["n"]
        name = old["name"]
        conic = solve(frame)
        assert conic["gamma"] >= old["achieved"] - 2e-6, (key, conic, old)
        rows.append(dict(n=n, name=name, gpu_achieved=old["achieved"], **conic))
        if n not in hard or conic["gamma"] < hard[n][0]:
            hard[n] = (conic["gamma"], name, frame)
            print(
                "LOW",
                n,
                name,
                round(old["achieved"], 8),
                round(conic["gamma"], 8),
                flush=True,
            )
    # One deterministic bounded line search from the hardest conic finalist at each n.
    directions = []
    for n in range(4, 10):
        center_gamma, parent, frame = hard[n]
        rng = np.random.default_rng(7443 + n)
        perturb = (
            rng.normal(size=frame.shape) + 1j * rng.normal(size=frame.shape)
        ) / np.sqrt(n)
        calls = []

        def objective(t, frame=frame, perturb=perturb, calls=calls):
            left, _, right = np.linalg.svd(frame + t * perturb, full_matrices=False)
            f = left @ right
            out = solve(f)
            calls.append({"t": float(t), "gamma": out["gamma"]})
            return out["gamma"]

        minimize_scalar(
            objective,
            bounds=(-0.12, 0.12),
            method="bounded",
            options={"maxiter": 12, "xatol": 3e-4},
        )
        best = min(
            [{"t": 0.0, "gamma": center_gamma}, *calls], key=lambda r: r["gamma"]
        )
        directions.append({"n": n, "parent": parent, "best": best, "trials": calls})
        print("LINE", n, best, flush=True)
    baseline = solve(unpack(data["finalists"]["9/fixture-belt"]), False)
    print("BELT B1+B2", baseline, flush=True)
    assert 0.005706378 - 1e-7 <= 3 * baseline["gamma"] <= 0.00571280 + 1e-7
    args.output.write_text(
        json.dumps(
            {
                "all_frames": rows,
                "lines": directions,
                "baseline": baseline,
                "clarabel": cl.__version__,
                "numpy": np.__version__,
            },
            indent=2,
        )
        + "\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=HERE / "gpu.json")
    parser.add_argument("--output", type=Path, default=HERE / "refit.json")
    run(parser.parse_args())
