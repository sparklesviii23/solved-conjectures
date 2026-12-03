"""Minimize the conic whole-frame margin in a full Grassmannian chart using CMA-ES."""

import json
from pathlib import Path

import cma
import numpy as np
from refit import replay_frames, solve

HERE = Path(__file__).resolve().parent


def run():
    data = json.loads((HERE / "gpu.json").read_text())
    refit = json.loads((HERE / "refit.json").read_text())
    frames = {key: frame for key, _, frame in replay_frames(data)}
    results = []
    for line in refit["lines"]:
        n, name = line["n"], line["parent"]
        center = frames[f"{n}/{name}"]
        rng = np.random.default_rng(7443 + n)
        noise = (
            rng.normal(size=center.shape) + 1j * rng.normal(size=center.shape)
        ) / np.sqrt(n)
        left, _, right = np.linalg.svd(
            center + line["best"]["t"] * noise, full_matrices=False
        )
        center = left @ right
        complement = np.linalg.qr(center, mode="complete")[0][:, 3:]
        dim = 6 * (n - 3)
        opt = cma.CMAEvolutionStrategy(
            np.zeros(dim), 0.045, {"seed": 8320 + n, "verbose": -9, "verb_log": 0}
        )
        best = solve(center)
        winner = center.copy()
        history = []
        for generation in range(24):
            candidates = opt.ask()
            scores = []
            for x in candidates:
                re, im = x.reshape(2, n - 3, 3)
                left, _, right = np.linalg.svd(
                    center + complement @ (re + 1j * im), full_matrices=False
                )
                frame = left @ right
                fit = solve(frame)
                scores.append(fit["gamma"])
                if fit["gamma"] < best["gamma"]:
                    best, winner = fit, frame.copy()
            opt.tell(candidates, scores)
            history.append(scores)
        out = {
            "n": n,
            "parent": name,
            "dimension": dim,
            "initial": line["best"]["gamma"],
            "best": best,
            "trials": history,
            "frame": np.stack((winner.real, winner.imag), -1).tolist(),
        }
        results.append(out)
        (HERE / "adversary.json").write_text(
            json.dumps({"cma": cma.__version__, "sizes": results}, indent=2) + "\n"
        )
        print(
            n, sum(map(len, history)), line["best"]["gamma"], best["gamma"], flush=True
        )


if __name__ == "__main__":
    run()
