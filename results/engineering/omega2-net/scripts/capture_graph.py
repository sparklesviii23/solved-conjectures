# (c) 2026 Vlad-Andrei Pomirleanu
import json, time, numpy as np
from omega.runtime import setup
from omega.data import fixture
from omega2.model import preprocess, initialize
from omega2.graphs import GraphBank


def run():
    o = setup("cuda")
    t = o.xp
    w = o.convert(initialize())
    for x in w.values():
        x.requires_grad_(True)
    bank = GraphBank(o, w, -2.0)
    rows = []
    for n in (20, 31, 48, 57):
        b = preprocess(o, fixture(n, seed=n))
        y = o.array(
            np.random.default_rng(n).normal(size=(len(b["raw"]), 3)).astype("f")
        )
        expect, ref = bank.evaluate(b, y)
        value, grad = bank.step(b, y)
        t.cuda.synchronize()
        errors = [
            float((x - r).abs().max().item())
            for x, r in zip((value, *grad), (expect, *ref))
        ]
        if not np.isfinite(errors).all() or max(errors) >= 1e-6:
            raise ValueError(errors)
        row = dict(n=n, buckets=len(bank.bank), max_abs=max(errors))
        for mode, fn, iterations in [
            ("eager", bank.evaluate, 3),
            ("graph", bank.step, 11),
        ]:
            times = []
            for _ in range(iterations):
                start = time.perf_counter_ns()
                fn(b, y)
                t.cuda.synchronize()
                times.append((time.perf_counter_ns() - start) / 1e6)
            row[mode] = times
        rows.append(row)
    return rows


if __name__ == "__main__":
    print(json.dumps(run(), allow_nan=False))
