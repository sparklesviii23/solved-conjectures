# (c) 2026 Vlad-Andrei Pomirleanu
"""DeepMind-style publication panels with strict bounding-box overlap verification."""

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
    "Theta-Net": "#2D8CFF",
}
NAMES = {k: k for k in COLORS} | {
    "Omega-Net": "Ω-Net",
    "Omega2-Net": "Ω²-Net",
    "Xi-Net": "Ξ-Net",
    "Sigma-Net": "Σ-Net",
    "Theta-Net": "Θ-Net",
}
ABBR = {
    "KBC-Net": "KBC-Net",
    "BMH-Net": "BMH-Net",
    "Omega-Net": "Ω-Net",
    "Omega2-Net": "Ω²-Net",
    "Xi-Net": "Ξ-Net",
    "Sigma-Net": "Σ-Net",
    "Theta-Net": "Θ-Net",
    "GMT-v1": "GMT-v1",
    "Pairmixer": "Pairmixer",
    "Dense": "Dense",
    "EGNN": "EGNN",
}
SHORT = {
    "Dense": "Dense",
    "Pairmixer": "Pairmix.",
    "Omega-Net": "Ω-Net",
    "Sigma-Net": "Σ-Net",
    "Theta-Net": "Θ-Net",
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


def spread(ys, gap, low=0.03, high=0.97):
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
    def __init__(self, slug, theme, folder, title, subtitle, sources, footnote, size=(19.0, 12.6)):
        self.slug = slug
        self.theme = theme
        self.folder = Path(folder)
        self.bg, self.ink, self.muted, self.grid, self.spine, self.floor = THEMES[theme]
        self.fig = plt.figure(figsize=size, facecolor=self.bg)
        self.texts = []
        self.title(0.032, 0.968, title, 15.6, True)
        self.title(0.032, 0.933, subtitle, 10.0, color=self.muted)
        self.title(0.032, 0.050, footnote, 8.7, color=self.muted)
        self.title(
            0.032, 0.026, "Sources:  " + "   ·   ".join(sources), 8.3, color=self.muted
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

    def axis(self, box, title, grid_axis="y"):
        ax = self.fig.add_axes(box, facecolor=self.bg)
        self.title(box[0], box[1] + box[3] + 0.027, title, 11.0, True)
        ax.tick_params(which="both", length=0, pad=5, colors=self.muted, labelsize=8.7)
        for k, v in ax.spines.items():
            if grid_axis == "x":
                v.set_visible(k == "left")
            elif grid_axis == "both":
                v.set_visible(k == "bottom")
            else:
                v.set_visible(k == "bottom")
            v.set_linewidth(0.85)
            v.set_color(self.spine)
        ax.set_axisbelow(True)
        if grid_axis == "both":
            ax.grid(axis="both", color=self.grid, lw=0.7)
        else:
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
        radius = min(0.135, 0.42 * height * yunit / xunit)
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

    def add_hbar(self, ax, i, x, color, base=0.0, height=0.60):
        if not x > base:
            return
        ax.barh(
            i,
            x - base,
            left=base,
            height=height,
            color=color,
            edgecolor="none",
            zorder=2,
        )

    def bars(
        self,
        ax,
        series,
        nd=3,
        rule=None,
        percent=False,
        showdots=True,
        labels=SHORT,
        ymin=0.0,
    ):
        allvals = [float(v) for _, vlist, _ in series for v in vlist if v is not None]
        high = max([ymin + 1e-6, *allvals, rule or ymin])
        span = high - ymin
        cap = ymin + 1.33 * span if span > 0 else ymin + 1.0
        ax.set_ylim(ymin, cap)
        ax.set_xlim(-0.58, len(series) - 0.42)
        ax.yaxis.set_major_locator(MaxNLocator(nbins=4, min_n_ticks=3))
        ax.yaxis.set_major_formatter(
            FuncFormatter(lambda x, _: fmt(x, 4) + ("%" if percent else ""))
        )
        if percent:
            ticks = MaxNLocator(nbins=4, min_n_ticks=3).tick_values(ymin, min(cap, 100.0))
            ax.yaxis.set_major_locator(
                FixedLocator([q for q in ticks if ymin <= q <= min(cap, 100.0)])
            )
        if rule is not None:
            ax.axhline(rule, color=self.floor, linestyle=(0, (4, 3)), lw=1.0, zorder=1)
        ax.set_xticks(
            np.arange(len(series)), labels=[labels.get(k, k) for k, _, _ in series], fontsize=8.3
        )
        for tick, (key, _, color) in zip(ax.get_xticklabels(), series, strict=True):
            if color == "Theta-Net" or key == "Theta-Net":
                tick.set_color(self.ink)
                tick.set_weight("bold")
        for i, (category, raw, key) in enumerate(series):
            vals = [float(v) for v in raw if v is not None]
            top = max(vals, default=ymin)
            value = float(np.mean(vals)) if vals else ymin
            self.add_bar(ax, i, value, COLORS.get(key, key), base=ymin)
            if vals and showdots:
                dx = np.linspace(-0.14, 0.14, len(vals)) if len(vals) > 1 else np.zeros(1)
                ax.scatter(
                    i + dx,
                    vals,
                    s=19,
                    color=self.ink,
                    edgecolor=self.bg,
                    linewidth=0.85,
                    alpha=0.80,
                    clip_on=False,
                    zorder=4,
                )
            offset = 7.0 if showdots else 4.8
            if rule is not None and rule > top:
                delta = (rule - top) * ax.bbox.height / (cap - ymin) * 72 / self.fig.dpi
                if delta < 16:
                    offset = max(offset, delta + 3.0)
            label = (f"{value:.{nd}f}" + ("%" if percent else "")) if vals else "—"
            t = ax.annotate(
                label,
                (i, top),
                xytext=(0, offset),
                textcoords="offset points",
                va="bottom",
                ha="center",
                fontsize=8.3,
                bbox=dict(facecolor=self.bg, edgecolor="none", pad=0.45),
                fontweight="bold" if (key == "Theta-Net" or category == "Theta-Net") else "normal",
                color=self.ink if vals else self.muted,
                clip_on=False,
            )
            self.texts.append(t)

    def lines(self, ax, series, key, maximum, show_limits=True, extra_series=()):
        memory = key.endswith("bytes")
        ax.set_xscale("log", base=2)
        ax.set_yscale("log", base=10)
        ax.set_xlim(220, maximum * 1.15)
        right_markers = []
        early_markers = []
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
            is_theta = name == "Theta-Net"
            ax.plot(
                u,
                v,
                color=COLORS[name],
                lw=2.7 if is_theta else 1.9,
                marker="o",
                ms=6.4 if is_theta else 5.2,
                mec=self.bg,
                mew=1.35,
                alpha=1.0 if is_theta or u[-1] < maximum else 0.90,
                zorder=6 if is_theta else (4 if u[-1] < maximum else 3),
            )
            if u[-1] == maximum:
                right_markers.append((NAMES[name], u[-1], v[-1], COLORS[name], is_theta))
            elif show_limits:
                ax.scatter(
                    [u[-1]],
                    [v[-1]],
                    marker="X",
                    s=54,
                    color=COLORS[name],
                    edgecolors=self.bg,
                    linewidths=0.9,
                    zorder=7,
                )
                early_markers.append((NAMES[name], u[-1], v[-1], COLORS[name]))
        for label_name, u, v, col, dashed in extra_series:
            ax.plot(
                u,
                v,
                color=col,
                lw=2.0,
                ls=(0, (4, 2.5)) if dashed else "-",
                marker="o",
                ms=5.2,
                mfc=self.bg,
                mec=col,
                mew=1.4,
                zorder=5,
            )
            right_markers.append((label_name, u[-1], v[-1], col, True))

        ax.margins(y=0.14)
        ax.set_xticks([256, 1024, 4096, 16384, maximum])
        ax.xaxis.set_major_formatter(FuncFormatter(lambda n, _: f"{n:,.0f}"))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.yaxis.set_minor_locator(NullLocator())
        ax.tick_params(axis="x", labelsize=8.3)
        ax.set_xlabel("Graph order N", color=self.muted, fontsize=8.8, labelpad=6)
        lo, hi = ax.get_ylim()
        p = np.arange(math.floor(math.log10(lo)), math.ceil(math.log10(hi)) + 1)
        ticks = [10.0**q for q in p if lo <= 10.0**q <= hi]
        if len(ticks) < 3:
            ticks = sorted(x for q in p for x in (10.0**q, 3.0 * 10.0**q) if lo <= x <= hi)
        ax.yaxis.set_major_locator(FixedLocator(ticks))
        ax.yaxis.set_major_formatter(
            FuncFormatter(lambda x, _: fmt(x, 3) + " GB" if memory else duration(x))
        )

        # Annotate right-edge curves in right gutter
        xy = [
            ax.transAxes.inverted().transform(ax.transData.transform((x, y)))
            for _, x, y, _, _ in right_markers
        ]
        levels = spread([q[1] for q in xy], 13.5 * self.fig.dpi / (72 * ax.bbox.height))
        for (label_name, _, val, col, bold), (x, y), level in zip(
            right_markers, xy, levels, strict=True
        ):
            ax.plot(
                [x, 1.012, 1.038],
                [y, level, level],
                color=self.floor,
                lw=0.65,
                alpha=0.85,
                clip_on=False,
                transform=ax.transAxes,
                zorder=1,
            )
            ax.scatter(
                [1.052],
                [level],
                s=22,
                marker="s",
                color=col,
                edgecolors="none",
                transform=ax.transAxes,
                clip_on=False,
                zorder=4,
            )
            val_str = f"{val:.2f} GB" if memory else duration(val)
            text = ax.text(
                1.070,
                level,
                f"{label_name}  {val_str}",
                ha="left",
                va="center",
                color=self.ink if bold else self.muted,
                fontsize=8.1,
                weight="bold" if bold else "normal",
                clip_on=False,
                transform=ax.transAxes,
            )
            self.texts.append(text)

        return early_markers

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
