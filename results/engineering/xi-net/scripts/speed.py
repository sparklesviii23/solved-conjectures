# (c) 2026 Vlad-Andrei Pomirleanu
"""Transient synthetic controls. No archive is used."""

import json, sys, time
import numpy as np
from omega.runtime import setup, reset_peak, memory
from omega.data import fixture
from xi.model import forward
from xi.training import GraphBank, Step, pack, host


def run(shapes):
    o = setup("cuda")
    t = o.xp
    step = Step(o, 0, -1.0)
    out = []
    for n in shapes:
        e = fixture(n, seed=n)
        b = host(e)
        y = np.random.default_rng(n).normal(size=(n, 3)).astype("f")
        if n <= 512:
            z = pack(t, b, y, True)
            p = pack(t, b, None, True)
            bank = GraphBank(step, z.data.numel())
            first = bank.run(z, 0.0001)
            ref = bank.run(p)
            t.cuda.synchronize()
            x = ref["X"].clone()
            eager = bank.run(p, record=False)
            gap = (x - eager["X"]).abs().max().item()
            assert gap < 1.0e-6
            val = bank.run(z, 0.0001)
            o.finite(val, *step.vector.decode(step.vector.value).values())
            out.append(dict(n=n, gap=gap, objective=val.item(), peak=memory(o)))
            del bank, first, ref, x, eager
        else:
            h = o.convert(b)

            def objective(v):
                w = step.vector.decode(v)
                return (forward(o, w, h, -1.0, True)["X"] ** 2).mean()

            reset_peak(o)
            with t.no_grad():
                obj = objective(step.vector.value)
                t.cuda.synchronize()
                start = time.perf_counter_ns()
                obj = objective(step.vector.value)
                t.cuda.synchronize()
                elapsed = time.perf_counter_ns() - start
            peak = memory(o)
            val = objective(step.vector.value)
            g = t.autograd.grad(val, step.vector.value)[0]
            o.finite(g, val)
            out.append(
                dict(
                    n=n,
                    value=float(obj.item()),
                    grad=float(g.norm().item()),
                    elapsed=elapsed,
                    peak=peak,
                    reverse=memory(o),
                )
            )
    return out


if __name__ == "__main__":
    print(json.dumps(run(tuple(map(int, sys.argv[1:]))), allow_nan=False))
