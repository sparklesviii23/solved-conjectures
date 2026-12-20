"""Paired CPU and Metal directional sensitivity controls on validation examples."""

import sys
from pathlib import Path

import numpy as np

from omega.data import prepare
from omega.model import Config, forward, initialize
from omega.objective import components
from omega.parity import compare
from omega.runtime import load, setup, write


def trace(o, b, ref, ex, cfg):
    inp = o.convert(b)
    w = o.convert(ref)
    y = o.array(ex["X"])
    results = {}

    def f(params):
        return components(o, inp, forward(o, params, inp, cfg), y, cfg)

    keys = ["distance", "pair", "contact", "rigid", "frame", "volume"]
    if o.is_torch:
        for v in w.values():
            v.requires_grad_(True)
        terms = f(w)
        for k in keys:
            g = o.xp.autograd.grad(terms[k], list(w.values()), retain_graph=True, allow_unused=True)
            results[k] = {"g_" + a: o.numpy(t).copy() for a, t in zip(w, g) if t is not None}
    else:
        for k in keys:
            val, g = o.xp.value_and_grad(lambda p, k=k: f(p)[k])(w)
            o.finite(val, g)
            results[k] = {"g_" + a: o.numpy(t).copy() for a, t in g.items()}
    return results


def main():
    data = load("A")["val"]
    out = {}
    cfg = Config()
    for n in (64, 128, 256):
        ex = next(i for i in data if i["N"] == n)
        b = prepare(ex, "A", cfg)
        ref = initialize(cfg, 0)
        a = trace(setup("metal"), b, ref, ex, cfg)
        d = trace(setup("cpu"), b, ref, ex, cfg)
        rows = {}
        for k, r in d.items():
            v = compare({l: a[k][l] for l in r}, r)
            top = sorted(v["gradients"].items(), key=lambda x: -(x[1] or 0))[:2]
            norms = {l: float(np.max(abs(t))) for l, t in r.items()}
            rows[k] = dict(comparison=v, absolute=norms)
            print(
                n,
                k,
                top,
                "metric",
                norms.get("g_metric"),
                "screw",
                norms.get("g_screw"),
                flush=True,
            )
        out[n] = rows
        write(Path("results/dev") / (sys.argv[1] + ".json"), out)


if __name__ == "__main__":
    main()
