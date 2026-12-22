# (c) 2026 Vlad-Andrei Pomirleanu
"""Identify the operation that dominates arithmetic mismatch."""

from pilots import begin, record
from compare import cases, initialize
from theta.model import preprocess
from theta.model import trunk, decode, force, woodbury, local_refinement
from theta.spectral import center, anchored, dense_centered, qr_frame, proper_pair
from omega.runtime import setup
from omega.geometry import torque, orient
import numpy as np
import sys


def trace(o, b, w, prior):
    s, site, raw = trunk(o, w, b)
    fields = decode(o, b, s, site, raw, prior, w)
    d0 = fields["d0"]
    x = center(b["initial"])
    d2 = d0 * d0
    apply = (lambda q: dense_centered(d2, q)) if len(x) <= 512 else anchored(o, d2, s)
    q = x
    rec = dict(z=site, raw=raw, x=x, d0=d0)
    for k in range(2):
        y = apply(q) + 0.16 * (x * x).sum() * q
        q = qr_frame(o, y)
        rec["block" + str(k)] = y
        rec["q" + str(k)] = q
    xp = o.xp
    ray = (q * apply(q)).sum(0)
    tr = (x * x).sum()
    delta = 0.01 * tr
    pos = 0.5 * (ray + xp.sqrt(ray * ray + delta * delta))
    y = center(q * xp.sqrt(pos + 1.0e-4 * tr)[None, :])
    y = y * xp.sqrt(tr / ((y * y).sum() + 1.0e-9))
    source, target, r = proper_pair(o, x, y)
    seed = (0.94 * source + 0.06 * target) @ r.T
    z = orient(o, seed, b["stars"], fields["chi"], b["star_valid"], 1.5)
    z = z - 0.22 * 1.5**2 * torque(o, z, b["stars"], fields["chi"], b["star_valid"], 1.5)
    rec.update(ray=ray, y=y, r=r, seed=seed, action=z)
    root = z
    for k in range(4):
        f = force(o, b, s, z, d0, fields["confidence"], fields["elastic"]) + 0.26 * (root - z)
        z = z + 0.69 * woodbury(o, b["wood"], f[None])[0]
        rec[f"force{k}"] = f
        rec["iter" + str(k)] = z
    rec["refine"] = local_refinement(o, b, s, z, d0)
    return {k: o.numpy(v).copy() for k, v in rec.items()}


def run(key, path):
    rows = []
    for name, task, seed, ex, bias in cases():
        if task != "A" or len(ex["X"]) < 128:
            continue
        for mode in ("initial", "fitted"):
            w = initialize(seed) if mode == "initial" else dict(np.load(path + "/fitted.npz"))

            def calc(device):
                o = setup(device)
                return trace(o, preprocess(o, ex), o.convert(w), bias)

            a = calc("metal")
            b = calc("mlx")
            err = {k: float(np.max(abs(a[k] - b[k])) / max(1.0e-15, np.max(abs(a[k])))) for k in a}
            cond = [float(np.linalg.cond(a[f"block{k}"])) for k in range(2)]
            print(
                name,
                mode,
                [round(z, 2) for z in cond],
                " ".join(k + "=%.2f" % (err[k] * 1.0e6) for k in err),
                flush=True,
            )
            rows.append(dict(name=name, mode=mode, condition=cond, error=err))
    record(key, dict(rows=rows))


if __name__ == "__main__":
    begin()
    run(sys.argv[1], sys.argv[2])
