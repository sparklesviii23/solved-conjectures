# (c) 2026 Vlad-Andrei Pomirleanu
"""Group-disjoint calibration of the chain operators on frozen training assignments."""

from dataclasses import replace, asdict
import numpy as np
from scipy.spatial.distance import cdist
from pilots import begin, record
from grouping import grouped, truth, split_rows
from theta.model import prepare, forward
from theta.loss import calibration
from theta.training import Solver
from theta.config import Config
from omega.runtime import setup
from evaluation import control, score_one, contact_table
from pathlib import Path
from seal import save_weights
import sys, gc


def variants(name, cfg):
    if name == "metric":
        return {
            "full": cfg,
            "no_lam": replace(cfg, lamination=False),
            "light": replace(cfg, lam_weight=3.6),
            "stiff": replace(cfg, lam_weight=4.8),
            "no_weld": replace(cfg, coaxial=False),
            "long_bridge": replace(cfg, bridge=2),
            "large": replace(cfg, short_stack=3),
            "short": replace(cfg, long_stack=2),
            "no_chiral": replace(cfg, orient=False),
        }
    if name == "barrier":
        grid = {"full": cfg}
        for target in (8.5, 9.5, 11.0):
            for rate in (0.5, 1.2, 2.4):
                grid[f"clear {target}/{rate}"] = replace(cfg, barrier=rate, clearance=target)
        for t in (0.0, 0.20, 3.0, 10.0):
            grid[f"coarse {t}"] = replace(cfg, angle_weight=t)
        return grid
    if name == "balance":
        grid = {"full": cfg}
        for angle in (0.04, 0.15, 0.32, 0.45, 0.65, 1.0):
            for target, rate in ((9.5, 0.0), (8.5, 0.75), (9.0, 1.5), (9.5, 2.4), (10.0, 3.2)):
                grid[f"field {angle}/{rate}"] = replace(
                    cfg, barrier=rate, clearance=target, support_slope=0.4, angle_weight=angle
                )
        return grid
    if name == "pressure":
        grid = {"full": cfg}
        for target, rate in ((9.5, 2.4), (10.0, 3.2), (11.0, 2.4)):
            for slope in (0.0, 0.4, 0.85):
                grid[f"contact {target}/{slope}"] = replace(
                    cfg, barrier=rate, clearance=target, support_slope=slope, angle_weight=0.45
                )
        for t in (0.0, 0.20, 0.85, 1.3, 1.8, 2.5):
            grid[f"pole {t}"] = replace(
                cfg, angle_weight=t, barrier=2.4, clearance=9.5, support_slope=0.4
            )
        for t in (-1.5, -0.5, 0.0, 2.0):
            grid[f"binding {t}"] = replace(
                cfg, angle_weight=0.45, barrier=2.4, clearance=9.5, support_slope=0.4, binding=t
            )
        return grid
    if name == "energy":
        grid = {
            "full": cfg,
            "sheet0": replace(cfg, cavity=False),
            "disjoint": replace(cfg, disjoint=True),
        }
        for j, s in ((0.0, 0.0), (0.12, 0.2), (0.35, 0.47)):
            grid[f"Ising {j}"] = replace(cfg, parallel=j, square=s)
        for t in (0.15, 0.45, 1.25, 1.65, 2.1):
            grid[f"threshold {t}"] = replace(cfg, threshold_patch=t)
        for t in (1.0, 7.0, 13.0, 20.0):
            grid[f"binding {t}"] = replace(cfg, binding=t)
        for t in (0.03, 0.22, 0.45):
            grid[f"compliance {t}"] = replace(cfg, compliance=t)
        return grid
    if name == "ablate":
        return {
            "full": cfg,
            "no_weld": replace(cfg, coaxial=False),
            "no_shift": replace(cfg, shift=False),
            "old_modes": replace(cfg, ensemble=False),
            "disjoint": replace(cfg, disjoint=True),
            "sheet0": replace(cfg, cavity=False),
            "no_chiral": replace(cfg, orient=False),
            "no_lam": replace(cfg, lamination=False),
        }
    return {"full": cfg}


def summarize(task, row, b, points, extra):
    true = truth(row["entries"])
    d = cdist(points, points)
    calls = np.triu(d < 8.0, 12)
    z = [score_one(task, points, e) for e in row["entries"]]
    result = dict(
        key=row["key"],
        fold=row["fold"],
        n=len(points),
        entries=len(z),
        **control(calls, true),
        live=control(np.triu(b["active"], 1), true),
        weld=control(np.triu(b["weld"] > 0, 1), true),
    )
    for k in ("rmsd", "agreement", "mae", "reflected", "bond", "overlap"):
        result[k] = float(np.mean([s[k] for s in z]))
    if extra is not None:
        order, sheet, score = extra
        taken = (order > 0) & (order <= sheet)
        result.update(
            plaque=control(np.triu(order > 0, 1), true),
            imposed=control(np.triu(taken, 1), true),
            reached=control(calls & taken, true),
            sheet=sheet,
            polarity=score,
        )
    return result


def pooled(rows):
    if not rows:
        return None
    r = contact_table(rows)
    for k in ("rmsd", "agreement", "reflected", "overlap", "bond", "mae"):
        r[k] = float(np.average([v[k] for v in rows], weights=[v["entries"] for v in rows]))
    for k in ("live", "weld", "plaque", "imposed", "reached"):
        if k in rows[0]:
            r[k] = contact_table([v[k] for v in rows])
    return r


def project(o, b, cfg, w, prior):
    if w is None:
        return b["initial"], None
    out = forward(o, w, o.convert(b), prior, cfg=cfg)
    o.finite(out)
    x = o.numpy(out["X"])
    return x, (
        o.numpy(out["order"]),
        int(np.argmin(o.numpy(out["E"]))),
        float(out["polarity"].item()),
    )


def model(o, task, train, fold, steps, cfg, cache, folder, use):
    if not steps:
        return None, None
    filename = folder / (task + str(fold) + ".npz")
    samples = [(r["key"], e) for r in train for e in r["entries"]]
    prior = calibration([e for k, e in samples])["logit"]
    if use:
        return o.convert(dict(np.load(filename))), prior
    solver = Solver(o, prior, 0, cfg)
    rng = np.random.default_rng(0)
    for i in range(steps):
        key, e = samples[rng.integers(len(samples))]
        lr = (
            0.001
            * min(1.0, (i + 1) / 100)
            * (0.05 + 0.95 * (0.5 + 0.5 * np.cos(np.pi * i / steps)))
        )
        solver.update(o.convert(cache[key]), o.array(e["X"]), lr)
    w = solver.unravel(solver.ema)
    save_weights(filename, {k: o.numpy(v) for k, v in w.items()})
    return w, prior


def setting(b, cfg):
    return dict(
        b,
        cavity=cfg.cavity,
        barrier=cfg.barrier,
        clearance=cfg.clearance,
        raw_weight=cfg.raw_weight,
        hand_weight=cfg.hand_weight,
        support_slope=cfg.support_slope,
        angle_weight=cfg.angle_weight,
        disjoint=cfg.disjoint,
        binding=cfg.binding,
        compliance=cfg.compliance,
        plaque=(cfg.parallel, cfg.square, cfg.threshold_patch, cfg.separation),
    )


def run(name, grid, steps, base=None, only_val=False, task_list=("R1", "Scratch"), override=None):
    cfg = replace(Config(), **(override or {}))
    choices = variants(grid, cfg)
    folder = Path(".cache") / (base or name)
    folder.mkdir(exist_ok=True)
    o = setup("metal")
    tasks = {}
    for task in task_list:
        rows = [r for k in ("train", "val") for r in grouped(task, k)]

        def features(r, c):
            return prepare(r["entries"][0], task, c)

        cache = {r["key"]: features(r, cfg) for r in rows}
        answers = {label: [] for label in choices}
        for fold in [-1] if only_val else [0, 1, 2, 3, 4, -1]:
            train, validation = split_rows(rows, fold)
            w, prior = model(o, task, train, fold, steps, cfg, cache, folder, base is not None)
            for label, c in choices.items():
                group = []
                for r in validation:
                    b = cache[r["key"]]
                    if label != "full":
                        b = (
                            setting(b, c)
                            if grid in ("energy", "barrier", "pressure", "balance")
                            else features(r, c)
                        )
                    x, extra = project(o, b, c, w, prior)
                    group.append(summarize(task, r, b, x, extra))
                answers[label] += group
            print(task, "fold", fold, "complete", flush=True)
        tables = {}
        for label, items in answers.items():
            summary = {
                k: pooled(
                    [
                        q
                        for q in items
                        if k
                        == ("val" if q["fold"] == -1 else "short" if q["n"] <= 85 else "medium")
                    ]
                )
                for k in ("short", "medium", "val")
            }
            tables[label] = dict(rows=items, summary=summary)
            print(
                task,
                label,
                [
                    (
                        key,
                        round(z["rmsd"], 3),
                        round(z["agreement"], 3),
                        round(z["reflected"], 2),
                        z["hits"],
                        z["calls"],
                        round(z["uniform_hits"], 2),
                    )
                    for key, z in summary.items()
                    if z
                ],
                flush=True,
            )
        tasks[task] = tables
        del cache
        gc.collect()
        o.xp.clear_cache()
    record(
        name,
        dict(
            grid=grid,
            steps=steps,
            base=base,
            settings={k: asdict(c) for k, c in choices.items()},
            tasks=tasks,
        ),
    )


if __name__ == "__main__":
    begin()
    run(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4] if len(sys.argv) > 4 else None)
