# (c) 2026 Vlad-Andrei Pomirleanu
"""Unrounded tensor-by-tensor comparison with independent local evidence."""

import hashlib, sys
from pathlib import Path
import numpy as np
from inputs import dataset, serialize, AUTHOR
from seal import save_weights
from sigma.model import initialize, forward, preprocess
from sigma.loss import loss, calibration
from sigma.origami import distances
from sigma.training import Solver
from omega.runtime import setup, info
from omega.parity import compare

ENGINES = ("metal", "mlx", "cpu")
MODES = ("initial", "fitted")
CASES = tuple(label + str(n) for label in ("val", "challenge") for n in (64, 128, 256))


def capture(o, b, weights, y, prior):
    def objective(w):
        result = forward(o, w, b, prior, True)
        val = loss(o, b, result, y)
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
    training = dataset("A")["train"]
    bias = calibration(training)["logit"]
    solver = Solver(o, bias, 0)
    rng = np.random.default_rng(413)
    record = []
    for i in rng.permutation(len(training))[:128]:
        ex = training[i]
        val = solver.update(preprocess(o, ex), o.array(ex["X"]), 0.0002, rate=0.01)
        record.append([int(i), float(val.item())])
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
    archive = dataset("A")
    prior = calibration(archive["train"])["logit"]
    records = {}
    for seed, group in enumerate(("val", "challenge")):
        weights = initialize(seed) if mode == "initial" else dict(np.load(folder / "fitted.npz"))
        for n in (64, 128, 256):
            name = group + str(n)
            ex = [e for e in archive["val"] if len(e["feats"]) == n][seed]
            b = preprocess(o, ex)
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
