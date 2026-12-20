"""Render the four publication figures from checked records."""

import argparse
import math
import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from collect import PLAN, ROOT, read, require
from decisions import archived
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.ticker import FixedLocator, FuncFormatter, MaxNLocator, NullLocator

THEMES = {
    "dark": ("#141618", "#F3F5F7", "#9EA4AE", "#262A30", "#343A42", "#9EA4AE"),
    "light": ("#FFFFFF", "#111317", "#5A606B", "#E6E8EC", "#C8CDD5", "#6B7280"),
}
SERIES = {
    "Dense": "#E83E8C",
    "Pairmixer": "#FF6B2B",
    "EGNN": "#00C49A",
    "KBC-Net": "#2E86FF",
    "Ω-Net": "#9363F6",
    "GMT-v1": "#F5A623",
    "BMH-Net": "#8E95A0",
    "Reference": "#8E95A0",
}
MODELS = ["Dense", "Pairmixer", "EGNN", "KBC-Net", "Ω-Net"]
HARDWARE = {"M4": "M4 Pro", "L4": "L4", "A100": "A100 80 GB"}
FONTS = ("Helvetica Neue", "Arial", "DejaVu Sans")
FONT = next(f for f in FONTS if f in {entry.name for entry in font_manager.fontManager.ttflist})
mpl.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": [FONT, "DejaVu Sans"],
        "font.size": 10.5,
        "axes.unicode_minus": True,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "pdf.compression": 8,
        "text.usetex": False,
        "figure.dpi": 108,
        "savefig.dpi": 300,
        "axes.formatter.useoffset": False,
        "axes.formatter.use_mathtext": False,
        "svg.fonttype": "none",
    }
)


def simple(v, nd=3):
    return f"{v:,.{nd}f}".rstrip("0").rstrip(".") if nd else f"{v:,.0f}"


def display(v, nd):
    return "0" if v == 0 else f"{v:,.{nd}f}"


def clock(v):
    return simple(v / 1000, 3) + " s" if v >= 1000 else simple(v) + " ms"


def spaced(ys, gap, low, high):
    """Least-squares projection onto separated labels by pooled adjacent violations."""
    require((len(ys) - 1) * gap < high - low, "label area")
    groups = []
    for i, y in enumerate(ys):
        groups.append([y - gap * i, 1])
        while len(groups) > 1 and groups[-2][0] / groups[-2][1] > groups[-1][0] / groups[-1][1]:
            total, count = groups.pop()
            groups[-1][0] += total
            groups[-1][1] += count
    out = []
    for total, count in groups:
        value = min(high - (len(ys) - 1) * gap, max(low, total / count))
        out.extend([value] * count)
    return [v + i * gap for i, v in enumerate(out)]


def marker_positions(ax, values):
    """Keep every ordinate and the entire polyline exact. Separate nearby dots in points."""
    gap = 8.3
    scale = 72.0 / ax.figure.dpi
    width, height = ax.bbox.width * scale, ax.bbox.height * scale
    groups = {}
    for model, points in values.items():
        for n, value in points:
            u, v = ax.transAxes.inverted().transform(ax.transData.transform((n, value)))
            groups.setdefault(n, []).append((v * height, model, u * width))
    centers = {}
    for n, column in groups.items():
        # A chain of close vertical neighbors can reuse a lane once there is room.
        components = []
        for point in sorted(column, reverse=True):
            if not components or components[-1][-1][0] - point[0] >= gap:
                components.append([])
            components[-1].append(point)
        for group in components:
            last = []
            positions = []
            for y, model, x in group:
                lane = next(
                    (k for k, previous in enumerate(last) if previous - y >= gap), len(last)
                )
                if lane == len(last):
                    last.append(y)
                else:
                    last[lane] = y
                positions.append((model, lane, y))
            span = (len(last) - 1) * gap
            edge = min(max(group[0][2] - span / 2, 4.2), width - span - 4.2)
            for model, lane, y in positions:
                centers[model, n] = (edge + lane * gap, y)
    dots = list(centers.values())
    for i, point in enumerate(dots):
        require(
            all(math.dist(point, prev) >= gap - 1e-6 for prev in dots[:i]), "scaling marker spacing"
        )
        require(
            3.6 < point[0] < width - 3.6 and 3.6 < point[1] < height - 3.6, "scaling marker bounds"
        )
    return {k: (x / width, y / height) for k, (x, y) in centers.items()}


class Panel:
    def __init__(self, slug, theme, folder, title, subtitle, sources, wide=False):
        self.slug, self.theme, self.folder = slug, theme, folder
        self.bg, self.ink, self.muted, self.grid, self.spine, self.floor = THEMES[theme]
        self.wide = wide
        self.tall = slug == "benchmark"
        size = (13.55, 15.0) if self.tall else ((18.8, 9.7) if wide else (13.55, 9.2))
        self.fig = plt.figure(figsize=size, facecolor=self.bg)
        self.notes = []
        left = 0.040 if wide else 0.048
        self.text(left, 0.975 if self.tall else 0.957, title, 15.8, True, va="top")
        self.text(left, 0.945 if self.tall else 0.910, subtitle, 10.5, color=self.muted, va="top")
        self.text(
            left,
            0.018 if self.tall else 0.026,
            "Source   " + "   ·   ".join(sources),
            8.5,
            color=self.muted,
            va="bottom",
        )

    def text(self, x, y, label, size, bold=False, color=None, **kw):
        t = self.fig.text(
            x,
            y,
            label,
            fontsize=size,
            fontweight="bold" if bold else "normal",
            color=color or self.ink,
            **kw,
        )
        self.notes.append(t)
        return t

    def axis(self, index, title, context=""):
        if self.tall:
            row, col = divmod(index, 2)
            box = [0.085 + 0.473 * col, 0.732 - 0.210 * row, 0.396, 0.137]
        elif self.wide:
            row, col = divmod(index, 3)
            box = [0.056 + 0.323 * col, 0.563 - 0.425 * row, 0.229, 0.264]
        else:
            row, col = divmod(index, 2)
            box = [0.085 + 0.473 * col, 0.565 - 0.427 * row, 0.396, 0.247]
        ax = self.fig.add_axes(box, facecolor=self.bg)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_linewidth(0.8)
        ax.spines["bottom"].set_color(self.spine)
        ax.tick_params(axis="both", colors=self.muted, labelsize=9.0, length=0, pad=7)
        ax.yaxis.grid(True, which="major", color=self.grid, lw=0.7)
        ax.xaxis.grid(False)
        top = box[1] + box[3]
        spacing = 9.2 / 15 if self.tall else 1
        self.text(box[0], top + spacing * (0.043 if context else 0.019), title, 11.8, True)
        if context:
            self.text(box[0], top + spacing * 0.017, context, 9.3, color=self.muted)
        return ax

    def rule(self, ax, y):
        ax.axhline(y, ls=(0, (4, 3)), color=self.floor, lw=1.1, zorder=1.8)

    def barseries(
        self,
        panel,
        title,
        context,
        data,
        nd=2,
        rule=None,
        fmt=None,
        tick=None,
        upper=None,
        integer=False,
    ):
        """One bar per mean or median, with a square base and a rounded top."""
        ax = self.axis(panel, title, context)
        names = [b[0] for b in data]
        high = max([max([mean, *dots]) for _, _, mean, dots in data] + [rule or 0])
        if high == 0:
            high = 1
        limit = max(upper or 0, high * 1.31)
        ax.set_ylim(0, limit)
        ax.set_xlim(-0.60, len(data) - 0.40)
        ax.set_xticks(range(len(names)), names)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=5, integer=integer, min_n_ticks=3))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: tick(x) if tick else simple(x)))
        if rule is not None:
            self.rule(ax, rule)
        box = ax.get_window_extent()
        x_px = box.width / (len(data) + 0.2)
        y_px = box.height / limit
        width = 0.56
        for i, (name, model, y, dots) in enumerate(data):
            color = SERIES[model]
            require(y >= 0 and all(v >= 0 and math.isfinite(v) for v in dots), "bar range")
            ax.get_xticklabels()[i].set_fontsize(9.4)
            if model == "Ω-Net":
                ax.get_xticklabels()[i].set_weight("bold")
                ax.get_xticklabels()[i].set_color(self.ink)
            if y > 0:
                radius = min(0.145, y * y_px / (1.03 * x_px))
                aspect = x_px / y_px
                cap = radius * aspect
                patch = FancyBboxPatch(
                    (i - width / 2, -cap),
                    width,
                    y + cap,
                    boxstyle=f"round,pad=0,rounding_size={radius}",
                    mutation_aspect=aspect,
                    facecolor=color,
                    lw=0,
                    clip_on=True,
                    zorder=2,
                    alpha=1,
                )
                patch.set_clip_path(Rectangle((i - width / 2, 0), width, y, transform=ax.transData))
                ax.add_patch(patch)
            if dots:
                spread = 0.22 if len(dots) > 3 else 0.137
                off = np.linspace(-spread, spread, len(dots)) if len(dots) > 1 else [0]
                ax.scatter(
                    i + np.asarray(off),
                    dots,
                    s=16 if len(dots) > 3 else 28,
                    color=self.ink,
                    edgecolor=self.bg,
                    linewidth=0.75 if len(dots) > 3 else 0.9,
                    alpha=0.72,
                    clip_on=False,
                    zorder=4,
                )
            tallest = max([y, *dots])
            gap = 8
            if rule is not None and rule > tallest:
                distance = (rule - tallest) * y_px * 72 / self.fig.dpi
                if distance < gap + 14:
                    gap = max(gap, distance + 4)
            txt = ax.annotate(
                fmt(y) if fmt else display(y, nd),
                xy=(i, tallest),
                xytext=(0, gap),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=10.4,
                fontweight="bold",
                color=self.ink,
                bbox=dict(facecolor=self.bg, edgecolor="none", pad=0.6),
                zorder=5,
            )
            self.notes.append(txt)
        return ax

    def curves(self, panel, hw, field, base, device):
        values = {}
        for model in MODELS:
            source = device["rows"] if model == "Ω-Net" else base[f"{hw}/{model}/FP32"]
            pairs = [
                (r["N"], r[field] / (1e9 if field == "peak_bytes" else 1))
                for r in source
                if r.get(field, 0) > 0
            ]
            require(pairs and all(y > 0 for _, y in pairs), "measured scaling points")
            values[model] = pairs
        is_time = field == "ms"
        metric = "Forward time" if is_time else "Peak allocation"
        slope = device["fits"][field]["slope"]
        symbol = "α" if is_time else "β"
        ax = self.axis(panel, f"{HARDWARE[hw]}   ·   {metric}     {symbol} = {slope:.2f}")
        ax.set_xscale("log", base=2)
        ax.set_yscale("log", base=10)
        right = values["Ω-Net"][-1][0]
        left = values["Ω-Net"][0][0]
        ax.set_xlim(left * 0.72, right * 1.22)
        ax.set_ylim((4, 170000) if is_time else (0.014, 103))
        ticks = [left * 4**k for k in range(5) if left * 4**k <= right]
        if ticks[-1] != right:
            ticks.append(right)
        ax.xaxis.set_major_locator(FixedLocator(ticks))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{x:,.0f}"))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_major_locator(
            FixedLocator([10, 100, 1000, 10000, 100000] if is_time else [0.02, 0.1, 1, 10, 80])
        )
        ax.yaxis.set_major_formatter(
            FuncFormatter(lambda x, _: clock(x) if is_time else simple(x, 2) + " GB")
        )
        ax.yaxis.set_minor_locator(NullLocator())
        ax.tick_params(axis="both", labelsize=8.5, pad=6)
        ax.set_xlabel("Vertices", fontsize=9.2, color=self.muted, labelpad=9)
        centers = marker_positions(ax, values)
        ends = []
        for model, points in values.items():
            color = SERIES[model]
            ax.plot(
                *zip(*points),
                lw=2.4,
                color=color,
                zorder=4 if model == "Ω-Net" else 3,
                solid_joinstyle="round",
                solid_capstyle="round",
            )
            for n, value in points:
                start = ax.transAxes.inverted().transform(ax.transData.transform((n, value)))[0]
                u, v = centers[model, n]
                if abs(u - start) > 1e-9:
                    ax.plot(
                        [start, u], [v, v], transform=ax.transAxes, color=color, lw=1.0, zorder=4.2
                    )
            ax.plot(
                *zip(*(centers[model, n] for n, _ in points)),
                transform=ax.transAxes,
                color=color,
                marker="o",
                ms=6.0,
                ls="none",
                markeredgewidth=1.2,
                markeredgecolor=self.bg,
                zorder=5,
            )
            u, v = centers[model, points[-1][0]]
            ends.append((v, max(start, u), model))
        ends.sort()
        ys = spaced([v for v, _, _ in ends], 0.098, 0.058, 0.948)
        for (v, u, name), y in zip(ends, ys, strict=True):
            ax.plot(
                [u + 0.01, 1.015, 1.043],
                [v, y, y],
                transform=ax.transAxes,
                lw=0.7,
                color="#6E7681",
                clip_on=False,
                zorder=1.6,
            )
            ax.plot(
                1.057,
                y,
                marker="s",
                ms=5.6,
                markeredgewidth=0,
                color=SERIES[name],
                transform=ax.transAxes,
                clip_on=False,
                zorder=6,
            )
            self.notes.append(
                ax.text(
                    1.255,
                    y,
                    name,
                    transform=ax.transAxes,
                    ha="right",
                    va="center",
                    fontsize=8.65,
                    color=self.ink if name == "Ω-Net" else self.muted,
                    fontweight="bold" if name == "Ω-Net" else "normal",
                    clip_on=False,
                )
            )

    def save(self):
        target = self.folder / ("omega_" + self.slug + "_" + self.theme)
        self.folder.mkdir(exist_ok=True, parents=True)
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        canvas = self.fig.bbox
        items = list(self.notes)
        for ax in self.fig.axes:
            items.extend(
                [
                    t
                    for t in ax.get_xticklabels() + ax.get_yticklabels()
                    if t.get_visible()
                    and t.get_text()
                    and canvas.contains(*t.get_window_extent(renderer).get_points().mean(axis=0))
                ]
            )
            if ax.get_xlabel():
                items.append(ax.xaxis.label)
        extents = []
        for t in items:
            box = t.get_window_extent(renderer)
            require(
                box.x0 > 0 and box.y0 > 0 and box.x1 < canvas.width and box.y1 < canvas.height,
                self.slug + " clipped text " + t.get_text(),
            )
            for old, source in extents:
                require(
                    not box.overlaps(old), self.slug + " overlap " + t.get_text() + " / " + source
                )
            extents.append((box, t.get_text()))
        self.fig.savefig(
            target.with_suffix(".png"),
            dpi=300,
            facecolor=self.bg,
            metadata={"Software": "Matplotlib"},
        )
        if self.theme == "light":
            self.fig.savefig(
                target.with_suffix(".pdf"),
                format="pdf",
                facecolor=self.bg,
                metadata={"Creator": "Matplotlib", "CreationDate": None, "ModDate": None},
            )
        plt.close(self.fig)
        print(target, len(items), "checked labels")


def group(s, base, key, field, models=MODELS, multiplier=1):
    rows = []
    for name in models:
        b = s["runs"][key]["metrics"] if name == "Ω-Net" else base[key][name]
        r = b[field]
        rows.append((name, name, r["mean"] * multiplier, [v * multiplier for v in r["values"]]))
    return rows


def generated(theme, folder, s, base, spec, design):
    a, d = s["runs"]["L4_A"], s["runs"]["L4_D"]
    ref = design["thresholds"]["floors"]
    ordinals = ("first", "second", "third", "fourth", "fifth")

    def ranking(hw):
        scores = group(s, base, hw + "_A", "rmsd")
        result = next(value for name, _, value, _ in scores if name == "Ω-Net")
        return ordinals[sum(value < result for _, _, value, _ in scores)]

    title = f"Ω-Net ranks {ranking('M4')} on M4 Pro and {ranking('L4')} on L4 for Benchmark A RMSD"
    p = Panel(
        "benchmark",
        theme,
        folder,
        title,
        f"M4 Pro and L4    ·    FP32    ·    {len(a['seeds'])} seeds per model    ·    {a['sample_count']['test']} cases on A, {d['sample_count']['test']} on D    ·    {spec['training']['budgets_s']['A']} s and {spec['training']['budgets_s']['D']} s per seed",
        ["omega_summary.json", "benchmarks.json", "design.json", "acceptance.json"],
    )
    metrics = [
        ("A", "rmsd", "Aligned RMSD", "Reflection permitted    ·    lower is better", 2, None),
        (
            "A",
            "agreement",
            "Distance agreement",
            "Fraction of accepted distances    ·    higher is better",
            3,
            None,
        ),
        (
            "D",
            "dist",
            "Distance error",
            f"Relative Frobenius norm    ·    stress reference at {ref['smacof_dist']:.3f}",
            3,
            ref["smacof_dist"],
        ),
        (
            "D",
            "sq",
            "Squared-distance error",
            f"Relative Frobenius norm    ·    lower bound at {ref['rigorous_sq_floor']:.3f}",
            3,
            ref["rigorous_sq_floor"],
        ),
    ]
    for row, (task, field, heading, detail, digits, rule) in enumerate(metrics):
        groups = [group(s, base, hw + "_" + task, field) for hw in ("M4", "L4")]
        largest = max(max([mean, *dots]) for entries in groups for _, _, mean, dots in entries)
        for col, data in enumerate(groups):
            hw = ("M4 Pro", "L4")[col]
            p.barseries(
                row * 2 + col,
                f"{hw}   /   {task}   /   {heading}",
                detail,
                data,
                digits,
                rule=rule,
                upper=1.31 * largest,
            )
    p.save()


def public(theme, folder, s, base, spec, design):
    r1, r2 = s["runs"]["L4_R1"], s["runs"]["L4_R2"]
    a = r1["metrics"]
    size = int(a["pairs"]["values"][0])
    calls = sum(a["called"]["values"])
    hit = sum(a["hits"]["values"])
    performance = display(a["hits"]["mean"], 1)
    if hit:
        title = f"Ω-Net recovers {performance} of {size} long-range pairs per seed at {100 * hit / calls:.2f}% pooled precision"
    elif all(max(dots) == 0 for _, _, _, dots in group(s, base, "L4_R1", "contacts")):
        title = f"Long-range recovery on R1 is {int(hit)} of {size} for each of the {len(MODELS)} models"
    else:
        title = f"Ω-Net misses all {size} long-range pairs on R1"
    unique = s["repeated_inputs"]["splits"]["test"]["unique"]
    p = Panel(
        "public",
        theme,
        folder,
        title,
        f"NVIDIA L4    ·    FP32    ·    {len(r1['seeds'])} seeds    ·    {spec['training']['budgets_s']['R1']} s per seed    ·    {r1['sample_count']['test']} PDB structures ({unique} distinct inputs)    ·    {r2['sample_count']['test']} QM9 conformations",
        ["omega_summary.json", "benchmarks.json", "public.json", "r1_inputs.json"],
    )
    p.barseries(
        0,
        "R1   /   Rigid RMSD  (Å)",
        "Proper rotation    ·    lower is better",
        group(s, base, "L4_R1", "rmsd"),
    )
    count_data = [
        (label, model, a[field]["mean"], a[field]["values"])
        for label, model, field in (
            ("True pairs", "Reference", "pairs"),
            ("Predicted", "Ω-Net", "called"),
            ("Correct", "Ω-Net", "hits"),
        )
    ]
    p.barseries(
        1,
        "R1   /   Long-range pairs per seed",
        f"Ω-Net    ·    {hit:,} correct out of {calls:,} calls across all seeds    ·    bars show means",
        count_data,
        integer=True,
        fmt=lambda v: simple(v, 1),
    )
    p.barseries(
        2,
        "R2   /   Rigid RMSD  (Å)",
        "Proper rotation    ·    lower is better",
        group(s, base, "L4_R2", "rmsd"),
        3,
    )
    p.barseries(
        3,
        "R2   /   Mean bond error  (Å)",
        "Absolute error on the original edge set    ·    lower is better",
        group(s, base, "L4_R2", "bond"),
        3,
    )
    p.save()


def scaling(theme, folder, s, base, spec, design):
    data = read(PLAN / "scaling.json")["rows"]
    last = s["systems"]["A100"]["rows"][-1]
    count = sum(len(v["rows"]) for v in s["systems"].values())
    cutoff = spec["systems"]["fit_min"]
    title = f"Ω-Net reaches {last['N']:,} vertices on A100 with {last['peak_bytes'] / 1e9:.1f} GB of forward memory"
    p = Panel(
        "scaling",
        theme,
        folder,
        title,
        f"M4 Pro, L4 and A100    ·    FP32    ·    {count} Ω-Net measurements    ·    One seed and input per order    ·    Ω-Net fits use N ≥ {cutoff:,}    ·    Lines use exact orders. Nearby markers shift sideways.    ·    Last point = last completed forward pass",
        ["omega_summary.json", "scaling.json", "acceptance.json"],
        wide=True,
    )
    for i, hw in enumerate(HARDWARE):
        for j, key in enumerate(["ms", "peak_bytes"]):
            p.curves(i + j * 3, hw, key, data, s["systems"][hw])
    p.save()


def systems(theme, folder, s, base, spec, design):
    a = s["runs"]["L4_A"]
    peak = a["metrics"]["peak_mib"]["mean"]
    n = len(spec["parity"]["order"])
    replay = s["systems"]["L4"]["small"]
    reps = len(next(iter(replay.values()))["replay"]["step"]["times_ms"])
    parity = []
    for hw in ("CPU", "L4", "A100"):
        for name, panels in (
            ("initial", (s["primary"], s["challenge"])),
            ("fitted", s["fitted"]["parity"].values()),
        ):
            points = [
                row["max_gradient"] * 1e6
                for panel in panels
                if hw in panel
                for row in panel[hw]["rows"].values()
            ]
            parity.append((hw + "\n" + name, "Ω-Net", max(points), points))
    counts = [len(dots) for _, _, _, dots in parity]
    require(len(set(counts[1:])) == 1, "shared replay coverage")
    ratio = base["L4_A"]["KBC-Net"]["peak_mib"]["mean"] / peak
    threshold = spec["parity"]["relative_error_strict"] * 1e6
    title = (
        f"Ω-Net averages {peak:.0f} MiB of peak memory in L4 training, {100 * (1 - 1 / ratio):.1f}% below KBC-Net"
        if ratio >= 1
        else f"Ω-Net averages {peak:.0f} MiB of peak memory in L4 training"
    )
    p = Panel(
        "systems",
        theme,
        folder,
        title,
        f"FP32    ·    {len(a['seeds'])} training seeds    ·    {reps} CUDA replays per shape    ·    {n} orders per validation set    ·    M4 Pro, CPU, L4 and A100",
        ["omega_summary.json", "benchmarks.json", "acceptance.json"],
    )
    p.barseries(
        0,
        "L4   /   Peak training allocation  (MiB)",
        "Benchmark A    ·    mean of per-seed peaks with validation",
        group(s, base, "L4_A", "peak_mib"),
        0,
        integer=True,
    )
    timings = []
    for order, row in replay.items():
        timings.extend(
            [
                (f"{order} · live", "Reference", row["live"]["step_ms"], []),
                (f"{order} · graph", "Ω-Net", row["replay"]["step"]["median_ms"], []),
            ]
        )
    p.barseries(
        1,
        "L4   /   Fixed-input step  (ms)",
        "Ω-Net median    ·    coordinate loss    ·    dashed line at the step target",
        timings,
        2,
        rule=spec["systems"]["step_ms_strict"],
    )
    real = []
    for key in ["L4_R1", "L4_R2"]:
        for name, model, mean, dots in group(
            s, base, key, "step_mean_ms", models=["KBC-Net", "Ω-Net"]
        ):
            real.append((key[-2:] + " · " + name, model, mean, dots))
    p.barseries(
        2,
        "L4   /   Actual training step  (ms)",
        "Task loss and optimizer    ·    training time divided by update count",
        real,
        1,
    )
    p.barseries(
        3,
        "Maximum relative gradient error vs Metal  (ppm)",
        f"CPU at initialization uses {counts[0]} cases    ·    {counts[1]} per other group    ·    limit of {simple(threshold)} ppm",
        parity,
        2,
        rule=threshold,
    )
    p.save()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--partial", action="store_true")
    parser.add_argument("--figure", choices=["benchmark", "public", "scaling", "systems"])
    args = parser.parse_args()
    base = archived()
    spec = read(PLAN / "acceptance.json")
    design = read(PLAN / "design.json")
    summary = read((Path(".cache") if args.partial else ROOT) / "omega_summary.json")
    require(summary["partial"] == args.partial, "plot input state")
    folder = Path(".cache/figures") if args.partial else Path("figures")
    for slug, fn, needed in [
        ("scaling", scaling, set()),
        ("public", public, {"L4_R1", "L4_R2"}),
        ("benchmark", generated, {"M4_A", "M4_D", "L4_A", "L4_D"}),
        ("systems", systems, {"L4_R1", "L4_R2", "L4_A"}),
    ]:
        if args.figure and slug != args.figure:
            continue
        if args.partial and not needed <= set(summary["runs"]):
            continue
        for theme in THEMES:
            fn(theme, folder, summary, base, spec, design)


if __name__ == "__main__":
    main()
