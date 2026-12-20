# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized graph timing including the input copy, Adam and moving mean."""

import json, time, sys
import numpy as np
from omega.runtime import setup, info, memory
from omega.data import fixture
from xi.observations import host
from xi.training import GraphBank, Step, pack


def run(sizes=(20, 48)):
    o = setup("cuda")
    t = o.xp
    packets = []
    for n in sizes:
        task = "R2" if n <= 32 else "R1" if n <= 64 else "A"
        y = np.random.default_rng(n).normal(size=(n, 3)).astype("f")
        b = host(fixture(n, seed=n, task=task), task)
        packets.append(pack(t, b, y, True))
    step = Step(o, 0, -2.0)
    bank = GraphBank(step, max(p.data.numel() for p in packets))
    rows = []
    for n, packet in zip(sizes, packets, strict=True):
        bank.capture(packet)
        original = (step.vector.value, step.ema, step.first, step.second)

        def snapshot():
            return [x.detach().clone() for x in original]

        refs = snapshot()
        i = step.iterations
        expected = bank.run(packet, 0.0001, False).clone()
        after = snapshot()
        with t.no_grad():
            for dst, src in zip(original, refs, strict=True):
                dst.copy_(src)
        step.iterations = i
        observed = bank.run(packet, 0.0001)
        errors = [
            float((x - r).abs().max().item())
            for x, r in zip((observed, *original), (expected, *after), strict=True)
        ]
        row = dict(
            n=n,
            bucket=next(v[2][0] for v in packet.layout if v[0] == "raw"),
            task=packet.task,
            buckets=len(bank.bank),
            max_abs=max(errors),
            checks=errors,
        )
        del refs, after
        for mode, record, repeats in [("eager", False, 5), ("graph", True, 41)]:
            times = []
            for _ in range(repeats):
                t.cuda.synchronize()
                start = time.perf_counter_ns()
                obj = bank.run(packet, 0.0001, record)
                t.cuda.synchronize()
                times.append(time.perf_counter_ns() - start)
            row[mode + "_ns"] = times
            row[mode + "_ms"] = float(np.median(times) * 1e-6)
            o.finite(obj, *original)
        row["peak_bytes"] = memory(o)
        rows.append(row)
    return dict(rows=rows, device=info(o), parameters=step.params, arena_bytes=len(bank.arena))


if __name__ == "__main__":
    print(json.dumps(run(tuple(map(int, sys.argv[1:])) or (20, 48)), allow_nan=False))
