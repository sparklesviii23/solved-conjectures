# (c) 2026 Vlad-Andrei Pomirleanu
"""Synchronized local measurements on the fixed graph series."""

import time
import numpy as np
from statistics import median
from omega.runtime import info, memory, reset_peak
from inputs import AUTHOR, read
from register import CRITERIA, CALIBRATION, THETA, ORDERS, criteria, prior
from theta.model import preprocess
from theta.training import Solver
from extreme import make
from seal import save_weights
from protect import digest
from compare import signature


def fields(o,outputs):
    """Cover the dtype, shape and ordered bytes of every model output after synchronization."""
    return {name:signature({name:o.numpy(value)}) for name,value in sorted(outputs.items())}


def repeat(o,outputs,record):
    current = fields(o,outputs)
    if "output_digests" in record and record["output_digests"]!=current:
        raise ValueError("Nonrepeating output")
    record["output_digests"] = current
    record["matching_outputs"] = record.get("matching_outputs",0)+1


def profile(o, n, lock, folder, dev=False):
    if n not in ORDERS:
        raise ValueError("Unregistered order")
    config = criteria() if dev else read(CRITERIA)
    xp = o.xp
    xp.set_cache_limit(config["scale_cache_bytes"])
    repeats = 1 if dev else config["checks_per_point"]
    bias = (prior() if dev else read(CALIBRATION))["by_task"]["A"]["logit"]
    tr = Solver(o, bias, 0)
    ex = make(n)
    out = dict(
        author=AUTHOR,
        info=info(o),
        n=n,
        method=THETA,
        seed=0,
        params=tr.params,
        lock=lock,
        warmup=config["warmup"],
        repeats=repeats,
        mode="stream",
        status="complete",
    )

    def elapsed(fn):
        o.sync()
        start = time.perf_counter_ns()
        z = fn()
        if isinstance(z,dict) and "wood" in z:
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
        return tr.predict(b)

    # The scaling input has no external labels. Fit an analytic, independent
    # helix to exercise the supervised loss, gradient clipping and both moments.
    phase = np.arange(n, dtype=float)
    y = o.array(
        np.column_stack(
            (5 * np.sin(0.29 * phase), 6 * np.cos(0.17 * phase), 10 * np.sin(0.043 * phase))
        ).astype("f")
    )
    o.sync(y)

    def optimizer():
        return tr.update(b, y, 0.0001)

    phases = [("forward",coordinates)]
    if n<=131072:
        phases.append(("step",optimizer))
    saved = None
    for name, fn in phases:
        z, out[name + "_warm_ns"] = elapsed(fn)
        o.finite(z)
        if name=="forward":
            repeat(o,z,out)
        del z
        reset_peak(o)
        times = []
        values = []
        for _ in range(repeats):
            z, dt = elapsed(fn)
            times.append(dt)
            o.finite(z)
            values.append(float((z["X"]**2).mean().item()) if name=="forward" else float(z.item()))
            if name=="forward":
                repeat(o,z,out)
                current = o.numpy(z["X"]).copy()
                if saved is not None and current.tobytes()!=saved.tobytes():
                    raise ValueError("Nonrepeating coordinates")
                saved = current
            del z
        out[name + "_ns"] = times
        out[name + "_values"] = values
        out[name + "_peak_bytes"] = int(memory(o))
        if name == "forward" and len(set(values)) != 1:
            raise ValueError("Nonrepeating forward")
        print(n, name, round(median(times) / 1.0e6, 3), out[name + "_peak_bytes"], flush=True)
    archive = folder/"prediction.npz"
    save_weights(archive,{"X":saved})
    out["prediction"] = digest(archive)
    out["coordinates"] = signature({"X":saved})
    out["updates"] = tr.step
    o.finite(tr.w, tr.m, tr.v, tr.ema)
    return out

def ribbon(o,n,lock,folder,dev=False):
    from register import RIBBONS
    from words import planted
    from theta.sparse_origami import exclusions
    from theta.partition import inside
    from theta.ribbon import decompose
    if n not in RIBBONS:
        raise ValueError("Unregistered order")
    config = criteria() if dev else read(CRITERIA)
    o.xp.set_cache_limit(config["scale_cache_bytes"])
    repeats = 1 if dev else config["checks_per_point"]
    bias = read(CALIBRATION)["by_task"]["R1"]["logit"]
    tr = Solver(o,bias,0)
    word = planted(n)
    out = dict(author=AUTHOR,info=info(o),n=n,method=THETA,seed=0,params=tr.params,
               lock=lock,warmup=config["warmup"],repeats=repeats,mode="ribbon",
               status="complete",word=signature({"feats":word["feats"]}),
               forward_ns=[],forward_values=[],details=[],preparation_ns=[])
    saved = None
    for t in range(repeats+1):
        o.sync()
        if t==1:
            reset_peak(o)
        start = time.perf_counter_ns()
        b = preprocess(o,word,"R1")
        o.sync(*[v for v in b.values() if isinstance(v,o.xp.array)],b["wood"])
        prepared = time.perf_counter_ns()
        result = tr.predict(b)
        o.sync(result)
        elapsed = time.perf_counter_ns()-start
        o.finite(result)
        repeat(o,result,out)
        arrays = {k:o.numpy(result[k]).copy() for k in ("X","sheets","E")}
        if saved is not None and any(saved[k].tobytes()!=z.tobytes() for k,z in arrays.items()):
            raise ValueError("Sheet reproducibility")
        saved = arrays
        if t==0:
            out["forward_warm_ns"] = elapsed
        else:
            out["preparation_ns"].append(prepared-start)
            out["forward_ns"].append(elapsed)
            out["forward_values"].append(float((arrays["X"]**2).mean()))
            out["details"].append(sheet_record(arrays))
        out["slots"] = b["layout"].slots
        del result,b
    out["forward_peak_bytes"] = int(memory(o))
    part = inside(word["feats"].argmax(1))
    out["topology"] = dict(genus=int(decompose(part.mates).genus),span=int(part.mates[0]),
                           statistics=part.statistics,duplex=int((part.mates[:18]==n-55-np.arange(18)).sum()))
    archive = folder/"prediction.npz"
    save_weights(archive,saved)
    out["prediction"] = digest(archive)
    out["coordinates"] = signature(saved)
    print(n,"forward",round(median(out["forward_ns"])/1.e6,3),out["forward_peak_bytes"],flush=True)
    return out


def sheet_record(arrays):
    from theta.sparse_origami import exclusions
    t = int(arrays["E"].argmin())
    x = arrays["sheets"]
    if not np.array_equal(x[t],arrays["X"]):
        raise ValueError("Incorrect sheet")
    stats = exclusions(x)[2]
    d = np.linalg.norm(x[:,0].astype(float)-x[:,-1],axis=1)
    n = len(x[t])
    return dict(sheet=t,distances=d.tolist(),contact=bool(d[t]<8.),clashes=stats[:,0].tolist(),
                cells=stats[:,1].tolist(),clash_fraction=float(stats[t,0]/n),
                pair_fraction=float(stats[t,0]/((n-1)*(n-2)/2)))

