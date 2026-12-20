# (c) 2026 Vlad-Andrei Pomirleanu
"""Render the four publication figures from checked records."""

import argparse
import math
import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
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
        self.tall = slug in ("benchmark", "public")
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
            if model == "Ω²-Net":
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

    def save(self):
        target = self.folder / ("omega2_" + self.slug + "_" + self.theme)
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


SERIES["Ω²-Net"] = "#13BFC8"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def render(s, theme):
    from verify_omega2 import read
    from phase import evaluate

    base = read("protocol/controls.json")
    folder = Path("figures")

    def bars(label, field):
        rows = []
        for m in MODELS + ["Ω²-Net"]:
            dots = base.get(label, {}).get(m, {}).get({"recall":"contacts","fp":"false_positive"}.get(field,field) if label=="L4_R1" else field, {})
            dots = dots.get("values", []) if isinstance(dots, dict) else []
            if m in s["groups"].get(label, {}):
                dots = [r[field] for r in s["groups"][label][m].values() if r[field] is not None]
            if dots:
                rows.append((m, m, float(np.mean(dots)), dots))
        return rows

    def panel(slug, title, subtitle):
        return Panel(
            slug,
            theme,
            folder,
            title,
            subtitle,
            ["combined.json", "controls.json", "qualified.json", "split_check.json"],
            wide=slug == "systems",
        )

    def draw(p, j, title, context, rows, nd=2):
        if rows:
            p.barseries(j, title, context, rows, nd)
        else:
            p.axis(j, title, "No qualifying observations").set_axis_off()

    p = panel(
        "benchmark",
        "L4 peak memory stays below 350 MiB, but Pairmixer has lower RMSD",
        "M4 Pro and L4   /   FP32   /   Three seeds per complete series   /   Lower values are preferable",
    )
    for j, (label, field, title) in enumerate(
        [
            ("M4_A", "rmsd", "A · M4 Pro"),
            ("L4_A", "rmsd", "A · L4"),
            ("M4_D", "dist", "D · M4 Pro"),
            ("L4_D", "dist", "D · L4"),
            ("M4_D", "sq", "D · M4 Pro"),
            ("L4_D", "sq", "D · L4"),
            ("L4_A", "peak_mib", "A · Peak memory"),
            ("L4_A", "latency_ms", "A · Prediction time"),
        ]
    ):
        if j==7:
            ax=p.axis(j,"A · L4 memory and latency","Mean prediction time (ms) against peak allocation (MiB)")
            vals=sorted((y,x,m) for (m,_,x,_),(_,_,y,_) in zip(bars(label,'peak_mib'),bars(label,'latency_ms')))
            ax.set_xscale("log")
            ax.set_xlim(140,40000)
            ax.set_xticks([200,500,1000,2000,5000],["200","500","1,000","2,000","5,000"])
            top=max(y for y,_,_ in vals)*1.12
            ax.set_ylim(0,top)
            for (y,x,m),h in zip(vals,spaced([v[0]/top for v in vals],.145,.08,.92)):
                ax.plot(x,y,'o',color=SERIES[m],mec=p.bg,ms=8)
                ax.annotate('',(x,y),xytext=(.735,h),textcoords='axes fraction',arrowprops=dict(arrowstyle='-',lw=.7,color='#6E7681'))
                ax.plot(.75,h,'s',ms=5,color=SERIES[m],transform=ax.transAxes)
                p.notes.append(ax.text(.995,h,m,transform=ax.transAxes,ha='right',va='center',color=p.ink,fontsize=9))
            continue
        draw(
            p,
            j,
            title,
            dict(
                rmsd="Rigid RMSD",
                dist="Relative distance error",
                sq="Relative squared distance error",
                peak_mib="L4 · MiB",
                latency_ms="L4 · ms",
            )[field],
            bars(label, field),
            3 if field in ("dist", "sq") else 2,
        )
    p.save()
    p = panel(
        "public",
        "No long-range hits on R1 across three seeds",
        "L4   /   FP32   /   Three seeds per complete series   /   Undefined ratios omitted",
    )
    for j, (label, field) in enumerate(
        [
            ("R1", "rmsd"),
            ("R2", "rmsd"),
            ("R1", "reflected"),
            ("R2", "reflected"),
            ("Holdout", "rmsd"),
            ("R1", "precision"),
            ("R1", "recall"),
            ("R1", "fp"),
        ]
    ):
        if label=="Holdout":
            check=read("results/split_check.json")
            draw(p,j,"R1-Holdout · Split rejected","Complete cases by split · no shared coverage",[(k,"Reference",sum(v),[]) for k,v in check["counts"].items()],0)
            continue
        draw(
            p,
            j,
            label
            + " · "
            + dict(
                rmsd="Rigid RMSD",
                reflected="Reflection fraction",
                precision="Precision",
                recall="Recall",
                fp="False positives",
            )[field],
            "Mean across seeds",
            bars("L4_" + label, field),
            3 if field in ("reflected", "precision", "recall") else 2,
        )
    p.save()
    p = panel(
        "systems",
        "All 18 fitted comparisons meet the relative error limit",
        "FP32   /   Frozen validation weights at seed zero   /   Each parity series contains six cases",
    )
    for j, label in enumerate(("M4_A", "L4_A", "L4_R1", "L4_R2")):
        ctrl = s["ablations"].get(label, {})
        draw(
            p,
            j,
            label.replace("_", " · "),
            "Validation RMSD · one omission per bar",
            [
                (k.replace("omit_", ""), "Reference" if k != "full" else "Ω²-Net", r["rmsd"], [])
                for k, r in ctrl.items()
            ],
        )
    cnt = s["ablations"].get("L4_A", {}).get("full", {}).get("sheets", {})
    draw(
        p,
        4,
        "Selected sheet",
        "L4 · A validation cases",
        [(str(i + 1), "Ω²-Net", cnt.get(i, cnt.get(str(i), 0)), []) for i in range(4)],
        0,
    )
    vals = []
    for key, label in read("protocol/qualified.json").items():
        if label in ("cpu", "L4", "A100-80GB"):
            v = [1e6 * max(r["outputs"], r["gradients"]) for r in evaluate(key)["fitted"]]
            vals.append((label, "Ω²-Net", np.mean(v), v))
    p.barseries(5, "Fitted parity", "Relative error in parts per million", vals, rule=10)
    p.save()
    p = panel(
        "scaling",
        "A100 reaches 65,536 with a 43.56 GB update peak",
        "Ω²-Net   /   FP32   /   One process per order   /   Measured points only",
    )
    for j, (field, title) in enumerate(
        zip(
            ("ms", "peak_bytes", "step_ms", "step_peak_bytes"),
            ("Forward time", "Forward memory", "Update time", "Update memory"),
        )
    ):
        ax = p.axis(j, title, "Logarithmic axes")
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.set_xlim(220, 2**20)
        ticks = [256, 1024, 4096, 16384, 65536]
        ax.set_xticks(ticks, [f"{n:,}" for n in ticks])
        ax.yaxis.set_major_formatter(
            FuncFormatter(
                lambda y, _, field=field: (
                    (f"{y / 1000:g} s" if y >= 1000 else f"{y:g} ms")
                    if field.endswith("ms")
                    else f"{y:g} GB"
                )
            )
        )
        ends = []
        for hw, grid in sorted(s["grids"].items()):
            pts = sorted(
                (int(n), r[field] / (1 if field.endswith("ms") else 1e9))
                for n, r in grid.items()
                if r.get(field)
            )
            if not pts:
                continue
            color = {"M4": "#9363F6", "L4": "#2E86FF", "A100-80GB": "#13BFC8"}[hw]
            ax.plot(*zip(*pts), lw=2.4, marker="o", ms=6, mec=p.bg, mew=1.2, color=color)
            ends.append((pts[-1][1], pts[-1][0], hw, color))
        ends.sort()
        lo,hi=ax.get_ylim()
        ax.yaxis.set_major_locator(FixedLocator([10.**k for k in range(-4,7) if lo<=10.**k<=hi]))
        ax.yaxis.set_minor_locator(NullLocator())
        pos = [
            ax.transAxes.inverted().transform(ax.transData.transform((x, y)))[1]
            for y, x, _, _ in ends
        ]
        for (y, x, hw, c), h in zip(ends, spaced(pos, 0.15, 0.08, 0.92)):
            ax.annotate(
                "",
                (x, y),
                xytext=(0.77, h),
                textcoords="axes fraction",
                arrowprops=dict(arrowstyle="-", lw=0.7, color="#6E7681"),
            )
            ax.plot(0.78, h, "s", ms=5, color=c, transform=ax.transAxes)
            p.notes.append(
                ax.text(
                    0.995,
                    h,
                    hw,
                    transform=ax.transAxes,
                    ha="right",
                    va="center",
                    color=p.ink,
                    fontsize=9,
                )
            )
    p.save()


if __name__ == "__main__":
    from combined import collect

    s = collect()
    for theme in THEMES:
        render(s, theme)
