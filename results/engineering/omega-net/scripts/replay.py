"""Replay the numerical comparison on the bundled generated examples."""

import argparse
import hashlib
from pathlib import Path

import numpy as np
from collect import PLAN, ROOT, read, require
from lock import digest, verify

from omega.config import Config
from omega.data import prepare
from omega.model import initialize
from omega.parity import capture, compare
from omega.runtime import info, setup


def replay(engine, cohorts, fitted=False):
    cfg = Config()
    directory = Path("references")
    spec = read(PLAN / "acceptance.json")["parity"]
    cert = read(ROOT / "certificate.json")
    require(cert["lock"] == verify(), "current implementation")
    path = directory / "observations.npz"
    require(digest(path) == cert["observations"]["sha256"], "input digest")
    records = ROOT / ("locked-fit-m4" if fitted else "locked-m4")
    checksums = read(records / "manifest.json")["references"]
    if fitted:
        import sys

        sys.path.insert(0, str(Path("example").resolve()))
        from weights import load_weights

        meta = read("example/fit.json")
        directory = Path("example/references")
    o = setup(engine)
    print(info(o))
    passed = True
    with np.load(path, allow_pickle=False) as examples:
        for cohort in cohorts:
            reference = read(records / (cohort + ".json"))["payload"]
            prefix = "val" if cohort == "parity" else "challenge"
            w = initialize(cfg, reference["seed"])
            if fitted:
                w = load_weights(w, "example/weights.npz", meta["sha256"])
            h = hashlib.sha256(b"".join(v.tobytes() for v in w.values())).hexdigest()
            require(h == reference["weights_sha256"], "weight array digest")
            for n in spec["order"]:
                name = prefix + str(n)
                f = directory / (name + ".npz")
                require(digest(f) == checksums[f.name], "output digest")
                features = {k: examples[name + "_" + k] for k in ("M", "chords", "feats")}
                x = o.convert(prepare(features, "A", cfg))
                y = o.array(examples[name + "_X"])
                first = capture(o, x, w, y, cfg)
                with np.load(f, allow_pickle=False) as arrays:
                    base = {k: arrays[k] for k in arrays.files if k != "key"}
                result = compare(base, first)
                repeats = [
                    compare(first, capture(o, x, w, y, cfg)) for _ in range(spec["repeats"] - 1)
                ]
                matched = all(v["identical"] for v in repeats)
                passed = passed and matched and result["pass_strict"]
                print(
                    name,
                    "max output",
                    max(v for v in result["outputs"].values() if v is not None),
                    "max derivative",
                    result["max_gradient"],
                    "same repeat bytes",
                    matched,
                    "failed outputs",
                    result["failed_outputs"],
                    "failed derivatives",
                    result["failed_gradients"],
                    flush=True,
                )
    return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", choices=("cpu", "cuda", "metal", "mlx"), default="cpu")
    parser.add_argument("--cohort", choices=("parity", "challenge", "both"), default="both")
    parser.add_argument("--fitted", action="store_true")
    args = parser.parse_args()
    modes = ("parity", "challenge") if args.cohort == "both" else (args.cohort,)
    if not replay(args.engine, modes, args.fitted):
        raise SystemExit(1)
