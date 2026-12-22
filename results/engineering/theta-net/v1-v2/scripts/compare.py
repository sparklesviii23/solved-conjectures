# (c) 2026 Vlad-Andrei Pomirleanu
"""Unrounded tensor-by-tensor comparison with independent local evidence."""

import hashlib, sys
from pathlib import Path
import numpy as np
from inputs import dataset, serialize, AUTHOR
from seal import save_weights
from theta.model import initialize, forward, preprocess
from theta.loss import loss, calibration
from theta.origami import distances
from theta.training import Solver
from omega.runtime import setup, info
from omega.parity import compare

ENGINES = ("metal", "mlx", "cpu")
MODES = ("initial", "fitted")
SIZES = (64, 128, 256, 600)
CASES = tuple(label + str(n) for label in ("val", "challenge") for n in SIZES) + (
    "D",
    "R1",
    "Scratch",
    "R2",
    "ribbon600",
    "duplex600",
)
TASKS = ("A", "D", "R1", "Scratch", "R2")


def cases():
    from scaledata import make_topology, node_features, ensemble
    from inputs import SETS

    for task in SETS:
        archive = dataset(task)
        bias = calibration(archive["train"])["logit"]
        if task != "A":
            probe = (
                0
                if task != "Scratch"
                else next(i for i, r in enumerate(archive["val"]) if len(r["feats"]) <= 85)
            )
            yield task, task, 0, archive["val"][probe], bias
            if task == "R1":
                from words import planted
                for seed,label in enumerate(("ribbon600","duplex600")):
                    word = planted(600,42+seed)
                    j = np.arange(600,dtype=np.float32)
                    word["X"] = np.column_stack((6*np.sin(.29*j),6*np.cos(.29*j),.02*j+seed))
                    yield label,task,seed,word,bias
            continue
        for seed, group in enumerate(("val", "challenge")):
            for n in SIZES:
                if n <= 256:
                    e = [r for r in archive["val"] if len(r["feats"]) == n][seed]
                else:
                    # Independent sparse probes use the public topology routine
                    # and a smooth synthetic coordinate field at an unseen order.
                    rng = np.random.default_rng([77, n, seed])
                    g = make_topology(n, rng)
                    j = np.arange(n, dtype=float)
                    y = np.column_stack(
                        [5 * np.sin(j * 0.29), 6 * np.cos(j * 0.17), 10 * np.sin(j * 0.043 + seed)]
                    )
                    e = dict(
                        N=n,
                        feats=node_features(g),
                        M=ensemble(g, 0, rng),
                        chords=g["chords"],
                        X=y.astype("f"),
                    )
                yield group + str(n), task, seed, e, bias


def capture(o, b, weights, y, prior, cfg=None):
    def objective(w):
        result = forward(o, w, b, prior, True,**({} if cfg is None else dict(cfg=cfg)))
        val = loss(o, b, result, y)
        if b["layout"].n > 512:
            from omega.ops import norm
            z = result["X"]
            result["distances"] = norm(o,z[:,None]-z[b["col"]],1.e-6)
            result["columns"] = o.cast(b["col"],o.i32)
        else:
            result["distances"] = distances(o, result["X"])
        result["edge_index"] = o.cast(b["nbr"] if "nbr" in b else o.ids(len(y)), o.i32)
        result["mask"] = o.cast(b["valid"], o.i32)
        return val, result

    w = o.convert(weights)
    if o.is_torch:
        for v in w.values():
            v.requires_grad_(True)
        val, out = objective(w)
        grads = dict(zip(w, o.xp.autograd.grad(val, list(w.values()))))
    else:
        (val, out), grads = o.xp.value_and_grad(objective)(w)
    values = {"loss": val, **out, **{"g_" + k: v for k, v in grads.items()}}
    o.finite(values)
    return {k: o.numpy(v).copy() for k, v in values.items()}


def signature(values):
    h = hashlib.sha256()
    for k, t in sorted(values.items()):
        h.update(k.encode() + str((t.dtype, t.shape)).encode() + t.tobytes())
    return h.hexdigest()


def fit(folder):
    o = setup("metal")
    training = {t: dataset(t)["train"] for t in TASKS}
    bias = {t: calibration(items)["logit"] for t, items in training.items()}
    solver = Solver(o, bias["A"], 0)
    rng = np.random.default_rng(413)
    record = []
    for step in range(160):
        task = TASKS[step % len(TASKS)]
        i = int(rng.integers(len(training[task])))
        ex = training[task][i]
        solver.prior = bias[task]
        val = solver.update(preprocess(o, ex, task), o.array(ex["X"]), 0.0002, rate=0.01)
        record.append([task, i, float(val.item())])
    o.finite(solver.ema)
    w = {k: o.numpy(v).copy() for k, v in solver.unravel(solver.ema).items()}
    save_weights(folder / "fitted.npz", w)
    (folder / "fit.json").write_text(
        serialize(
            dict(
                author=AUTHOR,
                info=info(o),
                prior=bias,
                steps=record,
                weights=signature(w),
                initial=signature(initialize(0)),
            )
        )
    )
    print("fit", len(record), signature(w), flush=True)


def run(folder, engine, mode, repeats=3):
    o = setup(engine)
    records = {}
    for name, task, seed, ex, prior in cases():
        weights = initialize(seed) if mode == "initial" else dict(np.load(folder / "fitted.npz"))
        b = preprocess(o, ex, task)
        y = o.array(ex["X"])
        first = capture(o, b, weights, y, prior)
        marks = [signature(first)]
        for _ in range(repeats - 1):
            marks.append(signature(capture(o, b, weights, y, prior)))
        path = folder / f"{mode}_{engine}_{name}.npz"
        save_weights(path, first)
        records[name] = dict(weights=signature(weights), signatures=marks)
        ref = dict(np.load(folder / f"{mode}_metal_{name}.npz"))
        result = compare(ref, first)
        print(
            engine,
            mode,
            name,
            round(result["max_gradient"] * 1.0e6, 3),
            result["failed_outputs"],
            result["failed_gradients"][:4],
            len(set(marks)),
            flush=True,
        )
    (folder / f"{mode}_{engine}.json").write_text(
        serialize(dict(author=AUTHOR, info=info(o), records=records))
    )


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(exist_ok=True, parents=True)
    if sys.argv[2] == "fit":
        fit(folder)
    else:
        for mode in MODES:
            run(folder, sys.argv[2], mode, int(sys.argv[3]))
