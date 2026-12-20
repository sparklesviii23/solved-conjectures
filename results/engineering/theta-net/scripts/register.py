# (c) 2026 Vlad-Andrei Pomirleanu
"""Define the complete local schedule, reference rows, and acceptance criteria."""

import sys
from pathlib import Path
from dataclasses import asdict
from inputs import AUTHOR, XI, SETS, serialize, dataset
from protect import digest
from theta.config import Config
from protect import base
from theta.loss import calibration
from theta.model import initialize, count

SIGMA = "Sigma-Net"
THETA = "Theta-Net"
OMEGA = "Omega-Net"
METHODS = ("Dense", "Pairmixer", OMEGA, SIGMA, THETA)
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
    THETA,
)
PUBLIC = ("R1", "Scratch", "R2")
ABLATIONS = ("full", "no_weld", "no_shift", "old_modes", "disjoint", "sheet_zero")
ORDERS = tuple(2**j for j in range(8, 16))
SEEDS = (0, 1, 2)
PREFIX = Path("results/locked")
CRITERIA = Path("protocol/criteria.json")
LINEAGE_FILE = Path("protocol/lineage.json")
CALIBRATION = Path("protocol/prior.json")


def schedule():
    # Keep one process for one complete seed or one complete scaling order.
    return [f"{task}_{method}_{seed}" for task in SETS for seed in SEEDS for method in (THETA,)] + [
        f"scale_{n}" for n in ORDERS
    ]


def criteria():
    from theta.holonomy import SECTORS, PRIOR

    values = asdict(Config())
    scalars = dict(
        radius=3,
        prevalence=len(SETS),
        kernel=len(Config().kernel),
        log_prior=len(PRIOR) + len(SECTORS),
        numeric_controls=sum(type(x) in (float, int) for x in values.values()),
    )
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
        calibration_scalars=scalars,
        structural=dict(sectors=SECTORS, coefficients=PRIOR),
        total=count(initialize()) + sum(scalars.values()),
        bootstrap=dict(repeats=5000, seed=2026, tail=0.025),
        development=dict(paired="chain_cv05", control="chain_sigma800"),
        stratum=85,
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
            protected=[663, 487, 158, 809, 190, 358],
            modes_ms=2.0,
            rank_min=32,
            train_updates=150,
            tests=[85, 79, 26],
            target_cases=15,
            negative_min=70,
            parity_count=36,
            rmsd_vs=4.419874,
            agreement_early=0.485,
            distance_early=0.2335,
            distance_previous=0.232112,
            rank_lower=0.175,
            R1_rmsd=15.44,
            R1_agreement=0.48,
            R1_mirror=0.20,
            Scratch_mirror=0.35,
            R2_rmsd=1.185,
            R2_bond=0.016,
            forward_goal=850.0,
            forward_early=900.0,
            step_early=8500000000,
            step_ms=3000.0,
            alpha=1.08,
        ),
        contacts=dict(
            min_separation=12,
            threshold=8.0,
            grouped_distinct=9,
            scratch_distinct=21,
            truth=52,
            unique_truth=14,
            grouping="Union of truth sets per distinct input. Count the prediction once.",
            control="Uniform sampling without replacement at the observed call count.",
        ),
        selection_rule="Use the earliest best validation EMA. Minimize distance or MAE. Maximize agreement.",
        rank_rule="Rank the unrounded mean over available seeds. Report missing runs separately.",
    )


def lineage():
    # Record only inventory digests before enrollment. Historical scores
    # are opened together with the held-out evaluations after enrollment.
    result = {}
    for root in (XI, base / "sigma-net"):
        table = root / "RELEASE.sha256"
        original = dict(r.split("  ", 1)[::-1] for r in table.read_text().splitlines())
        entries = {
            k: h
            for k, h in original.items()
            if k == "results/measurements.json"
            or (k.startswith("results/locked/") and k.endswith("result.json"))
        }
        result[root.name] = dict(release=digest(table), rows=entries)
    if (
        "results/measurements.json" not in result["xi-net"]["rows"]
        or len(result["sigma-net"]["rows"]) != 50
    ):
        raise ValueError("Reference inventory")
    return dict(author=AUTHOR, archives=result)


def prior():
    return dict(author=AUTHOR, by_task={t: calibration(dataset(t)["train"]) for t in SETS})


def verify_plans(write=False):
    from seal import LOCK

    if write and LOCK.exists():
        raise ValueError("Source enrollment already present")
    for path, fn in ((LINEAGE_FILE, lineage), (CALIBRATION, prior), (CRITERIA, criteria)):
        data = serialize(fn())
        if write:
            with path.open("w") as f:
                f.write(data)
        if path.read_text() != data:
            raise ValueError("Invalid protocol file " + str(path))


if __name__ == "__main__":
    verify_plans(sys.argv[1:] == ["--write"])
