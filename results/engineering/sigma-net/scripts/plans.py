# (c) 2026 Vlad-Andrei Pomirleanu
"""Define the complete local schedule, reference rows, and acceptance criteria."""

import sys
from pathlib import Path
from dataclasses import asdict
from inputs import AUTHOR, XI, SETS, read, serialize, dataset
from protect import digest
from sigma.config import Config
from sigma.conditioning import SIZE, RIDGE, MIX
from sigma.loss import calibration
from sigma.model import initialize, count

SIGMA = "Sigma-Net"
OMEGA = "Omega-Net"
METHODS = ("Dense", "Pairmixer", OMEGA, SIGMA)
LINEAGE = (
    "Dense",
    "Pairmixer",
    "EGNN",
    "GMT-v1",
    "BMH-Net",
    "KBC-Net",
    OMEGA,
    "Omega2-Net",
    "Xi-Net",
    SIGMA,
)
PUBLIC = ("R1", "Scratch", "R2")
ABLATIONS = ("full", "raw", "no_faces", "sheet_zero", "no_screw")
ORDERS = tuple(2**j for j in range(8, 16))
SEEDS = (0, 1, 2)
PREFIX = Path("results/locked")
CRITERIA = Path("protocol/criteria.json")
LINEAGE_FILE = Path("protocol/lineage.json")
CALIBRATION = Path("protocol/prior.json")


def schedule():
    # Keep one process for one complete seed or one complete scaling order.
    return [
        f"{task}_{method}_{seed}"
        for task in SETS
        for seed in SEEDS
        for method in (METHODS if task in PUBLIC else (SIGMA,))
    ] + [f"scale_{n}" for n in ORDERS]


def criteria():
    return dict(
        author=AUTHOR,
        seeds=SEEDS,
        models=METHODS,
        lineage=LINEAGE,
        order=ORDERS,
        device="Apple M4 Pro",
        precision="FP32",
        active_bytes=10500000000,
        cache_bytes=2000000000,
        scale_cache_bytes=250000000,
        parallelism=1,
        charge_usd=0,
        params=count(initialize()),
        conditional=dict(count=SIZE, penalty=RIDGE, mix=MIX, clock="First measured update"),
        params_range=[740000, 765000],
        config=asdict(Config()),
        threshold=Config().threshold,
        budgets=dict(A=600, D=300, R1=60, Scratch=60, R2=60),
        schedule=schedule(),
        selection=dict(A="agreement", D="dist", R1="agreement", Scratch="agreement", R2="mae"),
        max_interval=90,
        minimum_marks=3,
        checks_per_point=3,
        warmup=1,
        slope_min=2048,
        ablations=ABLATIONS,
        clock="Synchronized transfer, loss, reverse pass, clipped Adam and EMA",
        score="Uniform mean over entries. Report sample standard deviation over seeds.",
        optimizer=dict(
            peak_rate=0.001,
            warmup_steps=100,
            final_fraction=0.05,
            beta1=0.9,
            beta2=0.999,
            epsilon=1.0e-8,
            max_norm=1.0,
            ema_ceiling=0.998,
        ),
        gates=dict(
            phase_relative=1.0e-5,
            repeats=3,
            capacity=1.0e-6,
            partition_ms=3.0,
            hinge_min=16.0,
            hinge_max=7.0,
            distortion=0.15,
            raw_lower=0.5198,
            patterns=16777214,
            rmsd=4.42,
            rmsd_design=4.40,
            agreement=0.48,
            distance=0.240,
            distance_design=0.236,
            forward_ms=1100.0,
            step_bytes=9500000000,
            protected=[663, 487, 158],
        ),
        contacts=dict(
            min_separation=12,
            threshold=8.0,
            grouped_distinct=9,
            grouping="Union of truth sets per distinct input. Count the prediction once.",
            control="Uniform sampling without replacement at the observed call count.",
        ),
        selection_rule="Use the earliest best validation EMA. Minimize distance or MAE. Maximize agreement.",
        rank_rule="Rank the unrounded mean over available seeds. Report missing runs separately.",
    )


def lineage():
    src = XI / "results/measurements.json"
    d = read(src)
    if d["author"] != AUTHOR:
        raise ValueError("Reference metadata")
    groups = {k: d["groups"][k] for k in ("M4_A", "M4_D")}
    grid = d["grids"]["M4"]
    for task, g in groups.items():
        if set(g) != set(LINEAGE[:-1]):
            raise ValueError("Missing method")
        for model, entries in g.items():
            n = 1 if task == "M4_D" and model in ("GMT-v1", "BMH-Net") else 3
            if len(entries) != n:
                raise ValueError("Seed count")
    for model in LINEAGE[:-1]:
        if set(grid[model]) != set(map(str, ORDERS)):
            raise ValueError("Missing order")
    return dict(
        author=AUTHOR,
        source="xi-net/results/measurements.json",
        sha256=digest(src),
        groups=groups,
        grid=grid,
        samples={k: d["samples"][k] for k in groups},
    )


def prior():
    return dict(author=AUTHOR, by_task={t: calibration(dataset(t)["train"]) for t in SETS})


def verify_plans(write=False):
    for path, fn in ((LINEAGE_FILE, lineage), (CALIBRATION, prior), (CRITERIA, criteria)):
        data = serialize(fn())
        if write:
            with path.open("x") as f:
                f.write(data)
        if path.read_text() != data:
            raise ValueError("Invalid protocol file " + str(path))


if __name__ == "__main__":
    verify_plans(sys.argv[1:] == ["--write"])
