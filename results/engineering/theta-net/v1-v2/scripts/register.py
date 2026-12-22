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
V1 = "Theta-Net"
THETA = "Theta-Net v2"
OMEGA = "Omega-Net"
METHODS = ("Dense", "Pairmixer", OMEGA, SIGMA, V1, THETA)
LINEAGE = ("Dense","Pairmixer","EGNN","GMT-v1","BMH-Net","KBC-Net",OMEGA,"Omega2-Net",
           "Xi-Net",SIGMA,V1,THETA)
PUBLIC = ("R1", "Scratch", "R2")
ABLATIONS = ("full", "matrix", "no_flank", "flat", "no_weld", "sheet_zero")
ORDERS = tuple(2**j for j in range(8,19))
RIBBONS = (512,1024,2048,4096,8192,16384,30000,32768)
SEEDS = (0, 1, 2)
PREFIX = Path("results/locked")
CRITERIA = Path("protocol/criteria.json")
LINEAGE_FILE = Path("protocol/lineage.json")
CALIBRATION = Path("protocol/prior.json")


def predictions():
    return [f"{task}_{THETA}_{seed}" for task in SETS for seed in SEEDS]


def schedule():
    return predictions()+[f"scale_{n}" for n in ORDERS]+[f"ribbon_{n}" for n in RIBBONS]


def cadence(task,elapsed,budget):
    # Dense early sampling detects the short transient before validation drift.
    at = {"A":(12,20,28,36,45,60,75,90,120,165,210,270,330,390,450,510,570,600),
          "D":(30,60,90,120,180,240,300)}.get(task,(10,20,30,40,50,60))
    ratio = budget / at[-1]
    return next((round(t*ratio) for t in at if round(t*ratio)>elapsed),budget)


def criteria():
    from theta.holonomy import SECTORS, PRIOR
    from theta.covalent import medians

    values = asdict(Config())
    ribbon = 0
    if Config().ribbon_fit:
        from theta.contact_prior import registered
        from ribbon_control import scalar_count
        ribbon = scalar_count(registered())
    optimization=dict(
            peak_rate=0.001,
            warmup_steps=100,
            final_fraction=0.05,
            beta1=0.9,
            beta2=0.999,
            epsilon=1.0e-8,
            max_norm=1.0,
            ema_ceiling=0.998,
            decay_A=Config().decay,relax_A=.016,tail_A=.0015,
            peak_D=.0002,relax_D=.06,tail_D=.015,
        )
    scalars = dict(
        optimizer_controls=len(optimization)-1,
        radius=3,
        bond_centers=len(medians()),
        ribbon_controls=ribbon,
        fixed_shapes=len(Config().short_shape)+len(Config().medium_shape),
        partition_weights=len(Config().short_partition)+len(Config().medium_partition),
        completion_weights=len(Config().short_completion)+len(Config().medium_completion),
        interval_sizes=len(Config().window_sizes),
        shape_coefficients=len(Config().axis_rule),
        spectral_coefficients=len(Config().spectral_rule),
        radial_coefficients=len(Config().radial_rule),
        bond_coefficients=len(Config().bond_rule),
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
        ribbon_orders=RIBBONS,
        device="Apple M4 Pro",
        precision="FP32",
        active_bytes=10500000000,
        stop_bytes=9500000000,
        cache_bytes=2000000000,
        scale_cache_bytes=250000000,
        parallelism=1,
        charge_usd=0,
        params=count(initialize()),
        calibration_scalars=scalars,
        structural=dict(sectors=SECTORS, coefficients=PRIOR),
        total=count(initialize()) + sum(scalars.values()),
        bootstrap=dict(repeats=5000, seed=2026, tail=0.025),
        development=dict(stratified_folds=5, grouped=True, partitions=["train","val"]),
        stratum=85,
        params_range=[740000, 765000],
        config=asdict(Config()),
        threshold=Config().threshold,
        budgets=dict(A=600, D=300, R1=60, Scratch=60, R2=60),
        schedule=predictions()+[f"ribbon_{n}" for n in RIBBONS],
        scale_schedule=[f"scale_{n}" for n in ORDERS],
        jobs=schedule(),
        selection=dict(A="shape", D="dist", R1="orientation", Scratch="orientation", R2="bonds"),
        max_interval=90,
        minimum_marks=3,
        checks_per_point=3,
        warmup=1,
        slope_min=2048,
        ablations=ABLATIONS,
        clock="Synchronized transfer, loss, reverse pass, clipped Adam and EMA",
        score="Uniform mean over entries. Report sample standard deviation over seeds.",
        optimizer=optimization,
        gates=dict(
            phase_relative=1.e-5, derivative=1.e-6, repeats=3,
            capacity=1.e-6, patterns=16777214, target_cases=18, parity_count=168,
            protected=[663,487,158,809,190,358,316,400], train_updates=160,
            tests=[85,79,61,35], negative_min=110, product_ratio=2.5,
            rank_min=2000, corridor_ms=25., rmsd=4.35,rmsd_design=4.266,agreement=.485,
            distance=.2325, R1_rmsd=15.44,R1_agreement=.48,R1_mirror=.20,
            Scratch_mirror=.30, R2_rmsd=1.180,R2_bond=.01465,
            R2_rmsd_goal=1.1783,R2_bond_goal=.01460,
            prep_ms=60.,forward_ms=240.,step_ms=900.,step_bytes=2200000000,
            prep_goal=25.,forward_goal=150.,step_goal=550.,step_goal_bytes=1300000000,
            extreme_bytes=9000000000,alpha=1.06,chain_ms=2000.,chain_bytes=3000000000,
            clash_fraction=.001,chain_radius=8.,A_step_ms=19.,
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
        selection_rule="Use the earliest best validation EMA. Minimize D and R2 losses. Maximize A and ribbon scores.",
        rank_rule="Rank the unrounded mean over available seeds. Report missing runs separately.",
    )


def lineage():
    # Record only inventory digests before enrollment. Historical scores
    # are opened together with the held-out evaluations after enrollment.
    result = {}
    for root in (XI, base / "sigma-net", base / "theta-net"):
        table = root / "RELEASE.sha256"
        original = dict(r.split("  ", 1)[::-1] for r in table.read_text().splitlines())
        entries = {
            k: h
            for k, h in original.items()
            if k in ("results/measurements.json","results/theta_measurements.json")
            or (k.startswith("results/locked/") and k.endswith("result.json"))
        }
        result[root.name] = dict(release=digest(table), rows=entries)
    if (
        "results/measurements.json" not in result["xi-net"]["rows"]
        or len(result["sigma-net"]["rows"]) != 50
        or len(result["theta-net"]["rows"]) != 24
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
