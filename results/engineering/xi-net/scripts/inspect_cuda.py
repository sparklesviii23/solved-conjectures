# (c) 2026 Vlad-Andrei Pomirleanu
"""Identify graph breaks and tile dependencies on fixed synthetic cases."""

import traceback
import json
import sys
import collections
from duality import example
from xi.training import GraphBank, Step, pack, host, initialize
import xi.trunk as tr
import xi.junction as jt
import xi.model as mod
from omega.runtime import setup
import numpy as np


def probe(o, n):
    import torch
    from torch.utils._python_dispatch import TorchDispatchMode

    history = collections.deque(maxlen=12)

    class Trace(TorchDispatchMode):
        def __torch_dispatch__(self, func, types, args=(), kwargs=None):
            history.append(str(func))
            return func(*args, **(kwargs or {}))

    ex = example(n)
    packet = pack(torch, host(ex), ex["X"], True)
    step = Step(o, 0, -1.0)
    bank = GraphBank(step, len(packet.data))
    try:
        with Trace():
            bank.capture(packet)
        return "ok"
    except Exception:
        return [list(history), traceback.format_exc()[:2700]]


def trace(o, n):
    weights = o.convert(initialize())
    keep = []
    hooks = [
        (tr, "opm"),
        (tr, "initial_state"),
        (tr, "stage"),
        (jt, "tropical"),
        (tr, "update"),
        (mod, "trunk"),
        (mod, "prior_metric"),
        (mod, "spectral"),
        (mod, "cartan"),
        (mod, "refinement"),
    ]
    for obj, function in hooks:
        old = getattr(obj, function)

        def wrap(*args, old=old, fn=function, **kw):
            z = old(*args, **kw)
            xs = z if isinstance(z, tuple) else (z,)
            keep.append((fn, tuple(x for x in xs if hasattr(x, "shape"))))
            return z

        setattr(obj, function, wrap)
    ex = example(n)

    def run(pad):
        keep.clear()
        mod.forward(o, weights, o.convert(host(ex, pad=pad)), -1.0, True)
        return [(key + str(j), o.numpy(a)) for key, v in keep for j, a in enumerate(v)]

    x = run(False)
    y = run(True)
    rows = []
    for (key, a), (_, b) in zip(x, y, strict=True):
        tgt = b[tuple(slice(q) for q in a.shape)]
        if not np.array_equal(a, tgt):
            rows.append((key, float(abs(a - tgt).max())))
    return rows


if __name__ == "__main__":
    o = setup("cuda")
    if len(sys.argv) > 1:
        print(json.dumps(probe(o, int(sys.argv[1]))))
    else:
        print(json.dumps(trace(o, 81)))
