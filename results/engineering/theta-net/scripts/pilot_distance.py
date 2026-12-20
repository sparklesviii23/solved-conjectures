# (c) 2026 Vlad-Andrei Pomirleanu
"""Paired sensitivity to covariance shrinkage with the four-frame D rule fixed."""

import numpy as np
from scipy.linalg import eigh
from scipy.spatial.distance import cdist
from pilots import begin, record
from inputs import dataset
from theta.priors import polarity


def simulate(e):
    m = e["M"].transpose(1, 0, 2).astype("f") / 8.0
    n = len(m)
    z = m.reshape(n, -1).astype(float) / 2
    s, q = eigh(z @ z.T, subset_by_index=(n - 10, n - 1))
    target = cdist(e["X"], e["X"])
    out = []
    for shrink in (128.0, 176.0, 208.0, 240.0, 256.0, 288.0, 344.0, 416.0):
        h = n / (n + shrink)
        scale = np.sqrt(np.maximum((1 - h) * (s - 0.09) + h * n / 10.0, 1.0e-5))
        y = 2.5 * np.sqrt(10) * q * scale
        y -= y.mean(0)
        observed = cdist(y, y)
        radius = np.linalg.norm(y, axis=1, keepdims=True)
        frames = []
        for power in (0.0, 2.0 / 3.0, 4.0 / 3.0, 2.0):
            _, v = eigh(y.T @ (y / np.maximum(radius, 1.0e-10) ** power))
            a = polarity(y @ v[:, -3:][:, ::-1])
            if power > 0:
                a *= radius / np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1.0e-10)
            frames.append(a - a.mean(0))
        x = np.stack(frames)

        def delta():
            return x[:, :, None] - x[:, None]

        for j in range(12):
            d = delta()
            x = ((observed / np.sqrt((d * d).sum(-1) + 1.0e-6))[..., None] * d).mean(2)
        r = np.linalg.norm(delta(), axis=-1)
        rescale = (r * observed).sum((1, 2)) / (r * r).sum((1, 2))
        pred = r * rescale[:, None, None]
        index = int(np.argmin(((pred - observed) ** 2).sum((1, 2))))
        rel = lambda a, b: float(np.linalg.norm(a - b) / np.linalg.norm(b))
        out.append(
            dict(
                n=n,
                shrink=shrink,
                frame=index,
                prior=rel(observed, target),
                dist=rel(pred[index], target),
                sq=rel(pred[index] ** 2, target**2),
            )
        )
    return out


if __name__ == "__main__":
    begin()
    data = dataset("D")
    records = {k: [simulate(e) for e in part] for k, part in data.items()}
    for key, rows in records.items():
        avg = lambda z: np.mean([r[z] for r in group])
        for group in zip(*rows, strict=True):
            print(
                key,
                int(group[0]["shrink"]),
                *(round(avg(v), 7) for v in ("prior", "dist", "sq")),
                flush=True,
            )
    record("distance01", dict(rows=records))
