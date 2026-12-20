# (c) 2026 Vlad-Andrei Pomirleanu
"""Render publication figures from independently reconstructed measurements."""

from pathlib import Path
import json
import numpy as np
from panels import Figure, COLORS, DEVICES, THEMES, fmt, duration
from matplotlib.patches import Rectangle
from matplotlib.colors import to_rgb

XI = "Xi-Net"
SOURCES = ["measurements.json", "lineage.json", "acceptance.json"]
PREFIXES = (
    "fig1_xi_scaling",
    "fig2_xi_benchA_falsifier",
    "fig3_xi_public_rna_qm9",
    "fig4_xi_ablations_parity",
)
ORDER = list(COLORS)


def get(d, label, model, key):
    return [v.get(key) for s, v in sorted(d["groups"][label].get(model, {}).items())]


def bars(d, label, key, methods=ORDER, percent=False):
    return [
        (
            name,
            [x * 100 if percent and x is not None else x for x in get(d, label, name, key)],
            name,
        )
        for name in methods
    ]


def mean(d, label, key):
    return np.mean(get(d, label, XI, key))


def info(d, label):
    return d["samples"][label]["test"]


def scaling(theme, folder, d, phase, config):
    end = config["scaling"]["end"]
    maximum = end["A100-80GB"]
    final = d["grids"]["A100-80GB"][XI][str(maximum)]
    if final.get("ms"):
        title = f"Ξ-Net takes {duration(final['ms'])} per forward pass at order {maximum:,} on A100"
    else:
        title = f"The A100 memory limit interrupts the forward pass at order {maximum:,}"
    count = len(
        [
            row
            for grid in d["grids"].values()
            for row in grid[XI].values()
            if row["status"] == "complete"
        ]
    )
    subtitle = f"MLX on M4 Pro and CUDA on L4 and A100    ·    FP32    ·    Seed 0    ·    {count} completed Ξ-Net measurements with {config['scaling']['repeats']} timed samples each    ·    Both axes use logarithmic scales"
    fig = Figure(
        PREFIXES[0],
        theme,
        folder,
        title,
        subtitle,
        SOURCES,
        "The horizontal axis gives the matrix order. Each curve ends at its last available value. Times are synchronized medians. Memory uses decimal GB. The update includes gradients and Adam.",
        (19.2, 14.4),
    )
    for j, (hw, caption) in enumerate(DEVICES.items()):
        for i, (name, key) in enumerate(
            [
                ("Forward time", "ms"),
                ("Update time", "step_ms"),
                ("Forward peak", "peak_bytes"),
                ("Update peak", "step_peak_bytes"),
            ]
        ):
            ax = fig.axis(
                [0.055 + 0.320 * j, 0.716 - i * 0.201, 0.213, 0.141], f"{caption}   ·   {name}"
            )
            fig.lines(ax, d["grids"][hw], key, end[hw])
    fig.save()


def benchmark(theme, folder, d, phase, config):
    t1, t2 = mean(d, "L4_A", "rmsd"), mean(d, "L4_D", "dist")
    title = f"On L4, Ξ-Net reaches {t1:.3f} RMSD on A and {t2:.3f} relative distance error on D"
    subtitle = f"M4 Pro and L4    ·    FP32    ·    Seeds 0, 1, 2    ·    A has {info(d, 'L4_A')} tests at {config['budgets']['A']} s per seed    ·    D has {info(d, 'L4_D')} tests at {config['budgets']['D']} s per seed    ·    The dots show individual seeds"
    fig = Figure(
        PREFIXES[1],
        theme,
        folder,
        title,
        subtitle,
        SOURCES + ["design.json"],
        "Bars show the mean. D has one archived seed for GMT-v1 and BMH on M4 Pro. A dash indicates missing evidence. The dashed lines mark the agreement target, the D2 limit and the D1 floor.",
        (18, 13.4),
    )
    floors = json.loads(Path("protocol/design.json").read_text())["thresholds"]["floors"]
    for j, hw in enumerate(["M4", "L4"]):
        for i, (task, metric, label, limit) in enumerate(
            [
                ("A", "rmsd", "A   ·   RMSD", None),
                ("A", "agreement", "A   ·   Distance agreement", config["A"]["agreement"]),
                ("D", "dist", "D   ·   Relative distance error", config["D"]["near"]),
                ("D", "sq", "D   ·   Relative squared distance error", floors["rigorous_sq_floor"]),
            ]
        ):
            ax = fig.axis(
                [0.061 + 0.479 * j, 0.719 - 0.201 * i, 0.422, 0.137], f"{DEVICES[hw]}   ·   {label}"
            )
            fig.bars(ax, bars(d, hw + "_" + task, metric), rule=limit)
    fig.save()


def public(theme, folder, d, phase, config):
    rows = d["groups"]["L4_R1"][XI]
    p = [v["pairs"] for v in rows.values()]
    hits = [str(rows[k]["hits"]) for k in sorted(rows)]
    title = f"Ξ-Net recovers {', '.join(hits[:-1])} and {hits[-1]} of {p[0]} nonlocal pairs on R1 across the three seeds"
    tasks = ["L4_R1", "L4_Holdout", "L4_R2"]
    subtitle = f"L4    ·    FP32    ·    Seeds 0, 1, 2    ·    {config['budgets']['R1']} s per seed    ·    {info(d, tasks[0])} R1 entries, {info(d, tasks[1])} scratch entries and {info(d, tasks[2])} QM9 entries    ·    Dots give seed values. Bars give means over defined values."
    fig = Figure(
        PREFIXES[2],
        theme,
        folder,
        title,
        subtitle,
        SOURCES + ["holdout.json"],
        "The scratch split overlaps the earlier archive. A dash indicates missing data or undefined precision. Each contact rate uses pooled counts within a seed. A call requires a distance below 8 Å and a gap of at least 12.",
        (19.8, 13.4),
    )
    basic = [("rmsd", "Rigid RMSD (Å)", 3, False), ("reflected", "Reflection rate", 1, True)]
    contacts = [("precision", "Contact precision", 2, True), ("recall", "Contact recall", 2, True)]
    error = [("mae", "Pair MAE (Å)", 3, False), ("bond", "Bond MAE (Å)", 3, False)]
    for j, (label, task) in enumerate(zip(["R1", "R1-Holdout", "R2"], tasks, strict=True)):
        for i, (key, metric, nd, pct) in enumerate(basic + (error if j == 2 else contacts)):
            ax = fig.axis(
                [0.054 + 0.324 * j, 0.719 - 0.201 * i, 0.270, 0.137], f"{label}   ·   {metric}"
            )
            names = [
                k
                for k in ORDER
                if k in d["groups"][task] and any(x is not None for x in get(d, task, k, key))
            ]
            names = [
                k
                for k in ORDER
                if k in names
                or k in (XI, "Omega-Net")
                or task == "L4_Holdout"
                and k in d["groups"][task]
            ]
            fig.bars(ax, bars(d, task, key, names, pct), nd=nd, percent=pct)
    fig.save()


def matrix(fig, box, title, rows, labels, values, ceiling):
    # A zero cell has the background color. The upper endpoint uses the same blue in both views.
    left, bottom, width, height = box
    fig.title(left, bottom + height + 0.032, title, 11.3, True)
    h = height / (len(rows) + 1.0)
    w = (width - 0.0875) / len(labels)
    for j, key in enumerate(labels):
        fig.title(
            left + 0.0875 + w * (j + 0.5),
            bottom + height - 0.25 * h,
            key,
            9.0,
            color=fig.muted,
            ha="center",
        )
    c1, c2 = map(lambda c: np.asarray(to_rgb(c)), (fig.bg, COLORS[XI]))
    for i, (name, vector) in enumerate(zip(rows, values, strict=True)):
        y = bottom + height - h * (i + 2.0)
        fig.title(left, y + 0.70 * h, name, 9.3, color=fig.ink, ha="left")
        for j, x in enumerate(vector):
            strength = np.sqrt(np.clip(x / ceiling, 0.0, 1.0))
            color = (1.0 - 0.73 * strength) * c1 + 0.73 * strength * c2
            x0 = left + 0.0875 + j * w
            patch = Rectangle(
                (x0 + 0.00038, y + 0.00055),
                w - 0.00076,
                h - 0.0011,
                facecolor=color,
                lw=0,
                transform=fig.fig.transFigure,
            )
            fig.fig.add_artist(patch)
            fig.title(
                x0 + w / 2,
                y + 0.70 * h,
                f"{x:.3f}" if x >= 0.0005 or x == 0 else "<0.001",
                9.0,
                color=fig.ink,
                ha="center",
            )


def parity(theme, folder, d, phase, config):
    devices = ["cpu", "L4", "A100-80GB", "mlx"]
    devices_text = ["PyTorch CPU", "L4", "A100 80 GB", "MLX CPU"]
    states = ["initial", "fitted"]
    cases = [s + str(n) for s in ("val", "challenge") for n in config["parity"]["orders"]]
    cols = ["V " + str(n) for n in config["parity"]["orders"]] + [
        "C " + str(n) for n in config["parity"]["orders"]
    ]
    labels = [s + "  " + t for s in ("Initial", "Fitted") for t in cols]
    raw = [[phase[hw][mode][k] for mode in states for k in cases] for hw in devices]
    total = sum(len(v) for v in raw[:3])
    count = sum(
        max(item.values()) < config["parity"]["relative_strict"] for row in raw[:3] for item in row
    )
    tol = config["parity"]["relative_strict"] * 1.0e6
    title = f"{count} of {total} primary comparisons satisfy the relative error limit of {fmt(tol)} parts per million"
    n = [d["samples"][k]["val"] for k in ("L4_A", "L4_R1", "L4_R2")]
    subtitle = f"FP32    ·    M4 Pro Metal reference    ·    Three repeats per path    ·    V uses validation data. C uses the challenge set.    ·    L4 fixed weights, seed 0    ·    A, R1 and R2 have {n[0]}, {n[1]} and {n[2]} validation entries"
    fig = Figure(
        PREFIXES[3],
        theme,
        folder,
        title,
        subtitle,
        ["phase1.json", "measurements.json", "acceptance.json"],
        "Darker blue indicates larger errors on the light canvas. All errors are in millionths. The last row in each parity panel is supplementary. Explicit uses the full-support factor form only for orders up to 64."
        if theme == "light"
        else "Brighter blue indicates larger errors on the dark canvas. All errors are in millionths. The last row in each parity panel is supplementary. Explicit uses the full-support factor form only for orders up to 64.",
        (18.9, 13.4),
    )
    for k, (key, name) in enumerate(
        [("output", "Relative output error"), ("gradient", "Relative parameter gradient error")]
    ):
        grid = [[z[key] * 1e6 for z in row] for row in raw]
        matrix(
            fig,
            (0.045, 0.733 - 0.198 * k, 0.909, 0.124),
            name + "   ·   Maximum per tensor",
            devices_text,
            labels,
            grid,
            tol,
        )
    for j, (key, label) in enumerate(
        [("duality", "Dense and explicit jets"), ("padding", "Compact and padded orders")]
    ):
        ns = ["20", "32", "48", "57"] + ([] if not j else ["81"])
        grid = [
            [max(p["duality"][n][key][k] for p in phase.values()) * 1e6 for n in ns]
            for k in ("output", "gradient")
        ]
        matrix(
            fig,
            (0.045 + j * 0.464, 0.361, 0.441, 0.093),
            label + "   ·   Maximum absolute error on five paths",
            ["Output", "Gradient"],
            ["N = " + n for n in ns],
            grid,
            1.0,
        )
    keys = ["full", "no_rescue", "no_plaquette", "no_promotion", "no_cartan", "explicit"]
    names = ["Full", "−Rescue", "−Filter", "−Edges", "−Frame", "Explicit"]
    for j, task in enumerate(("A", "R1", "R2")):
        ax = fig.axis(
            [0.055 + 0.324 * j, 0.120, 0.269, 0.153],
            task + "   ·   Fixed-weight validation RMSD" + ("" if j == 0 else " (Å)"),
        )
        series = [
            (word, [d["ablations"][task][k]["rmsd"]], XI if k == "full" else "#8E95A0")
            for k, word in zip(keys, names, strict=True)
        ]
        fig.bars(ax, series, nd=3, showdots=False)
    fig.save()


def generate(d, phase, config, folder="figures", themes=THEMES):
    for theme in themes:
        for draw in (scaling, benchmark, public, parity):
            draw(theme, folder, d, phase, config)


if __name__ == "__main__":

    def load(file):
        return json.loads(Path(file).read_text())

    generate(
        load("results/measurements.json"),
        load("results/phase1.json"),
        load("protocol/acceptance.json"),
    )
