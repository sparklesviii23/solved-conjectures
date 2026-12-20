# (c) 2026 Vlad-Andrei Pomirleanu
"""One model and one size per process. Forward and optimizer peaks are separate."""

import argparse
import json
import time
from dataclasses import replace

import numpy as np

from omega2.model import initialize, preprocess, forward, count
from omega.data import fixture
from omega.runtime import read,info, memory, reset_peak, setup



def run(device, n, task="A", steps=1, dry=False, tape=False):
    o = setup(device)
    w=o.convert(initialize(0))
    bias=read("protocol/prior.json")[task]
    def predict(b):
        if o.is_torch:
            with o.xp.no_grad():
                return forward(o,w,b,bias)["X"]
        return forward(o,w,b,bias)["X"]
    out = dict(
        info=info(o),
        model="Omega2-Net",
        N=n,
        slots=min(n,56),
        dense=False,
        params=count(w),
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

        b = preprocess(o,example,task)
        o.sync(b["raw"])
        del b
        b, out["prep_ms"] = timed(lambda: preprocess(o,example,task))
        stage = "forward"
        x = predict(b)
        o.sync(x)
        del x
        reset_peak(o)
        x, out["ms"] = timed(lambda: predict(b))
        out["peak_bytes"] = memory(o)
        if device == "cuda":
            out["forward_reserved_bytes"] = o.xp.cuda.max_memory_reserved()
        del x
        if dry:
            return out | dict(status="forward only")
        stage = "step"
        if device == "metal" and n > 512:
            return out | dict(stage=stage, status="preflight limit")
        if o.is_torch:
            for x in w.values():x.requires_grad_(True)
            opt=o.xp.optim.Adam(list(w.values()),lr=1e-4,fused=device=="cuda")
        else:
            m={k:v*0 for k,v in w.items()}
            v={k:x*0 for k,x in w.items()}
        counter=0

        def step():
            nonlocal counter
            counter+=1
            def objective(weights):
                return (forward(o,weights,b,bias,True)["X"]**2).mean()
            if o.is_torch:
                opt.zero_grad(set_to_none=True)
                val=objective(w)
                val.backward()
                opt.step()
                return val.detach()
            val,g=o.xp.value_and_grad(objective)(w)
            for k in w:
                m[k]=.9*m[k]+.1*g[k]
                v[k]=.999*v[k]+.001*g[k]**2
                w[k]=w[k]-1e-4*(m[k]/(1-.9**counter))/(o.xp.sqrt(v[k]/(1-.999**counter))+1e-8)
            o.xp.eval(w,m,v)
            return val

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
