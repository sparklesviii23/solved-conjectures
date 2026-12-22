# (c) 2026 Vlad-Andrei Pomirleanu
"""Scale and covariance checks on the two permitted partitions of A."""

from pilots import begin, record
from inputs import dataset
from theta.model import prepare
from theta.priors import covariance
from omega.data import correlated_spans
from scipy.sparse.linalg import eigsh
import numpy as np


def measure(x, y):
    x = x - x.mean(0)
    y = y - y.mean(0)
    a = np.linalg.svd(x.T @ y, compute_uv=False).sum()
    return [
        np.sqrt((y * y).sum() / len(x)),
        np.sqrt((x * x).sum() / len(x)),
        a / (x * x).sum(),
        np.sqrt(abs((x * x).sum() + (y * y).sum() - 2 * a) / len(x)),
    ]


def sweep():
    ds = dataset("A")
    result = {}
    for split, records in ds.items():
        out = {}
        for e in records:
            b = prepare(e)
            y = e["X"].astype(float)
            n = len(y)
            x = e["feats"]
            links = set(map(tuple, e["chords"]))
            extra = correlated_spans(x, b["modes"], links, 32)[0]
            tests = [
                (2.4, 0.02, 0.15),
                (2.4, 0.01, 0.15),
                (2.4, 0.04, 0.15),
                (1.2, 0.02, 0.15),
                (4, 0.02, 0.15),
                (2.4, 0.02, 0.075),
                (2.4, 0.02, 0.3),
                (2.4, 0.005, 0.35),
            ]
            add = lambda key, z: out.setdefault((n, key), []).append(measure(z, y))
            add("initial", b["initial"].astype(float))
            for t, reg, pull in tests:
                w, q = eigsh(
                    covariance(x, links, set(extra), t, reg, pull),
                    k=3,
                    which="LA",
                    v0=np.sin(0.716 * np.arange(n)),
                    tol=1e-10,
                )
                for power in (0.5, 0.875, 1.25):
                    z = q * w**power
                    add(
                        f"{t}/{reg}/{pull}/{power}",
                        z * np.linalg.norm(b["initial"]) / np.linalg.norm(z),
                    )
        result[split] = [
            dict(n=n, key=k, mean=np.mean(arr, 0).tolist()) for (n, k), arr in out.items()
        ]
        for n in (64, 128, 256):
            choices = [z for z in result[split] if z["n"] == n]
            print(split, n, choices[0], min(choices, key=lambda z: z["mean"][-1]), flush=True)
    record(
        "elastic",
        dict(
            summary=result,
            columns=["target radius", "seed radius", "best ratio", "orthogonal RMSD"],
        ),
    )


if __name__ == "__main__":
    begin()
    sweep()
