# (c) 2026 Vlad-Andrei Pomirleanu
"""Publication panels with measured label extents."""

import os, math
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib.ticker import FixedLocator, FuncFormatter, MaxNLocator, NullLocator

AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"
THEMES = {
    "dark": ("#141618", "#F3F5F7", "#9EA4AE", "#262A30", "#343A42", "#9EA4AE"),
    "light": ("#FFFFFF", "#111317", "#5A606B", "#E6E8EC", "#C8CDD5", "#6B7280"),
}
COLORS = {
    "Dense": "#E83E8C",
    "Pairmixer": "#FF6B2B",
    "EGNN": "#00C49A",
    "GMT-v1": "#F5A623",
    "BMH-Net": "#8E95A0",
    "KBC-Net": "#7299DA",
    "Omega-Net": "#9867E9",
    "Omega2-Net": "#13BFC8",
    "Xi-Net": "#B87949",
    "Sigma-Net": "#2E86FF",
}
NAMES = {k: k for k in COLORS} | {
    "Omega-Net": "Ω-Net",
    "Omega2-Net": "Ω²-Net",
    "Xi-Net": "Ξ-Net",
    "Sigma-Net": "Σ-Net",
}
ABBR = {
    "KBC-Net": "KBC",
    "BMH-Net": "BMH",
    "Omega-Net": "Ω",
    "Omega2-Net": "Ω²",
    "Xi-Net": "Ξ",
    "Sigma-Net": "Σ",
    "GMT-v1": "GMT-v1",
    "Pairmixer": "Pairmixer",
    "Dense": "Dense",
    "EGNN": "EGNN",
}
mpl.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans"],
        "font.size": 10.5,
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
    return fmt(x, 2) + " ms" if x < 1000 else fmt(x / 1000, 2) + " s"


def spread(ys, gap, low=0.04, high=0.96):
    p = np.asarray(ys)
    order = np.argsort(p, kind="stable")
    if len(ys) < 2:
        return np.clip(p, low, high)
    gap = min(gap, (high - low) / (len(p) - 1))
    v = np.clip(p[order], low, high)
    # Isotonic fit of the endpoint heights after the prescribed minimum spacing.
    blocks = []
    for i, x in enumerate(v - np.arange(len(v)) * gap):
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
    def __init__(self, slug, theme, folder, title, subtitle, sources, footnote, size=(18.0, 12.0)):
        self.slug = slug
        self.theme = theme
        self.folder = Path(folder)
        self.bg, self.ink, self.muted, self.grid, self.spine, self.floor = THEMES[theme]
        self.fig = plt.figure(figsize=size, facecolor=self.bg)
        self.texts = []
        self.title(0.035, 0.966, title, 15.8, True)
        self.title(0.035, 0.930, subtitle, 10.5, color=self.muted)
        self.title(0.035, 0.057, footnote, 9.0, color=self.muted)
        self.title(
            0.035, 0.032, "Source files    " + "    ·    ".join(sources), 8.5, color=self.muted
        )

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

    def axis(self, box, title):
        ax = self.fig.add_axes(box, facecolor=self.bg)
        self.title(box[0], box[1] + box[3] + 0.029, title, 11.3, True)
        ax.tick_params(which="both", length=0, pad=6, colors=self.muted, labelsize=9)
        for k, v in ax.spines.items():
            v.set_visible(k == "bottom")
            if k == "bottom":
                v.set_linewidth(0.8)
                v.set_color(self.spine)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=self.grid, lw=0.7)
        ax.xaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_minor_locator(NullLocator())
        return ax

    def add_bar(self, ax, i, y, color):
        if not y > 0:
            return
        xunit = ax.bbox.width / (ax.get_xlim()[1] - ax.get_xlim()[0])
        yunit = ax.bbox.height / (ax.get_ylim()[1] - ax.get_ylim()[0])
        radius = min(0.145, 0.45 * y * yunit / xunit)
        aspect = xunit / yunit
        cap = aspect * radius
        width = 0.56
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
        )
        patch.set_clip_path(Rectangle((i - width / 2, 0), width, y, transform=ax.transData))
        ax.add_patch(patch)

    def bars(self, ax, series, nd=3, rule=None, percent=False, showdots=True, labels=ABBR):
        # Each entry gives a category, its observations and the palette key.
        allvals = [float(v) for _, vlist, _ in series for v in vlist if v is not None]
        high = max([0.0, *allvals, rule or 0.0])
        cap = 1.34 * high if high > 0 else 1.0
        ax.set_ylim(0, cap)
        ax.set_xlim(-0.60, len(series) - 0.40)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=4, min_n_ticks=3))
        ax.yaxis.set_major_formatter(
            FuncFormatter(lambda x, _: fmt(x, 4) + ("%" if percent else ""))
        )
        if percent:
            ticks = MaxNLocator(nbins=4, min_n_ticks=3).tick_values(0, min(cap, 100.0))
            ax.yaxis.set_major_locator(
                FixedLocator([q for q in ticks if 0 <= q <= min(cap, 100.0)])
            )
        if rule is not None:
            ax.axhline(rule, color=self.floor, linestyle=(0, (4, 4)), lw=1.0, zorder=1)
        ax.set_xticks(
            np.arange(len(series)), labels=[labels.get(k, k) for k, _, _ in series], fontsize=8.4
        )
        for tick, (key, _, color) in zip(ax.get_xticklabels(), series, strict=True):
            if color == "Sigma-Net":
                tick.set_color(self.ink)
                tick.set_weight("bold")
        for i, (category, raw, key) in enumerate(series):
            vals = [float(v) for v in raw if v is not None]
            top = max(vals, default=0.0)
            value = float(np.mean(vals)) if vals else 0.0
            self.add_bar(ax, i, value, COLORS.get(key, key))
            if vals and showdots:
                dx = np.linspace(-0.15, 0.15, len(vals)) if len(vals) > 1 else np.zeros(1)
                ax.scatter(
                    i + dx,
                    vals,
                    s=24,
                    color=self.ink,
                    edgecolor=self.bg,
                    linewidth=0.9,
                    alpha=0.72,
                    clip_on=False,
                    zorder=4,
                )
            offset = 7.6 if showdots else 5.2
            if rule is not None and rule > top:
                delta = (rule - top) * ax.bbox.height / cap * 72 / self.fig.dpi
                if delta < 19:
                    offset = max(offset, delta + 3.0)
            label = (f"{value:.{nd}f}" + ("%" if percent else "")) if vals else "—"
            t = ax.annotate(
                label,
                (i, top),
                xytext=(0, offset),
                textcoords="offset points",
                va="bottom",
                ha="center",
                fontsize=8.6,
                fontweight="bold",
                color=self.ink if vals else self.muted,
                clip_on=False,
            )
            self.texts.append(t)

    def lines(self, ax, series, key, maximum):
        memory = key.endswith("bytes")
        ax.set_xscale("log", base=2)
        ax.set_yscale("log", base=10)
        ax.set_xlim(220, maximum * 1.14)
        markers = []
        for name in COLORS:
            rows = series.get(name, {})
            data = sorted(
                (int(n), r[key] / (1e9 if memory else 1.0))
                for n, r in rows.items()
                if r.get(key) and r[key] > 0 and 256 <= int(n) <= maximum
            )
            if not data:
                continue
            u, v = zip(*data)
            ax.plot(
                u,
                v,
                color=COLORS[name],
                lw=2.4,
                marker="o",
                ms=6.0,
                mec=self.bg,
                mew=1.2,
                zorder=5 if name == "Sigma-Net" else 3,
            )
            markers.append((name, u[-1], v[-1]))
        ax.margins(y=0.12)
        ax.set_xticks([256, 1024, 4096, 16384, maximum])
        ax.xaxis.set_major_formatter(FuncFormatter(lambda n, _: f"{n:,.0f}"))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_minor_locator(NullLocator())
        ax.tick_params(axis="x", labelsize=8.2)
        lo, hi = ax.get_ylim()
        p = np.arange(math.floor(math.log10(lo)), math.ceil(math.log10(hi)) + 1)
        ticks = [10.0**q for q in p if lo <= 10.0**q <= hi]
        if len(ticks) < 3:
            ticks = sorted(x for q in p for x in (10.0**q, 3.0 * 10.0**q) if lo <= x <= hi)
        ax.yaxis.set_major_locator(FixedLocator(ticks))
        ax.yaxis.set_major_formatter(
            FuncFormatter(lambda x, _: fmt(x, 4) + " GB" if memory else duration(x))
        )
        xy = [
            ax.transAxes.inverted().transform(ax.transData.transform((x, y))) for _, x, y in markers
        ]
        levels = spread([q[1] for q in xy], 14.5 * self.fig.dpi / (72 * ax.bbox.height))
        for (name, _, _), (x, y), level in zip(markers, xy, levels, strict=True):
            ax.plot(
                [x, 1.016, 1.053],
                [y, level, level],
                color="#6E7681",
                lw=0.7,
                clip_on=False,
                transform=ax.transAxes,
                zorder=1,
            )
            ax.scatter(
                [1.074],
                [level],
                s=22,
                marker="s",
                color=COLORS[name],
                edgecolors="none",
                transform=ax.transAxes,
                clip_on=False,
                zorder=4,
            )
            text = ax.text(
                1.235,
                level,
                NAMES[name],
                ha="right",
                va="center",
                color=self.ink if name == "Sigma-Net" else self.muted,
                fontsize=8.6,
                weight="bold" if name == "Sigma-Net" else "normal",
                clip_on=False,
                transform=ax.transAxes,
            )
            self.texts.append(text)

    def save(self):
        self.fig.canvas.draw()
        renderer = self.fig.canvas.get_renderer()
        canvas = self.fig.bbox
        items = list(self.texts)
        for ax in self.fig.axes:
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
                raise ValueError(f"{self.slug} clipped {t.get_text()}")
            for old, word in boxes:
                if old.overlaps(box):
                    raise ValueError(f"{self.slug} collision {word} / {t.get_text()}")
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
