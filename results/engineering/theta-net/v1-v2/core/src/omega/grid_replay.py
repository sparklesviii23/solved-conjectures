# (c) 2026 Vlad-Andrei Pomirleanu
"""Replay both parameter sets against the original Metal reference arrays."""

import argparse
import hashlib
import json
from dataclasses import asdict
from pathlib import Path

import numpy as np

from .config import Config
from .data import prepare
from .model import count, initialize
from .parity import capture, compare
from .runtime import info, memory, reset_peak, setup


def run(device, mode, cohort, folder=Path(".cache/references")):
    o = setup(device)
    cfg = Config()
    seed = int(cohort == "challenge")
    template = initialize(cfg, seed)
    if mode == "fitted":
        weights = {}
        with np.load(folder / "val64.npz", allow_pickle=False) as pack:
            for name, old in template.items():
                a = pack["w_" + name]
                if old.shape != a.shape or old.dtype != a.dtype or not np.isfinite(a).all():
                    raise ValueError("Invalid fitted parameter")
                weights[name] = a
    else:
        weights = template
    signature = hashlib.sha256(b"".join(v.tobytes() for v in weights.values())).hexdigest()
    rows = {}
    prefix = "challenge" if seed else "val"
    key = mode + "_"
    for n in (64, 128, 256):
        with np.load(folder / f"{prefix}{n}.npz", allow_pickle=False) as pack:
            obs = {k: pack["x_" + k] for k in ("feats", "M", "chords")}
            target = pack["x_X"]
            ref = {k[len(key) :]: pack[k] for k in pack.files if k.startswith(key)}
        b = o.convert(prepare(obs, "A", cfg))
        y = o.array(target)
        reset_peak(o)
        first = capture(o, b, weights, y, cfg)
        peak = memory(o)
        repeats = [compare(first, capture(o, b, weights, y, cfg)) for _ in range(2)]
        rows[n] = dict(
            loss=float(first["loss"]), peak_bytes=peak, repeats=repeats, cross=compare(ref, first)
        )
    return dict(
        info=info(o),
        weights_sha256=signature,
        params=count(weights),
        config=asdict(cfg),
        seed=seed,
        validation_index=seed,
        threshold=1e-5,
        rows=rows,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("device", choices=("cpu", "cuda", "metal"))
    p.add_argument("mode", choices=("initialized", "fitted"))
    p.add_argument("cohort", choices=("parity", "challenge"))
    print(json.dumps(run(**vars(p.parse_args())), allow_nan=False))
