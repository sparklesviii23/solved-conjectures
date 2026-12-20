# (c) 2026 Vlad-Andrei Pomirleanu
"""Sequential fixed-duration training with the archived score definitions."""

import argparse
import json
import time
import hashlib

import numpy as np

from omega.runtime import info, load, memory, read, reset_peak, setup
from omega.scoring import dmat, score
from .training import Trainer


def diagnostics(task, x, e):
    if task == "D":
        return {}
    # Distinguish the effect of proper rotation from a general orthogonal fit.
    y = e["X"].astype(float)
    y -= y.mean(0)
    z = x.astype(float)
    z -= z.mean(0)
    u, _, v = np.linalg.svd(z.T @ y)
    rot = u @ v
    out = dict(
        orthogonal_rmsd=float(np.sqrt(((z @ rot - y) ** 2).sum(1).mean())),
        reflected=bool(np.linalg.det(rot) < 0),
    )
    if task == "R1":
        out["called"] = int(np.triu(dmat(x) < 8, 12).sum())
    return out


def evaluate(tr, examples):
    out = []
    o = tr.o
    for e in examples:
        start = time.perf_counter_ns()
        b = tr.batch(e)
        o.sync(b["raw"])
        tick = time.perf_counter_ns()
        result=tr.predict(b)
        x=o.numpy(result["X"])[:e["N"]]
        energies=o.numpy(result["E"]) if 'E' in result else np.array([])
        winner=int(energies.argmin()) if energies.size else None
        elapsed = time.perf_counter_ns() - tick
        row = score(tr.task, x, e)
        if not np.isfinite(list(row.values())).all():
            raise FloatingPointError("Invalid metric")
        row.update(diagnostics(tr.task, x, e))
        row.update(energies=energies.tolist(),sheet=winner)
        if tr.task=="R1":
            row.update(input_digest=hashlib.sha256(b"".join(np.ascontiguousarray(e[k]).tobytes() for k in ("feats","M","chords"))).hexdigest(),
                       eligible=int(np.triu(np.ones((len(x),len(x))),12).sum()),false_positive=row["called"]-row["hits"])
        row.update(N=e["N"], latency_ms=elapsed / 1e6, prep_ms=(tick - start) / 1e6)
        out.append(row)
        del x, b
    return out


def interventions(tr, samples):
    """Fixed weights and validation inputs. Change one inference switch at a time."""
    out={"full":evaluate(tr,samples)}
    try:
        for name in ("schur","sink","sheets","chiral","pad"):
            tr.flags={name:False}
            out["omit_"+name]=evaluate(tr,samples)
    finally:
        tr.flags={}
    return out


def run(device, task, seed, smoke=False, development=0.0, save=None, controls=False, holdout=None):
    if smoke and development:
        raise ValueError("Select one development mode")
    if not (smoke or development):
        from release_gate import verify
        verify()
    o = setup(device)
    if holdout and not smoke:
        import pickle
        from pathlib import Path
        raw=Path(".cache/holdout.pkl").read_bytes()
        meta=read("results/holdout.json")
        if not meta["overlap"] or hashlib.sha256(raw).hexdigest()!=meta["sha256"]:raise ValueError("holdout")
        data=pickle.loads(raw)
    else:data=load(task)
    spec = read("protocol/design.json")
    rng = np.random.default_rng(seed)
    if holdout in ("Dense","Pairmixer","Omega-Net"):
        from .controls import PairControl,Original
        tr=Original(o,task,seed) if holdout=="Omega-Net" else PairControl(o,task,seed,holdout)
    else:tr=Trainer(o,task,seed,data["train"])

    def subset(split):
        rows = data[split]
        return sorted(rows, key=lambda e: -e["N"])[:2] if smoke else rows

    budget = 0.2 if smoke else development or spec["budgets"][task]
    elapsed = last = prep = 0.0
    key = {"R2": "mae", "D": "dist"}.get(task, "agreement")
    best = -np.inf
    trace = []
    steps = 0
    costs = []
    worst = 0.0
    start = time.monotonic()
    reset_peak(o)
    train = subset("train")
    while elapsed < budget:
        tick = time.perf_counter_ns()
        ex = train[rng.integers(len(train))]
        b = tr.batch(ex)
        y=o.array(np.pad(ex["X"],((0,len(b["raw"])-ex["N"]),(0,0))))
        o.sync(b["raw"],y)
        ready = time.perf_counter_ns()
        prep += (ready - tick) * 1e-9
        lr = (
            0.001
            * min(1, (steps + 1) / 100)
            * (0.05 + 0.475 * (1 + np.cos(np.pi * elapsed / budget)))
        )
        value = tr.update(b, y, float(lr))
        o.sync(value)
        seconds = (time.perf_counter_ns() - ready) * 1e-9
        elapsed += seconds
        costs.append((int(ex["N"]), seconds * 1e3))
        worst = max(worst, seconds)
        steps += 1
        del b, y
        if elapsed - last >= min(90, budget / 3) or elapsed >= budget:
            last = elapsed
            saved = tr.snapshot()
            tr.restore(tr.snapshot(ema=True))
            rows = evaluate(tr, subset("val"))
            objective = float(np.mean([r[key] for r in rows]))
            trace.append(
                dict(step=steps, train_s=elapsed, objective=objective, loss=float(value.item()))
            )
            val = objective if key == "agreement" else -objective
            if val > best:
                best = val
                best_step = steps
                state = tr.snapshot()
            tr.restore(saved)
            del saved
    peak = memory(o)
    reserved = o.xp.cuda.max_memory_reserved() if o.device == "cuda" else None
    tr.restore(state)
    if save:
        np.savez(save, **{k: o.numpy(v) for k, v in state.items()})
    probes = interventions(tr, subset("val")) if controls and task != "D" else {}
    split = "val" if smoke or development else "test"
    rows = evaluate(tr, subset(split))
    step_times = np.array([v for _, v in costs])
    timings = dict(
        p50_ms=float(np.median(step_times)),
        p95_ms=float(np.quantile(step_times, 0.95)),
        mean_ms=float(step_times.mean()),
        by_order={},
    )
    for n in sorted(set(k for k, _ in costs)):
        times = np.array([v for k, v in costs if k == n])
        timings["by_order"][str(n)] = dict(
            count=len(times),
            p50_ms=float(np.median(times)),
            p95_ms=float(np.quantile(times, 0.95)),
            mean_ms=float(times.mean()),
        )
    return dict(
        info=info(o),
        task=task,
        model=holdout or "Omega2-Net",holdout=bool(holdout),
        seed=seed,
        params=tr.params,
        timings=timings,
        seconds=elapsed,
        budget=budget,
        steps=steps,
        prep_seconds=prep,
        graph_replays=tr.replays,
        graph_count=len(tr.bank.bank) if tr.bank else 0,
        worst_step_s=worst,
        wall_seconds=time.monotonic() - start,
        split=split,
        peak_mib=peak / 2**20 if peak is not None else None,
        reserved_mib=reserved / 2**20 if reserved is not None else None,
        selection_metric=key,
        validation=trace,
        best_step=best_step,
        validation_controls=probes,
        rows=rows,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("device")
    p.add_argument("task", choices=["A", "D", "R1", "R2"])
    p.add_argument("seed", type=int, choices=[0, 1, 2])
    p.add_argument("--holdout",choices=["Dense","Pairmixer","Omega-Net","Omega2-Net"])
    p.add_argument("--smoke", action="store_true")
    p.add_argument("--development", type=float, default=0.0)
    p.add_argument("--save")
    p.add_argument("--controls", action="store_true")
    print(json.dumps(run(**vars(p.parse_args())), allow_nan=False))
