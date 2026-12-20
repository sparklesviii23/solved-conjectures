"""Freeze a separate checkpoint experiment and recover the same model for all probes."""

import hashlib
from pathlib import Path

from collect import read, require
from lock import digest, verify

from range_study import ORIGINAL, inventory, write

ROOT = Path("example")
LOCK = ROOT / "lock"
STUDY = ROOT / "training.json"
WEIGHTS = ROOT / "weights.npz"
JOBS = ("locked-fit-l4", "locked-fit-a100")
MODEL = ROOT / "fit.json"


def design():
    listing = [
        STUDY,
        ROOT / "locked-m4.json",
        ROOT / "weights.py",
        Path("scripts/fitted.py"),
        Path("scripts/staged.py"),
        Path("scripts/run_fit.py"),
        Path("scripts/predict.py"),
        *[ROOT / (k + ".json") for k in JOBS],
    ]
    return "".join(f"{digest(p)}  {p}\n" for p in sorted(listing))


def verify_design():
    require(design() == (ROOT / "design.sha256").read_text(), "checkpoint study design")
    return digest(ROOT / "design.sha256")


def files():
    lock = verify()
    plan = verify_design()
    info = read(MODEL)
    require(
        info["sha256"] == digest(WEIGHTS)
        and info["lock_sha256"] == lock
        and info["design_sha256"] == plan,
        "fitted model origin",
    )
    names = [l.split("  ", 1)[1] for l in (ORIGINAL / "before.sha256").read_text().splitlines()]
    items = {name: Path(name).read_bytes() for name in names}
    items["protocol/locked-m4.json"] = (ROOT / "locked-m4.json").read_bytes()
    for name in JOBS:
        items["protocol/" + name + ".json"] = (ROOT / (name + ".json")).read_bytes()
    key = "src/omega/parity.py"
    source = items[key].decode()
    token = "    weights = initialize(cfg, seed)"
    require(source.count(token) == 1, "reference loader")
    new = (
        "    from .fitted_weights import load_weights\n"
        '    weights = load_weights(initialize(cfg, 0), Path(__file__).with_name("weights.npz"), '
        + repr(info["sha256"])
        + ")"
    )
    items[key] = source.replace(token, new).encode()
    items["src/omega/fitted_weights.py"] = (ROOT / "weights.py").read_bytes()
    return items


def materialize(folder):
    write(folder, files())
    (folder / "src/omega/weights.npz").write_bytes(WEIGHTS.read_bytes())


def check():
    actual = inventory(files())
    require(actual == (LOCK / "before.sha256").read_text(), "fitted study sources")
    identity = digest(LOCK / "before.sha256")
    record = read(LOCK / "before.json")
    require(
        record["lock_sha256"] == identity
        and record["protected"] == read(ORIGINAL / "before.json")["protected"],
        "fitted study locks",
    )
    return identity


def parameters():
    import sys

    import numpy as np

    sys.path.insert(0, str(ROOT.resolve()))
    from weights import load_weights

    from omega.config import Config
    from omega.model import initialize

    template = initialize(Config(), 0)
    state = load_weights(template, WEIGHTS, digest(WEIGHTS))
    require(all(v.dtype == np.float32 for v in state.values()), "FP32 checkpoint")
    return dict(
        params=sum(v.size for v in state.values()),
        arrays_sha256=hashlib.sha256(b"".join(v.tobytes() for v in state.values())).hexdigest(),
    )
