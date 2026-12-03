"""Whole-frame floating-point search at v=3/4. Default device is the cloud RTX PRO 6000."""

import argparse
import itertools
import json
import time
from pathlib import Path

import numpy as np
import torch as t

HERE = Path(__file__).resolve().parent
ALPHA = 1 / 12


def trace(x):
    return x.diagonal(dim1=-2, dim2=-1).sum(-1).real


def outer(x):
    return x.unsqueeze(-1) * x.conj().unsqueeze(-2)


def inner(x, y):
    return (x.conj() * y).sum((-2, -1)).real


def scale(w, x):
    return w[..., None, None] * x


def best_split(plane, field):
    """Maximize tr(field X) among unit-trace effects in a rank-two plane."""
    restricted = plane @ field @ plane
    centered = restricted - scale(trace(restricted) / 2, plane)
    gap = (2 * inner(centered, centered)).sqrt()
    return plane / 2 + scale(1 / gap.clamp_min(1e-14), centered)


class Geometry:
    def __init__(self, rows):
        b, n, _ = rows.shape
        self.c = c = rows.abs().square().sum(-1)
        rays = rows / c.sqrt()[..., None]
        eye = self.eye = t.eye(3, dtype=rows.dtype, device=rows.device)
        assert (rows.mH @ rows - eye).abs().max() < 1e-8 and c.min() > 0
        self.p = outer(rays)
        self.q = eye - self.p
        self.comp = t.linalg.qr(rays[..., None], mode="complete")[0][..., 1:]
        ids = t.tensor(list(itertools.combinations(range(n), 3)), device=rows.device)
        self.anchors = t.cat([ids.roll(-k, 1) for k in range(3)])
        self.ix = t.arange(b, device=rows.device)
        raw = rays[:, ids].transpose(-1, -2)
        prob = t.linalg.det(raw).abs().square() * c[:, ids].prod(-1)
        assert (prob.sum(1) - 1).abs().max() < 1e-8
        q = (1 + 2 * 0.7577) / 3
        bracket = (
            np.sqrt(q / (1 - q)) - (2 * (1 - c).clamp_min(1e-30)).rsqrt()
        ).clamp_min(0)
        z = 1e-5 + (1 - (0.72139 - 0.055703) * c) * bracket.square()
        left, _, right = t.linalg.svd(raw * z[:, ids].sqrt().unsqueeze(-2))
        projectors = outer((left @ right).transpose(-1, -2))
        self.V = t.zeros_like(self.p)
        self.V.index_add_(
            1, ids.flatten(), scale(prob[:, :, None], projectors).flatten(1, 2)
        )
        assert (trace(self.V) - c).abs().max() < 1e-8
        norm = t.linalg.cross(rays[:, :, None, :], rays[:, None, :, :]).conj()
        d = norm.abs().square().sum(-1)
        self.pairw = c[:, None, :] * d / 2
        self.plane = eye - outer(norm / d.sqrt().clamp_min(1e-30)[..., None])
        self.prob = prob

    def blocks(self, F):
        return (
            self.comp.mH
            @ (scale(ALPHA * trace(F), self.eye) - F)
            @ self.comp
            / self.c[..., None, None]
        )

    def margin(self, F):
        return t.linalg.eigvalsh(self.blocks(F))[..., 0].amin(-1)

    def rule(self):
        """Project the weighted-polar leakage onto the row span, prioritize deficient anchors."""
        U = self.comp
        K = (U.mH @ self.V @ U) / self.c[..., None, None]
        I2 = t.eye(2, dtype=K.dtype, device=K.device)
        W = U.mH[:, :, None] @ self.p[:, None] @ U[:, :, None]
        W = W - scale(trace(W) / 2, I2)
        # Columns of S are coordinates in an orthonormal traceless Hermitian basis.
        S = t.stack(
            (
                2 * W[..., 0, 1].real,
                2 * W[..., 0, 1].imag,
                (W[..., 0, 0] - W[..., 1, 1]).real,
            ),
            -1,
        ) / np.sqrt(2)
        g = inner(W, K[:, :, None])
        # S^+g gives the same projection as W (W*W)^+g, avoiding squared conditioning.
        xyz = (t.linalg.pinv(S, rtol=1e-9) @ g[..., None]).squeeze(-1)
        traceless = t.zeros_like(K)
        traceless[..., 0, 0] = xyz[..., 2] / np.sqrt(2)
        traceless[..., 1, 1] = -traceless[..., 0, 0]
        traceless[..., 0, 1] = (xyz[..., 0] + 1j * xyz[..., 1]) / np.sqrt(2)
        traceless[..., 1, 0] = traceless[..., 0, 1].conj()
        size = t.linalg.vector_norm(xyz, dim=-1) / np.sqrt(2)
        deficit = (trace(K) / 2 + size - ALPHA).clamp_min(0)
        priority = deficit + 1e-3
        a, j, k = self.anchors.T
        mass = (
            self.prob.repeat(1, 3)
            * priority[:, a]
            / (priority[:, a] + priority[:, j] + priority[:, k])
        )
        field = -self.q - scale(
            deficit / (priority * size.clamp_min(1e-14)), U @ traceless @ U.mH
        )
        X = best_split(self.q[:, a], field[:, j] - field[:, k])
        A = t.zeros_like(self.p)
        for idx, eff in [(a, self.p[:, a]), (j, X), (k, self.q[:, a] - X)]:
            A.index_add_(1, idx, scale(mass, eff))
        best = self.V.clone()
        val = self.margin(best)
        for w in (0.125, 0.25, 0.5, 0.75, 1.0):
            trial = (1 - w) * self.V + w * A
            score = self.margin(trial)
            best = t.where((score > val)[:, None, None, None], trial, best)
            val = t.maximum(val, score)
        return best, val

    def oracle(self, Z):
        """Return a maximizing strategy over weighted polar, conditional pairs and anchored triples."""
        a, j, k = self.anchors.T
        X = best_split(self.q[:, a], Z[:, j] - Z[:, k])
        Y = self.q[:, a] - X
        score = inner(self.p[:, a], Z[:, a]) + inner(X, Z[:, j]) + inner(Y, Z[:, k])
        win = score.argmax(1)
        ix = self.ix
        anchored = t.zeros_like(self.p)
        for idx, eff in [(a, self.p[:, a]), (j, X), (k, Y)]:
            anchored[ix, idx[win]] = eff[ix, win]
        vol_score = inner(self.V, Z).sum(-1)
        result = t.where(
            (score.amax(-1) > vol_score)[:, None, None, None], anchored, self.V
        )
        X = best_split(self.plane, Z[:, :, None] - Z[:, None, :])
        Y = self.plane - X
        main = (self.pairw * (inner(X, Z[:, :, None]) + inner(Y, Z[:, None, :]))).sum(
            -1
        )
        defaults = inner(self.q[:, :, None] / 2, Z[:, None, :])
        dscore, default = defaults.max(-1)
        pivot = (main + dscore).argmax(-1)
        weights = self.pairw[ix, pivot]
        pair = scale(weights, Y[ix, pivot])
        pair[ix, pivot] += scale(weights, X[ix, pivot]).sum(1)
        pair[ix, default[ix, pivot]] += self.q[ix, pivot] / 2
        return t.where(
            ((main + dscore)[ix, pivot] > inner(result, Z).sum(1))[:, None, None, None],
            pair,
            result,
        )

    def search(self, steps):
        F, rule_score = self.rule()
        best = F.clone()
        val = rule_score.clone()
        for it in range(steps):
            eig, v = t.linalg.eigh(self.blocks(F))
            temperature = 0.018 / (1 + it / 24) ** 0.6
            w = t.softmax(-eig.flatten(1) / temperature, dim=1).reshape_as(eig)
            D = (self.comp @ v) @ t.diag_embed(w).to(F.dtype) @ (self.comp @ v).mH
            Z = (scale(ALPHA * trace(D), self.eye) - D) / self.c[..., None, None]
            direction = self.oracle(Z)
            F = F + (2 / (it + 8)) * (direction - F)
            value = self.margin(F)
            best = t.where((value > val)[:, None, None, None], F, best)
            val = t.maximum(value, val)
        assert (best.sum(1) - self.eye).abs().max() < 1e-8 and t.linalg.eigvalsh(
            best
        ).min() > -1e-8
        assert (self.margin(best) - val).abs().max() < 1e-9
        return t.stack((self.margin(self.V), rule_score, val), -1).cpu().numpy()


def parseval(raw):
    left, _, right = np.linalg.svd(raw, full_matrices=False)
    return left @ right


def random_frame(n, kind, rng):
    raw = rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3))
    if kind == "flag":
        eps = 10 ** rng.uniform(-3, -0.4)
        raw[0, :2] *= eps
        raw[1:, 2] *= eps
    if kind == "skew":
        raw *= np.exp(rng.uniform(-1.6, 1.6, size=(n, 1)))
    return parseval(raw)


def run(args):
    dev = args.device
    hardware = t.cuda.get_device_name() if dev == "cuda" else "cpu"
    if dev == "cuda":
        assert "RTX PRO 6000" in hardware, hardware
    print("DEVICE", hardware, t.__version__, flush=True)
    data = json.loads((HERE / "seeds.json").read_text())
    start = time.monotonic()
    result = {
        "device": hardware,
        "torch": str(t.__version__),
        "cuda": t.version.cuda,
        "steps": args.steps,
        "seed": 60243,
        "rows": [],
        "finalists": {},
    }
    for n in range(4, 10):
        rng = np.random.default_rng(60243 + n)
        names = []
        frames = []
        scores = []
        for name, packed in data.items():
            if len(packed) == n:
                x = np.array(packed)
                names.append(name)
                frames.append(x[..., 0] + 1j * x[..., 1])
        for i in range(args.count):
            kind = ("haar", "flag", "skew")[i % 3]
            names.append(f"{kind}-{i}")
            frames.append(random_frame(n, kind, rng))
        if n == 9:
            h = [[0, 1, -np.exp(2j * np.pi * k / 3)] for k in range(3)]
            frames.append(
                np.concatenate([np.roll(h, l, axis=1) for l in range(3)]) / np.sqrt(6)
            )
            names.append("hesse")
        for stage in range(3):
            if stage:
                order = np.argsort(np.asarray(scores)[:, 2])[:4]
                for i in range(args.count // 2):
                    parent = order[i % len(order)]
                    noise = rng.normal(size=(n, 3)) + 1j * rng.normal(size=(n, 3))
                    frames.append(
                        parseval(
                            frames[parent]
                            + 10 ** rng.uniform(-2.8, -0.65) * noise / np.sqrt(n)
                        )
                    )
                    names.append(f"round{stage}-{i}-from-{names[parent]}")
            for i in range(len(scores), len(frames), 16):
                g = Geometry(t.as_tensor(np.array(frames[i : i + 16]), device=dev))
                scores.extend(g.search(args.steps).tolist())
        for name, (vol, rule, gamma) in zip(names, scores):
            result["rows"].append(
                {"n": n, "name": name, "volume": vol, "rule": rule, "achieved": gamma}
            )
        ranks = np.argsort(np.asarray(scores), axis=0)
        picked = set(ranks[:4, 2]) | {ranks[0, 1], ranks[0, 0]}
        picked.update(
            i for i, s in enumerate(names) if s.startswith("fixture-") or s == "hesse"
        )
        for i in sorted(picked):
            frame = frames[i]
            result["finalists"][f"{n}/{names[i]}"] = np.stack(
                (frame.real, frame.imag), -1
            ).tolist()
        result["seconds"] = time.monotonic() - start
        args.output.write_text(
            json.dumps(result, separators=(",", ":"), allow_nan=False) + "\n"
        )
        print(
            n,
            len(scores),
            np.min(scores, axis=0).tolist(),
            round(result["seconds"], 2),
            flush=True,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", choices=("cuda", "cpu"), default="cuda")
    parser.add_argument("--steps", type=int, default=96)
    parser.add_argument("--count", type=int, default=48)
    parser.add_argument("--output", type=Path, default=HERE / "gpu.json")
    run(parser.parse_args())
