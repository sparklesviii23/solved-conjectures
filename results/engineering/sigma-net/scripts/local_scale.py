# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized local measurements on the fixed graph series."""

import time
from statistics import median
from omega.runtime import info, memory, reset_peak
from inputs import AUTHOR, read
from plans import CRITERIA, CALIBRATION, SIGMA, ORDERS
from sigma.model import preprocess
from sigma.training import Solver
from scaledata import make


def profile(o, n, lock, dev=False):
    if n not in ORDERS:
        raise ValueError("Unregistered order")
    config = read(CRITERIA)
    xp = o.xp
    xp.set_cache_limit(config["scale_cache_bytes"])
    repeats = 1 if dev else config["checks_per_point"]
    bias = read(CALIBRATION)["by_task"]["A"]["logit"]
    tr = Solver(o, bias, 0)
    ex = make(n)
    out = dict(
        author=AUTHOR,
        info=info(o),
        n=n,
        method=SIGMA,
        seed=0,
        params=tr.params,
        lock=lock,
        warmup=config["warmup"],
        repeats=repeats,
        mode="eager",
        status="complete",
    )

    def elapsed(fn):
        o.sync()
        start = time.perf_counter_ns()
        z = fn()
        if isinstance(z, dict):
            o.sync(*[v for v in z.values() if isinstance(v, xp.array)], z["wood"])
        else:
            o.sync(z)
        return z, time.perf_counter_ns() - start

    def prepare():
        return preprocess(o, ex)

    b, out["prep_warm_ns"] = elapsed(prepare)
    out["slots"] = b["layout"].slots
    out["prep_ns"] = []
    for _ in range(repeats):
        del b
        b, t = elapsed(prepare)
        out["prep_ns"].append(t)

    def coordinates():
        return tr.predict(b)["X"]

    def optimizer():
        return tr.update(b, None, 0.0001)

    for name, fn in (("forward", coordinates), ("step", optimizer)):
        z, out[name + "_warm_ns"] = elapsed(fn)
        o.finite(z)
        del z
        reset_peak(o)
        times = []
        values = []
        for _ in range(repeats):
            z, dt = elapsed(fn)
            times.append(dt)
            o.finite(z)
            values.append(float((z * z).mean().item()) if name == "forward" else float(z.item()))
            del z
        out[name + "_ns"] = times
        out[name + "_values"] = values
        out[name + "_peak_bytes"] = int(memory(o))
        if name == "forward" and len(set(values)) != 1:
            raise ValueError("Nonrepeating forward")
        print(n, name, round(median(times) / 1.0e6, 3), out[name + "_peak_bytes"], flush=True)
    o.finite(tr.w, tr.m, tr.v, tr.ema)
    return out
