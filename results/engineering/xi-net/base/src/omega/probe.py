# (c) 2026 Vlad-Andrei Pomirleanu
"""Fixed-shape CUDA replay for the small-order latency target."""

import argparse
import json
import time

import numpy as np

from .data import fixture
from .runtime import info, memory, reset_peak, setup
from .training import Trainer


def trial(n, task, replays):
    o = setup("cuda")
    t = o.xp
    tr = Trainer(o, task, 0)
    b = tr.batch(fixture(n, seed=41, task=task))
    opt = t.optim.Adam(tr.model.parameters(), lr=1e-4, capturable=True, fused=True)
    params = list(tr.model.parameters())

    def forward():
        with t.no_grad():
            return tr.model(b)["X"]

    def step():
        opt.zero_grad(set_to_none=True)
        x = tr.model(b)["X"]
        f = (x * x).mean()
        f.backward()
        g = t.nn.utils.clip_grad_norm_(params, 1.0)
        opt.step()
        # Use the same batched finite check as the streamed optimizer.
        with t.no_grad():
            magnitude = t.stack(t._foreach_norm(params, 2.0)).amax()
        return t.stack((f.detach(), g, magnitude))

    def capture(fn):
        side = t.cuda.Stream()
        side.wait_stream(t.cuda.current_stream())
        with t.cuda.stream(side):
            for _ in range(3):
                o.finite(fn())
        t.cuda.current_stream().wait_stream(side)
        graph = t.cuda.CUDAGraph()
        with t.cuda.graph(graph):
            result = fn()
        graph.replay()
        o.finite(result)
        times = []
        for _ in range(replays):
            o.sync()
            start = time.perf_counter_ns()
            graph.replay()
            o.sync()
            times.append((time.perf_counter_ns() - start) / 1e6)
            o.finite(result)
        return float(np.median(times)), times

    row = dict(
        info=info(o), N=n, task=task, params=tr.params, protocol="CUDA graph, resident input"
    )
    for mode, fn in [("forward", forward), ("step", step)]:
        try:
            reset_peak(o)
            elapsed, times = capture(fn)
            row[mode] = dict(median_ms=elapsed, times_ms=times, peak_bytes=memory(o))
        except Exception as exc:
            row[mode] = dict(error=str(exc)[:600])
            break
    return row


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("n", type=int)
    p.add_argument("task")
    p.add_argument("--replays", type=int, default=10)
    print(json.dumps(trial(**vars(p.parse_args())), allow_nan=False))
