# (c) 2026 Vlad-Andrei Pomirleanu
"""One model and one size per process. Forward and optimizer peaks are separate."""

import argparse
import json
import time
from dataclasses import replace

import numpy as np

from .config import Config
from .data import fixture
from .runtime import info, memory, reset_peak, setup
from .training import Trainer


def run(device, n, task="A", steps=1, dry=False, tape=False):
    o = setup(device)
    cfg = replace(Config(), reversible=not tape)
    tr = Trainer(o, task, 0, cfg)
    out = dict(
        info=info(o),
        model="Omega-Net",
        N=n,
        slots=cfg.layout(n).slots,
        dense=cfg.layout(n).dense,
        params=tr.params,
        task=task,
        full_tape=tape,
    )
    stage = "preprocessing"
    if device == "metal" and n > 32768:
        return out | dict(stage="forward", status="preflight limit")
    if n == 65536 and device == "cuda":
        available = o.xp.cuda.get_device_properties(0).total_memory
        if available < 65e9:
            return out | dict(stage="forward", status="preflight limit")
        o.xp.cuda.set_per_process_memory_fraction(64.9e9 / available)
    try:
        if n >= 256 and task == "A":
            import scaledata

            example = scaledata.make(n)
            out["input"] = "archived generator"
        else:
            example = fixture(n, seed=41, task=task)
            out["input"] = "shape control"

        def timed(f):
            o.sync()
            start = time.perf_counter_ns()
            y = f()
            o.sync(y)
            return y, (time.perf_counter_ns() - start) / 1e6

        b = tr.batch(example)
        o.sync(b["modes"])
        del b
        b, out["prep_ms"] = timed(lambda: tr.batch(example))
        stage = "forward"
        x = tr.predict(b)
        o.sync(x)
        del x
        reset_peak(o)
        x, out["ms"] = timed(lambda: tr.predict(b))
        out["peak_bytes"] = memory(o)
        if device == "cuda":
            out["forward_reserved_bytes"] = o.xp.cuda.max_memory_reserved()
        del x
        if dry:
            return out | dict(status="forward only")
        stage = "step"
        if device == "metal" and n > 512:
            return out | dict(stage=stage, status="preflight limit")
        tr.init_optimizer(ema=False)

        def step():
            return tr.update(b, None, 1e-4)

        timed(step)
        reset_peak(o)
        times = []
        for _ in range(steps):
            value, elapsed = timed(step)
            times.append(elapsed)
        out.update(
            step_ms=float(np.median(times)),
            step_times_ms=times,
            step_peak_bytes=memory(o),
            step_reserved_bytes=o.xp.cuda.max_memory_reserved() if device == "cuda" else None,
            status="complete",
            last_loss=float(value.item()),
        )
    except Exception as exc:
        status = "failed"
        if device == "cuda" and isinstance(exc, o.xp.cuda.OutOfMemoryError):
            status = "limit" if n == 65536 else "OOM"
        if device == "cuda":
            out["stop_peak_bytes"] = memory(o)
            out["stop_reserved_bytes"] = o.xp.cuda.max_memory_reserved()
        out.update(stage=stage, status=status, error=str(exc)[:400])
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("device")
    p.add_argument("n", type=int)
    p.add_argument("--task", default="A")
    p.add_argument("--steps", type=int, default=1)
    p.add_argument("--dry", action="store_true")
    p.add_argument("--tape", action="store_true")
    print(json.dumps(run(**vars(p.parse_args())), allow_nan=False))
