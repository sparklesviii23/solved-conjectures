"""Figures for GMT-Net (dark and light). Every plotted number is read from results/*.json.

Run:  python -m benchmarks.make_figures

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"
FIG = ROOT / "figures"
DPI = 200

# Okabe-Ito palette; black is replaced by a neutral ink colour in each theme.
OKABE = dict(orange="#E69F00", sky="#56B4E9", green="#009E73", yellow="#F0E442", blue="#0072B2",
             vermillion="#D55E00", purple="#CC79A7")
THEMES = {
    "light": dict(surface="#ffffff", ink="#1a1a1a", ink2="#5f5f5f", grid="#e6e6e6", axis="#bdbdbd", neutral="#1a1a1a"),
    "dark": dict(surface="#151515", ink="#ededed", ink2="#a0a0a0", grid="#2e2e2e", axis="#4a4a4a", neutral="#e0e0e0"),
}
# fixed entity -> colour (same in every figure)
COLOR = {"Dense": "vermillion", "GMT-Full": "blue", "GMT-3DOnly": "orange", "GMT-NoEnsemble": "purple",
         "GMT-NoMultipole": "green", "GMT-SingleFiber": "sky"}
ORDER = ["Dense", "GMT-Full", "GMT-3DOnly", "GMT-NoEnsemble", "GMT-NoMultipole", "GMT-SingleFiber"]


def col(t, name):
    c = COLOR.get(name, name)
    return t["neutral"] if c == "neutral" else OKABE[c]


def load(name):
    return json.loads((RES / name).read_text())


def style(t):
    plt.rcParams.update({
        "font.family": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"], "font.size": 9.5,
        "figure.facecolor": t["surface"], "axes.facecolor": t["surface"], "savefig.facecolor": t["surface"],
        "axes.edgecolor": t["axis"], "axes.labelcolor": t["ink2"], "axes.linewidth": 0.8,
        "xtick.color": t["ink2"], "ytick.color": t["ink2"], "xtick.major.size": 0, "ytick.major.size": 0,
        "xtick.minor.size": 0, "ytick.minor.size": 0, "text.color": t["ink"], "legend.frameon": False,
    })


def frame(ax, t, grid_axis="y"):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_visible(grid_axis != "y")
    ax.spines["bottom"].set_visible(grid_axis == "y" or grid_axis == "both")
    ax.grid(axis="both" if grid_axis == "both" else grid_axis, color=t["grid"], linewidth=0.8, which="major")
    ax.set_axisbelow(True)


def heading(fig, t, title, subtitle):
    fig.text(0.012, 0.975, title, fontsize=13.5, fontweight="bold", color=t["ink"], va="top", ha="left")
    fig.text(0.012, 0.915, subtitle, fontsize=9.5, color=t["ink2"], va="top", ha="left")


def footnote(fig, t, text):
    fig.text(0.012, 0.014, text, fontsize=7.8, color=t["ink2"], va="bottom", ha="left")


def panel_title(ax, t, s):
    ax.set_title(s, loc="left", fontsize=10.5, color=t["ink"], pad=8, fontweight="bold")


def fmt_n(v, _=None):
    return f"{int(v):,}"


def fmt_ms(v, _=None):
    if v >= 1000:
        return f"{v / 1000:g} s"
    return f"{v:g} ms"


MB_TICKS = (10, 100, 1024, 10 * 1024, 100 * 1024)


def fmt_mb(v, _=None):
    return f"{v / 1024:.0f} GB" if v >= 1024 else f"{v:.0f} MB"


def label_end(ax, x, y, text, color, dy=0, ha="left", dx=6):
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points", color=color, fontsize=8.8,
                va="center", ha=ha, fontweight="bold")


# --------------------------------------------------------------------------- figure 1: scaling
def fig_scaling(t, mode):
    r = load("gmt_scaling.json")
    fits = r.get("fits", {})
    g = r["gmt"]
    dm = [x for x in r["dense"] if not x.get("skipped")]
    ds = [x for x in r["dense"] if x.get("skipped")]
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.9))
    fig.subplots_adjust(left=0.07, right=0.88, top=0.76, bottom=0.17, wspace=0.42)
    cg, cd = col(t, "GMT-Full"), col(t, "Dense")
    Ns = [x["N"] for x in r["gmt"]]
    # latency
    ax = axes[0]
    frame(ax, t, "both")
    ax.plot([x["N"] for x in g], [x["ms"] for x in g], "-o", color=cg, ms=4, lw=2)
    ax.plot([x["N"] for x in dm], [x["ms"] for x in dm], "-o", color=cd, ms=4, lw=2)
    a_d = fits.get("dense_time_alpha_N_ge_512")
    if ds and a_d and dm:
        n0, t0 = dm[-1]["N"], dm[-1]["ms"]
        xs = [n0] + [x["N"] for x in ds]
        ax.plot(xs, [t0 * (n / n0) ** a_d for n in xs], "--", color=cd, lw=1.4)
        label_end(ax, xs[-1], t0 * (xs[-1] / n0) ** a_d, f"Dense, projected\nN^{a_d:.2f} (not run)", cd)
    a_g = fits.get("gmt_time_alpha_N_ge_2048")
    label_end(ax, g[-1]["N"], g[-1]["ms"], f"GMT-Net\nfit N^{a_g:.2f}" if a_g else "GMT-Net", cg)
    label_end(ax, dm[-1]["N"], dm[-1]["ms"], f"Dense\nfit N^{a_d:.2f}" if a_d else "Dense", cd, dy=12, dx=-8, ha="right")
    panel_title(ax, t, "Single-pass inference latency")
    # memory
    ax = axes[1]
    frame(ax, t, "both")
    ax.plot([x["N"] for x in g], [x["peak_mb"] for x in g], "-o", color=cg, ms=4, lw=2)
    ax.plot([x["N"] for x in dm], [x["peak_mb"] for x in dm], "-o", color=cd, ms=4, lw=2)
    allN = [x["N"] for x in r["dense"]]
    lbm = [x["mem_lower_bound_gb"] * 1024 for x in r["dense"]]
    ax.plot(allN, lbm, ":", color=cd, lw=1.4)
    label_end(ax, allN[-1], lbm[-1], "Dense lower bound\n(one N×N×64 tensor)", cd)
    ax.axhline(8 * 1024, color=t["ink2"], lw=1.0, ls=(0, (4, 3)))
    ax.annotate("8 GB launch limit", (Ns[0], 8 * 1024), xytext=(2, 5), textcoords="offset points",
                color=t["ink2"], fontsize=8.2, va="bottom")
    kmax = max(x["fiber_chunk"] for x in g)        # memory exponent at a fixed fiber chunk (fair O(N) test)
    fx = [x for x in g if x["fiber_chunk"] == kmax and x["N"] >= 1024]
    b_g = float(np.polyfit(np.log([x["N"] for x in fx]), np.log([x["peak_mb"] for x in fx]), 1)[0]) if len(fx) > 1 else None
    label_end(ax, g[-1]["N"], g[-1]["peak_mb"], "GMT-Net\n(fiber chunk\n8 → 1)", cg)
    if b_g:
        ax.annotate(f"N^{b_g:.2f} at fixed chunk", (fx[-1]["N"], fx[-1]["peak_mb"]), xytext=(4, -16),
                    textcoords="offset points", color=cg, fontsize=8.2, ha="left", va="top")
    ax.text(Ns[0] * 1.02, dm[-1]["peak_mb"] * 0.9, "Dense (measured)", color=cd, fontsize=8.8, fontweight="bold",
            va="center", ha="left")   # empty upper-left region, clear of the limit and bound lines
    panel_title(ax, t, "Peak MLX memory during the pass")
    for ax, f in zip(axes, (fmt_ms, fmt_mb)):
        ax.set_xscale("log", base=2)
        ax.set_yscale("log")
        ax.xaxis.set_major_locator(FixedLocator(Ns))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.xaxis.set_major_formatter(FuncFormatter(fmt_n))
        ax.yaxis.set_major_formatter(FuncFormatter(f))
        if f is fmt_mb:
            ax.yaxis.set_major_locator(FixedLocator(MB_TICKS))
            ax.yaxis.set_minor_locator(NullLocator())
        ax.tick_params(axis="x", labelrotation=0, labelsize=8)
        ax.set_xlabel("Vertices N")
    heading(fig, t, "GMT-Net vs dense O(N³) pair tensor: scaling on one M4 Pro",
            "Same parameter budget (747k vs 762k). Dense runs stop where the pre-launch estimate reaches 8 GB.")
    sk = ", ".join(f"{x['N']:,}" for x in ds)
    footnote(fig, t, f"Source: results/gmt_scaling.json. GMT-Net K = 8 fibers, L = 8 blocks, d = 128; dense c_z = 64, L = 6, "
                     f"row-chunked inference. Dense not launched at N = {sk}. Medians of 3 passes (1 pass at large N).")
    out = FIG / f"gmt_vs_dense_scaling_{mode}.png"
    fig.savefig(out, dpi=DPI)
    plt.close(fig)
    return out


# --------------------------------------------------------------------------- figure 2: ablations
def fig_ablations(t, mode):
    r = load("bench_ab.json")
    names = [n for n in ORDER if n in r]
    fig, axes = plt.subplots(1, 3, figsize=(12.0, 4.7))
    fig.subplots_adjust(left=0.115, right=0.985, top=0.76, bottom=0.17, wspace=0.55)
    specs = [("rmsd", "Kabsch RMSD (lower is better)", 1.0, "{:.2f}"),
             ("agreement", "Distance agreement (higher is better)", 1.0, "{:.3f}"),
             ("overlap", "Overlap violations, % of pairs", 100.0, "{:.2f}%")]
    y = np.arange(len(names))[::-1]
    for ax, (key, title, scale, fmt) in zip(axes, specs):
        frame(ax, t, "x")
        vals = [r[n]["test"]["all"][key] * scale for n in names]
        ax.barh(y, vals, color=[col(t, n) for n in names], height=0.62)
        for n, yy in zip(names, y):     # per-N means as small dots
            for N, mk in (("64", "o"), ("128", "s"), ("256", "^")):
                if N in r[n]["test"]:
                    ax.plot(r[n]["test"][N][key] * scale, yy, mk, ms=3.6, color=t["ink"], alpha=0.75,
                            markeredgewidth=0)
        xmax = max(max(vals), max(r[n]["test"][N][key] * scale for n in names for N in ("64", "128", "256")
                                  if N in r[n]["test"]))
        for n, v, yy in zip(names, vals, y):   # value label right of the bar and of the row's dots
            row = max([v] + [r[n]["test"][N][key] * scale for N in ("64", "128", "256") if N in r[n]["test"]])
            ax.text(row + 0.035 * xmax, yy, fmt.format(v), va="center", ha="left", fontsize=8.4, color=t["ink"],
                    fontweight="bold")
        ax.set_xlim(0, xmax * 1.38)
        ax.set_yticks(y)
        ax.set_yticklabels(names if ax is axes[0] else [""] * len(names), fontsize=9)
        panel_title(ax, t, title)
        if ax is not axes[0]:
            ax.tick_params(axis="y", length=0)
    for ax in axes[1:]:
        ax.set_yticklabels([])
    axes[0].set_yticklabels(names)
    meta = r["_meta"]
    heading(fig, t, "Benchmark A/B: ambiguous 3D curve embedding with non-local contacts",
            f"Held-out test set ({meta['splits']['test']} structures, N = 64 / 128 / 256). "
            f"Bars: mean over all N; dots: per-N means (○ 64, □ 128, △ 256).")
    footnote(fig, t, f"Source: results/bench_ab.json. Each model trained {meta['budget_s']:.0f} s wall clock on the same "
                     f"locked split; best validation checkpoint. RMSD after O(3) Kabsch alignment (reflection allowed).")
    out = FIG / f"gmt_embedding_ablations_{mode}.png"
    fig.savefig(out, dpi=DPI)
    plt.close(fig)
    return out


# --------------------------------------------------------------------------- figure 3: trajectory
def fig_trajectory(t, mode):
    r = load("bench_ab.json")
    fz = load("falsifier.json")
    fig, axes = plt.subplots(1, 3, figsize=(12.4, 4.8))
    fig.subplots_adjust(left=0.06, right=0.9, top=0.76, bottom=0.18, wspace=0.55)
    full, flat = r["GMT-Full"]["trajectory"], r["GMT-3DOnly"]["trajectory"]
    x = np.arange(len(full["labels"]))
    xl = [f"{lab}\n" + (f"R{d}" if d else "") for lab, d in zip(full["labels"], full["dims"])]
    # (a) extra-dimension ratio
    ax = axes[0]
    frame(ax, t, "y")
    ax.plot(x, full["extra_ratio"], "-o", color=col(t, "GMT-Full"), ms=4, lw=2)
    ax.plot(x, flat["extra_ratio"], "-o", color=col(t, "GMT-3DOnly"), ms=4, lw=2)
    label_end(ax, x[2], full["extra_ratio"][2], "GMT-Full", col(t, "GMT-Full"), dy=10, dx=4)
    label_end(ax, x[0], flat["extra_ratio"][0], "GMT-3DOnly (always R³)", col(t, "GMT-3DOnly"), dy=9, dx=0)
    panel_title(ax, t, "Spread outside the leading 3 axes")
    ax.set_ylabel("√(variance beyond axis 3 / total)")
    # (b) RMSD per block
    ax = axes[1]
    frame(ax, t, "y")
    ax.plot(x, full["rmsd"], "-o", color=col(t, "GMT-Full"), ms=4, lw=2)
    ax.plot(x, flat["rmsd"], "-o", color=col(t, "GMT-3DOnly"), ms=4, lw=2)
    up = full["rmsd"][-1] >= flat["rmsd"][-1]
    label_end(ax, x[-1], full["rmsd"][-1], "GMT-Full", col(t, "GMT-Full"), dy=9 if up else -9)
    label_end(ax, x[-1], flat["rmsd"][-1], "GMT-3DOnly", col(t, "GMT-3DOnly"), dy=-9 if up else 9)
    panel_title(ax, t, "Kabsch RMSD of the leading-3 projection")
    ax.set_ylabel("RMSD (Benchmark A test set)")
    # (c) falsifier
    ax = axes[2]
    frame(ax, t, "y")
    bl = fz["GMT-Full"]["blocks"]
    xb = np.arange(len(bl["labels"]))
    ax.plot(xb, bl["rel_dist"], "-o", color=col(t, "GMT-Full"), ms=4, lw=2)
    dense_raw = fz["Dense"]["test"]["raw_dist"]
    ax.axhline(dense_raw, color=col(t, "Dense"), lw=1.6)
    smf = fz["floors"]["smacof_dist"]
    ax.axhline(smf, color=t["ink2"], lw=1.2, ls=(0, (4, 3)))
    label_end(ax, xb[-1], bl["rel_dist"][-1], "GMT-Full\n(native fiber dim.)", col(t, "GMT-Full"))
    label_end(ax, xb[-1], dense_raw, "Dense N×N output", col(t, "Dense"), dy=-7)
    label_end(ax, xb[-1], smf, "best R³ fit\n(SMACOF)", t["ink2"], dy=16)
    panel_title(ax, t, "Falsifier: 10D target, distance error")
    ax.set_ylabel("relative distance error |d̂ − d| / |d|")
    for ax, labs in zip(axes, (xl, xl, [f"{lab}\n" + (f"R{d}" if d else "") for lab, d in zip(bl["labels"], bl["dims"])])):
        ax.set_xticks(np.arange(len(labs)))
        ax.set_xticklabels(labs, fontsize=7.8)
        ax.set_xlabel("after block (fiber dimension)")
        ax.set_ylim(bottom=0)
    heading(fig, t, "Dimensional annealing R¹⁶ → R³: what the extra dimensions do",
            "Selected fiber (lowest energy) after each block; falsifier panel: the same network trained on a rank-12 "
            "10-dimensional target.")
    footnote(fig, t, "Source: results/bench_ab.json (trajectory) and results/falsifier.json (blocks, floors). "
                     "Means over the test sets; the SMACOF line is the mean distance error of the best 3D fit found.")
    out = FIG / f"gmt_unknotting_trajectory_{mode}.png"
    fig.savefig(out, dpi=DPI)
    plt.close(fig)
    return out


def main():
    FIG.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        style(t)
        for f in (fig_scaling, fig_ablations, fig_trajectory):
            try:
                print(f(t, mode))
            except FileNotFoundError as e:
                print("missing input:", e)


if __name__ == "__main__":
    main()
