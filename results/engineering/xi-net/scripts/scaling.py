# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized forward and optimizer timings for a fixed scalar coordinate functional."""

import argparse, json, time
import numpy as np
from omega.runtime import setup, info, memory, reset_peak, read
from xi.model import initialize, preprocess, forward, count


def profile(engine, n, repeats=3, development=False):
    if not development:
        from release_gate import verify

        lock = verify()
    else:
        lock = None
    import scaledata

    o = setup(engine)
    xp = o.xp
    cuda = o.device == "cuda"
    if cuda:
        available = xp.cuda.get_device_properties(0).total_memory
        if n > 32768:
            if available < 65.0e9 or "A100" not in info(o)["device"]:
                raise ValueError("Insufficient device")
            xp.cuda.set_per_process_memory_fraction(64.9e9 / available)
    elif engine == "metal":
        if n > 32768:
            raise ValueError("Local order")
        xp.set_cache_limit(250000000)
    o.lean = False
    w = o.convert(initialize(0))
    bias = read("protocol/prior.json")["A"]
    result = dict(
        author="(c) 2026 Vlad-Andrei Pomirleanu",
        info=info(o),
        model="Xi-Net",
        N=n,
        seed=0,
        params=count(w),
        lock_sha256=lock,
        repeats=repeats,
        support=32,
        mode="eager",
    )

    def timed(fn):
        o.sync()
        start = time.perf_counter_ns()
        z = fn()
        o.sync(z)
        duration = time.perf_counter_ns() - start
        return z, duration

    ex = scaledata.make(n)
    b = preprocess(o, ex)
    o.sync(b["raw"])
    del b
    b, result["prep_ns"] = timed(lambda item=ex: preprocess(o, item))
    del ex

    def predict():
        if o.is_torch:
            with xp.no_grad():
                return forward(o, w, b, bias)["X"]
        return forward(o, w, b, bias)["X"]

    def phi(weights):
        return (forward(o, weights, b, bias, True)["X"] ** 2).mean()

    stage = "forward"
    try:
        x, warm = timed(predict)
        result["forward_warm_ns"] = warm
        o.finite(x)
        del x
        reset_peak(o)
        times = []
        for _ in range(repeats):
            x, t = timed(predict)
            times.append(t)
            checksum = float((x * x).mean().item())
            if not np.isfinite(checksum):
                raise FloatingPointError("Nonfinite coordinates")
            del x
        result.update(forward_ns=times, checksum=checksum, peak_bytes=memory(o))
        if cuda:
            result["reserved_bytes"] = xp.cuda.max_memory_reserved()
        stage = "update"
        if o.is_torch:
            for v in w.values():
                v.requires_grad_(True)
            opt = xp.optim.Adam(list(w.values()), lr=1.0e-4, fused=cuda)
        else:
            m = {k: v * 0 for k, v in w.items()}
            v = {k: x * 0 for k, x in w.items()}
        counter = 0

        def step():
            nonlocal counter
            counter += 1
            if o.is_torch:
                opt.zero_grad(set_to_none=True)
                val = phi(w)
                val.backward()
                opt.step()
                return val.detach()
            value, grads = xp.value_and_grad(phi)(w)
            for k, g in grads.items():
                m[k] = 0.9 * m[k] + 0.1 * g
                v[k] = 0.999 * v[k] + 0.001 * g * g
                w[k] = w[k] - 1.0e-4 * (m[k] / (1.0 - 0.9**counter)) / (
                    xp.sqrt(v[k] / (1.0 - 0.999**counter)) + 1.0e-8
                )
            xp.eval(value, w, m, v)
            return value

        z, warm = timed(step)
        result["update_warm_ns"] = warm
        o.finite(z, w)
        reset_peak(o)
        times = []
        losses = []
        for _ in range(repeats):
            z, elapsed = timed(step)
            times.append(elapsed)
            losses.append(float(z.item()))
        o.finite(w)
        result.update(step_ns=times, losses=losses, step_peak_bytes=memory(o), status="complete")
        if cuda:
            result["step_reserved_bytes"] = xp.cuda.max_memory_reserved()
    except Exception as exc:
        if not cuda or not isinstance(exc, xp.cuda.OutOfMemoryError):
            raise
        result.update(stage=stage, status="OOM", at_bytes=memory(o))
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("engine", choices=["cuda", "metal", "cpu", "mlx"])
    p.add_argument("n", type=int)
    p.add_argument("--repeats", type=int, default=3)
    p.add_argument("--development", action="store_true")
    print(json.dumps(profile(**vars(p.parse_args())), allow_nan=False))
