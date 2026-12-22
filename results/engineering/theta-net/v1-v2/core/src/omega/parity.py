# (c) 2026 Vlad-Andrei Pomirleanu
"""Same-weight cross-device checks with repeat controls. Vlad-Andrei Pomirleanu."""

import argparse
import hashlib
import json
from dataclasses import asdict, replace
from pathlib import Path

import numpy as np

from .config import Config
from .data import prepare
from .model import count, forward, initialize
from .objective import loss, target
from .runtime import info, load, memory, reset_peak, setup


def capture(o, b, weights, y, cfg):
    def objective(w):
        result = forward(o, w, b, cfg)
        value = loss(o, b, result, y, cfg)
        keep = {k: result[k] for k in ("X", "initial", "d", "chi", "positions") if k in result}
        keep["distances"] = target(o, result["X"])
        keep["logits"] = result["proposals"]["logits"]
        keep["edge_index"] = o.cast(result["index"], o.i32)
        keep["edge_mask"] = o.cast(result["mask"], o.i32)
        keep["candidate_index"] = o.cast(result["proposals"]["index"], o.i32)
        keep["candidate_mask"] = o.cast(result["proposals"]["allowed"], o.i32)
        return value, keep

    w = o.convert(weights)
    if o.is_torch:
        for v in w.values():
            v.requires_grad_(True)
        val, out = objective(w)
        gs = o.xp.autograd.grad(val, list(w.values()))
        grads = dict(zip(w, gs))
    else:
        (val, out), grads = o.xp.value_and_grad(objective)(w)
    tensors = {"loss": val, **out, **{"g_" + k: v for k, v in grads.items()}}
    o.finite(tensors)
    return {k: o.numpy(v).copy() for k, v in tensors.items()}


def compare(ref, new):
    if set(ref) != set(new):
        raise ValueError("Output keys differ")
    errors = {}
    same = {}
    for key in ref:
        a, b = ref[key], new[key]
        if a.shape != b.shape or not np.isfinite(a).all() or not np.isfinite(b).all():
            raise ValueError(key)
        scale = float(np.max(np.abs(a)))
        diff = float(np.max(np.abs(a.astype(np.float64) - b)))
        same[key] = a.tobytes() == b.tobytes()
        if np.issubdtype(a.dtype, np.integer):
            errors[key] = 0.0 if np.array_equal(a, b) else 1.0
        else:
            errors[key] = diff / scale if scale else (0.0 if diff == 0 else None)
    grads = {k[2:]: v for k, v in errors.items() if k.startswith("g_")}
    outputs = {k: v for k, v in errors.items() if not k.startswith("g_")}
    failed = lambda values: [k for k, v in values.items() if v is None or v >= 1e-5]
    return dict(
        outputs=outputs,
        gradients=grads,
        max_gradient=max((x for x in grads.values() if x is not None), default=None),
        failed_gradients=failed(grads),
        failed_outputs=failed(outputs),
        identical=all(same.values()),
        different=[k for k in same if not same[k]],
        pass_strict=not (failed(grads) or failed(outputs)),
    )


def run(device, mode, folder, repeat=3, reference_qr=False, challenge=False):
    o = setup(device)
    cfg = replace(Config(), reference_qr=reference_qr)
    seed = 1 if challenge else 0
    weights = initialize(cfg, seed)
    digest = hashlib.sha256(b"".join(v.tobytes() for v in weights.values())).hexdigest()
    config = asdict(cfg)
    config.pop("reference_qr")
    key = hashlib.sha256(json.dumps(config, sort_keys=True).encode() + digest.encode()).hexdigest()
    data = load("A")["val"]
    out = dict(
        info=info(o),
        weights_sha256=digest,
        params=count(weights),
        config=asdict(cfg),
        threshold=1e-5,
        seed=seed,
        validation_index=seed,
        rows={},
    )
    folder = Path(folder)
    for n in (64, 128, 256):
        ex = [v for v in data if v["N"] == n][seed]
        batch = o.convert(prepare(ex, "A", cfg))
        y = o.array(ex["X"])
        reset_peak(o)
        first = capture(o, batch, weights, y, cfg)
        row = dict(peak_bytes=memory(o), loss=float(first["loss"]), repeats=[])
        for _ in range(repeat - 1):
            row["repeats"].append(compare(first, capture(o, batch, weights, y, cfg)))
        path = folder / (f"challenge{n}.npz" if challenge else f"val{n}.npz")
        if mode == "save":
            folder.mkdir(parents=True, exist_ok=True)
            np.savez(path, **first, key=np.array(key))
        elif mode == "compare":
            with np.load(path, allow_pickle=False) as arrays:
                if str(arrays["key"]) != key:
                    raise ValueError("Reference config or weights differ")
                row["cross"] = compare({k: arrays[k] for k in arrays.files if k != "key"}, first)
        out["rows"][str(n)] = row
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("device")
    p.add_argument("mode", choices=("save", "compare", "repeat", "word", "initialized", "fitted"))
    p.add_argument("--folder", default=".cache/references")
    p.add_argument("--repeat", type=int, default=3)
    p.add_argument("--challenge", action="store_true")
    p.add_argument("--reference-qr", action="store_true")
    args = p.parse_args()
    if args.mode == "word":
        from .grid_word import measure
        result = measure(args.device)
    elif args.mode in ("initialized", "fitted"):
        from .grid_replay import run as bundled
        result = bundled(args.device, args.mode, "challenge" if args.challenge else "parity", Path(args.folder))
    else:
        result = run(**vars(args))
    print(json.dumps(result, allow_nan=False))
