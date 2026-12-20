# (c) 2026 Vlad-Andrei Pomirleanu
"""DeepMind-style publication panels with strict bounding-box overlap verification."""

import math
import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.ticker import FixedLocator, FuncFormatter, MaxNLocator, NullLocator

AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"
THEMES = {
    "dark": ("#141618", "#F3F5F7", "#9CA3AF", "#262A30", "#383E47", "#7D8590"),
    "light": ("#FFFFFF", "#111317", "#57606A", "#E6E8EC", "#C4C9D2", "#6E7781"),
}
COLORS = {
    "Dense": "#E83E8C",
    "Pairmixer": "#F97316",
    "EGNN": "#00BFA5",
    "GMT-v1": "#EAB308",
    "BMH-Net": "#8B93A1",
    "KBC-Net": "#6384E4",
    "Omega-Net": "#9B5DE5",
    "Omega2-Net": "#06B6D4",
    "Xi-Net": "#C47D4E",
    "Sigma-Net": "#607D94",
    "Theta-Net": "#FF6B35",
    "Theta-Net v2": "#1A73E8",
}
NAMES = {k: k for k in COLORS} | {
    "Omega-Net": "Ω-Net",
    "Omega2-Net": "Ω²-Net",
    "Xi-Net": "Ξ-Net",
    "Sigma-Net": "Σ-Net",
    "Theta-Net": "Θ-Net v1",
    "Theta-Net v2": "Θ-Net v2",
}
SHORT = {
    "Dense": "Dense",
    "Pairmixer": "Pairmix.",
    "Omega-Net": "Ω-Net",
    "Sigma-Net": "Σ-Net",
    "Theta-Net": "Θ-v1",
    "Theta-Net v2": "Θ-v2",
}

mpl.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 10.0,
        "axes.unicode_minus": True,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "pdf.compression": 8,
        "figure.dpi": 108,
        "savefig.dpi": 300,
        "axes.formatter.useoffset": False,
        "axes.formatter.use_mathtext": False,
        "text.usetex": False,
    }
)


def fmt(x, digits=3):
    return f"{x:,.{digits}f}".rstrip("0").rstrip(".") if digits else f"{x:,.0f}"


def duration(x):
    return fmt(x, 1) + " ms" if x < 1000 else fmt(x / 1000, 2) + " s"


def order_str(n):
    n = int(round(n))
    if n < 1024:
        return str(n)
    if n % 1024 == 0:
        return f"{n // 1024}k"
    return f"{n:,}"


def spread(ys, gap, low=0.02, high=0.98):
    p = np.asarray(ys, dtype=float)
    order = np.argsort(p, kind="stable")
    if len(ys) < 2:
        return np.clip(p, low, high)
    gap = min(gap, (high - low) / (len(p) - 1))
    v = np.clip(p[order], low, high)
    blocks = []
    for x in v - np.arange(len(v)) * gap:
        blocks.append([x, 1])
        while len(blocks) > 1 and blocks[-2][0] > blocks[-1][0]:
            a, n = blocks.pop()
            b, m = blocks.pop()
            blocks.append([(a * n + b * m) / (n + m), n + m])
    levels = np.concatenate([np.full(n, a) for a, n in blocks])
    solution = np.clip(levels, low, high - (len(v) - 1) * gap) + np.arange(len(v)) * gap
    out = np.empty_like(p, dtype=float)
    out[order] = solution
    return out


class Figure:
    def __init__(self, slug, theme, folder, title, subtitle, sources, footnote, size=(19.2, 12.6), num=1):
        self.slug = slug
        self.theme = theme
        self.folder = Path(folder)
        self.bg, self.ink, self.muted, self.grid, self.spine, self.floor = THEMES[theme]
        self.primary = "#4DA3FF" if theme == "dark" else "#1A73E8"
        self.v1_col = "#FF8559" if theme == "dark" else "#EA580C"
        self.teal = "#2DD4BF" if theme == "dark" else "#00897B"
        self.fig = plt.figure(figsize=size, facecolor=self.bg)
        self.texts = []
        self.title(0.032, 0.982, f"Θ-Net v2   ·   APPLE M4 PRO / FP32", 8.8, True, color=self.primary)
        self.title(0.968, 0.982, f"PLATE  {num:02d} / 04", 8.8, True, color=self.muted, ha="right")
        self.title(0.032, 0.955, title, 15.8, True)
        self.title(0.032, 0.920, subtitle, 9.8, color=self.muted)
        self.title(0.032, 0.048, footnote, 8.6, color=self.muted)
        self.title(
            0.032,
            0.024,
            "Sources:  " + "   ·   ".join(sources) + f"   ·   {AUTHOR}",
            8.2,
            color=self.muted,
        )

    def color_of(self, name):
        if name == "Theta-Net v2":
            return self.primary
        if name == "Theta-Net":
            return self.v1_col
        return COLORS.get(name, name)

    def title(self, x, y, label, size, bold=False, color=None, **kw):
        t = self.fig.text(
            x,
            y,
            label,
            va="top",
            fontsize=size,
            fontweight="bold" if bold else "normal",
            color=color or self.ink,
            **kw,
        )
        self.texts.append(t)
        return t

    def axis(self, box, title, grid_axis="y"):
        ax = self.fig.add_axes(box, facecolor=self.bg)
        self.title(box[0], box[1] + box[3] + 0.026, title, 10.9, True)
        ax.tick_params(which="both", length=0, pad=5, colors=self.muted, labelsize=8.6)
        for k, v in ax.spines.items():
            if grid_axis == "x":
                v.set_visible(k == "left")
            else:
                v.set_visible(k == "bottom")
            v.set_linewidth(0.85)
            v.set_color(self.spine)
        ax.set_axisbelow(True)
        if grid_axis == "both":
            ax.grid(axis="both", color=self.grid, lw=0.7)
        elif grid_axis in ("x", "y"):
            ax.grid(axis=grid_axis, color=self.grid, lw=0.75)
        ax.xaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_minor_locator(NullLocator())
        return ax

    def add_bar(self, ax, i, y, color, base=0.0, width=0.56):
        if not y > base:
            return
        xunit = ax.bbox.width / (ax.get_xlim()[1] - ax.get_xlim()[0])
        yunit = ax.bbox.height / (ax.get_ylim()[1] - ax.get_ylim()[0])
        height = y - base
        radius = min(0.125, 0.40 * height * yunit / xunit)
        aspect = xunit / yunit
        cap = aspect * radius
        patch = FancyBboxPatch(
            (i - width / 2, base - cap),
            width,
            height + cap,
            boxstyle=f"round,pad=0,rounding_size={radius}",
            mutation_aspect=aspect,
            facecolor=color,
            lw=0,
            clip_on=True,
            zorder=2,
        )
        patch.set_clip_path(Rectangle((i - width / 2, base), width, height, transform=ax.transData))
        ax.add_patch(patch)

    def bars(self, ax, series, nd=3, rule=None, percent=False, showdots=True, labels=SHORT, ymin=0.0, fontsize=8.0):
        allvals = [float(v) for _, vlist, _ in series for v in vlist if v is not None]
        high = max([ymin + 1e-6, *allvals, rule or ymin])
        span = high - ymin
        cap = ymin + 1.35 * span if span > 0 else ymin + 1.0
        ax.set_ylim(ymin, cap)
        ax.set_xlim(-0.58, len(series) - 0.42)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=4, min_n_ticks=3))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: fmt(x, 4) + ("%" if percent else "")))
        if percent:
            ticks = MaxNLocator(nbins=4, min_n_ticks=3).tick_values(ymin, min(cap, 100.0))
            ax.yaxis.set_major_locator(FixedLocator([q for q in ticks if ymin <= q <= min(cap, 100.0)]))
        if rule is not None:
            ax.axhline(rule, color=self.floor, linestyle=(0, (4, 3)), lw=1.0, zorder=1)
        ax.set_xticks(np.arange(len(series)), labels=[labels.get(k, k) for k, _, _ in series], fontsize=fontsize)
        for tick, (key, _, color) in zip(ax.get_xticklabels(), series, strict=True):
            if color == "Theta-Net v2" or key == "Theta-Net v2":
                tick.set_color(self.ink)
                tick.set_weight("bold")
        for i, (category, raw, key) in enumerate(series):
            vals = [float(v) for v in raw if v is not None]
            top = max(vals, default=ymin)
            value = float(np.mean(vals)) if vals else ymin
            self.add_bar(ax, i, value, self.color_of(key), base=ymin)
            if vals and showdots:
                dx = np.linspace(-0.13, 0.13, len(vals)) if len(vals) > 1 else np.zeros(1)
                ax.scatter(
                    i + dx,
                    vals,
                    s=17,
                    color=self.ink,
                    edgecolor=self.bg,
                    linewidth=0.8,
                    alpha=0.82,
                    clip_on=False,
                    zorder=4,
                )
            offset = (6.5 + (6.0 if (i % 2 == 1 and fontsize < 7.6) else 0.0)) if showdots else 4.5
            if rule is not None and rule > top:
                delta = (rule - top) * ax.bbox.height / (cap - ymin) * 72 / self.fig.dpi
                if delta < 15:
                    offset = max(offset, delta + 3.0)
            label = (f"{value:.{nd}f}" + ("%" if percent else "")) if vals else "—"
            is_v2 = key == "Theta-Net v2" or category == "Theta-Net v2"
            t = ax.annotate(
                label,
                (i, top),
                xytext=(0, offset),
                textcoords="offset points",
                va="bottom",
                ha="center",
                fontsize=fontsize,
                bbox=dict(facecolor=self.bg, edgecolor="none", pad=0.25),
                fontweight="bold" if is_v2 else "normal",
                color=self.ink if vals else self.muted,
                clip_on=False,
            )
            self.texts.append(t)

    def save(self):
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        canvas = self.fig.bbox
        items = list(self.texts)
        for ax in self.fig.axes:
            if not ax.axison:
                continue
            for t in ax.get_xticklabels() + ax.get_yticklabels():
                if not t.get_visible() or not t.get_text():
                    continue
                center = t.get_window_extent(renderer).get_points().mean(axis=0)
                if (
                    ax.bbox.x0 - 0.5 <= center[0] <= ax.bbox.x1 + 0.5
                    or ax.bbox.y0 - 0.5 <= center[1] <= ax.bbox.y1 + 0.5
                ):
                    items.append(t)
        boxes = []
        for t in items:
            box = t.get_window_extent(renderer)
            if box.x0 < 0 or box.y0 < 0 or box.x1 > canvas.width or box.y1 > canvas.height:
                raise ValueError(f"{self.slug} clipped {t.get_text()!r}")
            for old, word in boxes:
                if old.overlaps(box):
                    raise ValueError(f"{self.slug} collision {word!r} / {t.get_text()!r}")
            boxes.append((box, t.get_text()))
        self.folder.mkdir(exist_ok=True, parents=True)
        target = self.folder / (self.slug + "_" + self.theme)
        self.fig.savefig(
            target.with_suffix(".png"),
            dpi=300,
            facecolor=self.bg,
            metadata={"Software": "Matplotlib", "Author": AUTHOR},
        )
        if self.theme == "light":
            self.fig.savefig(
                target.with_suffix(".pdf"),
                facecolor=self.bg,
                metadata={
                    "Creator": "Matplotlib",
                    "Author": AUTHOR,
                    "CreationDate": None,
                    "ModDate": None,
                },
            )
        plt.close(self.fig)
        print(target, len(boxes), "checked text extents", flush=True)
