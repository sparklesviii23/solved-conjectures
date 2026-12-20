# (c) 2026 Vlad-Andrei Pomirleanu
import sys, json
import numpy as np
from omega.runtime import setup
from omega.parity import compare
from omega2.model import initialize, preprocess, forward
from omega2.loss import loss


def capture(o, b, weights, y, prior):
    def fn(w):
        result = forward(o, w, b, prior, True)
        val = loss(o, b, result, y)
        result["index"] = o.cast(b["index"], o.i32)
        result["distances"] = o.xp.sqrt(
            ((result["X"][:, None] - result["X"][None]) ** 2).sum(-1) + 1e-8
        )
        return val, result

    w = o.convert(weights)
    if o.is_torch:
        for v in w.values():
            v.requires_grad_(True)
        val, out = fn(w)
        grads = dict(zip(w, o.xp.autograd.grad(val, list(w.values()))))
    else:
        (val, out), grads = o.xp.value_and_grad(fn)(w)
    all_values = {"loss": val, **out, **{"g_" + k: v for k, v in grads.items()}}
    o.finite(all_values)
    return {k: o.numpy(v).copy() for k, v in all_values.items()}


def run(engine, mode, repeats):
    o = setup(engine)
    archive = np.load("results/observations.npz")
    prior = json.load(open("protocol/prior.json"))["A"]
    rows = {}
    for seed, group in enumerate(("val", "challenge")):
        weights = (
            initialize(seed)
            if mode == "initial"
            else dict(np.load("results/fitted.npz"))
        )
        for n in (64, 128, 256):
            name = group + str(n)
            ex = {k: archive[name + "_" + k] for k in ("feats", "chords", "M", "X")}
            b = preprocess(o, ex)
            y = o.array(ex["X"])
            first = capture(o, b, weights, y, prior)
            path = f"results/{mode}_{name}.npz"
            if engine == "metal":
                np.savez(path, **first)
            report = compare(dict(np.load(path)), first)
            report["repeat"] = [
                compare(first, capture(o, b, weights, y, prior))["identical"]
                for _ in range(repeats - 1)
            ]
            rows[name] = report
            print(
                name,
                report["max_gradient"],
                report["failed_outputs"],
                report["failed_gradients"][:4],
                report["repeat"],
                flush=True,
            )
    with open(f"results/{mode}_{engine}.json", "w") as f:
        json.dump(rows, f, allow_nan=False)


if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2], int(sys.argv[3]))
