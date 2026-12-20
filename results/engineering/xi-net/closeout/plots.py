# (c) 2026 Vlad-Andrei Pomirleanu
"""Publication panels for the completed subset."""

from figures import Figure, PREFIXES, SOURCES, bars, mean, matrix, THEMES
from verify_xi import read
from pathlib import Path
from panels import COLORS, fmt

STOP = "unexecuted (stopped by user)"
XI = "Xi-Net"


def render(folder, d, phase, config):
    for theme in THEMES:
        grid = d["grids"]["M4"]
        last = grid[XI]["32768"]
        fig = Figure(
            PREFIXES[0],
            theme,
            folder,
            f"M4 Pro completes order 32,768 in {last['ms']:.1f} ms per forward pass",
            "M4 Pro   ·   MLX   ·   FP32   ·   Seed 0   ·   Eight orders   ·   Median of three timed samples after warmup   ·   Both axes use logarithmic scales",
            SOURCES,
            "L4 and A100 scaling   ·   "
            + STOP
            + "     |     The horizontal axis gives the matrix order. Curves end at their last measured order. Memory uses decimal GB.",
            (17, 10),
        )
        for i, (name, key) in enumerate(
            [
                ("Forward time", "ms"),
                ("Update time", "step_ms"),
                ("Forward peak", "peak_bytes"),
                ("Update peak", "step_peak_bytes"),
            ]
        ):
            ax = fig.axis([0.062 + 0.479 * (i % 2), 0.568 - 0.428 * (i // 2), 0.323, 0.266], name)
            fig.lines(ax, grid, key, 32768)
        fig.save()
        fig = Figure(
            PREFIXES[1],
            theme,
            folder,
            f"Ξ-Net records {mean(d, 'M4_A', 'rmsd'):.3f} RMSD on A and {mean(d, 'M4_D', 'dist'):.4f} relative distance error on D",
            "M4 Pro   ·   FP32   ·   Seeds 0, 1, 2   ·   A has 72 tests at 600 s per seed   ·   D has 32 tests at 300 s per seed   ·   Dots give seed values. Bars give means.",
            SOURCES + ["design.json"],
            "L4 A and D   ·   "
            + STOP
            + "     |     GMT-v1 and BMH have one archived D seed. Dashed lines mark the agreement target, the D2 limit and the D1 floor.",
            (17, 10),
        )
        for i, (task, key, name, rule) in enumerate(
            [
                ("A", "rmsd", "A   ·   RMSD", None),
                ("A", "agreement", "A   ·   Distance agreement", config["A"]["agreement"]),
                ("D", "dist", "D   ·   Relative distance error", config["D"]["near"]),
                (
                    "D",
                    "sq",
                    "D   ·   Relative squared distance error",
                    read("protocol/design.json")["thresholds"]["floors"]["rigorous_sq_floor"],
                ),
            ]
        ):
            ax = fig.axis([0.062 + 0.478 * (i % 2), 0.564 - 0.428 * (i // 2), 0.411, 0.267], name)
            fig.bars(ax, bars(d, "M4_" + task, key), rule=rule)
        fig.save()
        fig = Figure(
            PREFIXES[2],
            theme,
            folder,
            "The public evaluation stopped before any test predictions were returned",
            "Frozen input inventory   ·   The bars show distinct sequences in the scratch split. The right panel gives execution status. No accuracy or latency estimate is available.",
            ["partition.json", "scratch.json", "app.json", "modal_ledger.json"],
            "Bar heights count distinct sequences in each length stratum. The scratch test includes sequences from the historical archive. The status panel contains no estimated scores.",
            (16, 8.4),
        )
        c = read("results/partition.json")["groups"]
        edges = read("protocol/scratch.json")["edges"]
        for i, (key, name) in enumerate(
            [("train", "Training"), ("val", "Validation"), ("test", "Test")]
        ):
            ax = fig.axis(
                [0.055, 0.726 - 0.291 * i, 0.377, 0.110],
                f"{name}   ·   {c[key]['sequences']} distinct sequences",
            )
            fig.bars(
                ax,
                [
                    (f"{edges[h]}–{edges[h + 1] - 1}", [n], "#7299DA" if i < 2 else XI)
                    for h, n in enumerate(c[key]["histogram"])
                ],
                nd=0,
                showdots=False,
            )
        fig.title(0.502, 0.865, "L4   ·   Phase 2 execution status", 11.3, True)
        for i, (name, details) in enumerate(
            [
                ("R1", "Rigid RMSD, agreement, TM, overlap, reflection and contact rates"),
                ("R1-Holdout", "Dense, Pairmixer, Ω-Net v1 and Ξ-Net on the scratch split"),
                ("R2 · QM9", "Rigid RMSD, pair MAE, bond MAE, overlap and reflection"),
            ]
        ):
            y = 0.789 - 0.233 * i
            fig.title(0.502, y, name, 12.5, True)
            fig.title(0.502, y - 0.05, STOP, 11, True, color=COLORS[XI])
            fig.title(0.502, y - 0.098, details, 9.5, color=fig.muted)
        fig.save()
        parity(theme, folder, d, phase, config)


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

    fig = Figure(
        PREFIXES[3],
        theme,
        folder,
        title,
        "FP32   ·   M4 Pro Metal reference   ·   Three repeats per path   ·   V uses validation data. C uses the challenge set. MLX CPU gives a separate comparison.",
        ["phase1.json", "acceptance.json", "app.json"],
        "All errors are in millionths. The upper panels use relative error. The lower panels give absolute error on five paths.",
        (18.9, 12.1),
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

    fig.title(0.045, 0.275, "L4   ·   Fixed-weight validation interventions", 11.3, True)
    fig.title(0.045, 0.223, STOP, 12.0, True, color=COLORS[XI])
    fig.title(
        0.045,
        0.175,
        "No seed-level intervention measurements were returned for A, R1 or R2. The complete-support identity above is a Phase 1 numerical test.",
        10.5,
        color=fig.muted,
    )
    fig.save()
