"""Return coordinates from the fitted A example. No target is required."""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from collect import read, require
from lock import digest, verify

from omega.config import Config
from omega.model import initialize
from omega.runtime import setup
from omega.training import Trainer

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "example"))
from weights import load_weights


def predict(engine, source, sample, output):
    rec = read("example/fit.json")
    require(verify() == rec["lock_sha256"], "model implementation")
    if source:
        target = source
        prefix = ""
    else:
        target = Path("references/observations.npz")
        require(
            digest(target) == read("results/certificate.json")["observations"]["sha256"],
            "bundled validation cases",
        )
        prefix = sample + "_"
    with np.load(target, allow_pickle=False) as f:
        inputs = {k: f[prefix + k] for k in ("M", "feats", "chords")}
    n = len(inputs["feats"])
    require(
        inputs["M"].ndim == 3
        and inputs["M"].shape[1:] == (n, 4)
        and inputs["feats"].shape == (n, 20)
        and inputs["chords"].ndim == 2
        and inputs["chords"].shape[1] == 2
        and inputs["chords"].dtype.kind in "iu",
        "input arrays",
    )
    require(
        all(v.dtype.kind in "iuf" and np.isfinite(v).all() for v in inputs.values()),
        "finite input arrays",
    )
    weights = load_weights(initialize(Config(), rec["seed"]), "example/weights.npz", rec["sha256"])
    o = setup(engine)
    model = Trainer(o, "A", rec["seed"])
    model.restore(o.convert(weights))
    x = o.numpy(model.predict(model.batch(inputs)))
    require(x.shape == (n, 3) and np.isfinite(x).all(), "finite output")
    if output:
        with output.open("x") as f:
            np.savetxt(f, x, delimiter=",", fmt="%.9g", header="x,y,z", comments="")
    else:
        print(json.dumps(x.tolist(), allow_nan=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--engine", choices=("cpu", "cuda", "metal", "mlx"), default="cpu")
    inputs = p.add_mutually_exclusive_group()
    inputs.add_argument("--input", type=Path)
    inputs.add_argument(
        "--sample",
        default="val64",
        choices=[Path(n).stem for n in read("results/certificate.json")["references"]],
    )
    p.add_argument("--output", type=Path)
    a = p.parse_args()
    predict(a.engine, a.input, a.sample, a.output)
