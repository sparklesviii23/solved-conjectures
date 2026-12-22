# (c) 2026 Vlad-Andrei Pomirleanu
"""Fit a size-normalization rule on A training entries only."""

from pilots import begin, record
from inputs import dataset
from theta.priors import covariance
from theta.observations import correlated_spans
from scipy.sparse.linalg import eigsh
import numpy as np


def family(e):
    y = e["X"].astype(float)
    y -= y.mean(0)
    n = len(y)
    x = e["feats"]
    links = set(map(tuple, e["chords"]))
    modes = np.ascontiguousarray(e["M"].transpose(1, 0, 2) / np.float32(8.0))
    extra = correlated_spans(x, modes, links, 32)[0]
    w, q = eigsh(
        covariance(x, links, set(extra)),
        k=3,
        which="LA",
        v0=np.sin(0.716 * np.arange(n)),
        tol=1e-10,
    )
    wt = w / np.sum(w)
    return (
        n,
        w,
        q,
        y,
        np.array([1.0, np.log(np.sum(w) / n), np.log(n / 128.0), wt[-1] - 0.65, wt[0] - 0.1]),
    )


def tune():
    data = dataset("A")
    blocks = {k: list(map(family, v)) for k, v in data.items()}
    result = []
    for p in (0.25, 0.40, 0.50, 0.625, 0.75, 0.875):

        def arrays(group):
            sol = []
            for n, w, q, y, b in blocks[group]:
                raw = q * (w**p)
                x = raw * np.sqrt(n) / np.linalg.norm(raw)
                opt = np.linalg.svd(x.T @ y, compute_uv=False).sum() / n
                sol.append([n, (y * y).sum() / n, opt, *b])
            return np.array(sol)

        tr = arrays("train")
        for cols in (0, 1, 2, 3, 5):
            if cols:
                design = tr[:, 3 : 3 + cols]
                coef = np.linalg.solve(
                    design.T @ design + np.diag([0] + [1] * (cols - 1)), design.T @ np.log(tr[:, 2])
                )
            else:
                coef = np.array([])
            d = dict(exponent=p, features=cols, fit=coef.tolist())
            for key in blocks:
                tab = arrays(key)
                n = tab[:, 0]
                r = np.exp(tab[:, 3 : 3 + cols] @ coef) if cols else 0.89 * np.sqrt(16 + 0.22 * n)
                rms = np.sqrt(tab[:, 1] - 2 * tab[:, 2] * r + r**2)
                d[key] = [float(np.mean(rms))] + [float(rms[n == q].mean()) for q in (64, 128, 256)]
            result.append(d)
    record("radius", dict(rows=result))
    for k in (0, 2, 3, 5):
        print(min([r for r in result if r["features"] == k], key=lambda r: r["val"][0]))


if __name__ == "__main__":
    begin()
    tune()
