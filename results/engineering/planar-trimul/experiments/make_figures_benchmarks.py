"""Benchmark figures for the published summary (light and dark variants).

Reads only the recorded results:
  results/v5_benchmark.json   one-block and 48-block timings, peak memory (one run, 1 GB cache cap)
  results/v5_roofline.json    measured GEMM peak, per-stage breakdown, cache-cap sweep
  results/v4_drift.json       48-block drift (N = 1024, b = 64, three graph families)

Writes figures/bench_<name>_{light,dark}.png.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
FIG = ROOT / "figures"

THEMES = {
    "light": dict(
        surface="#ffffff", ink="#191919", ink2="#666666", grid="#e7e7e7", axis="#c2c2c2",
        series=["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"],
    ),
    "dark": dict(
        surface="#191919", ink="#efefef", ink2="#9c9c9c", grid="#303030", axis="#474747",
        series=["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b", "#0aac23", "#9887ef", "#eb6263"],
    ),
}

# Fixed entity -> categorical slot (never re-assigned between figures).
SLOT = {"v5a_fast": 0, "v5b_c32": 1, "v4_fast": 2, "v3_fast": 3, "dense_fp16": 4}
LABEL = {
    "v5a_fast": "v5A-fast",
    "v5a_fast_q8": "v5A-fast-q8",
    "v5a_accurate": "v5A-accurate (k 8)",
    "v5a_accurate_full": "v5A-accurate (full cores)",
    "v5b_c32": "v5B (own model)",
    "v4_fast": "v4-fast",
    "v3_fast": "v3-fast",
    "dense_fp16": "dense",
}
DPI = 200
PX = 72.0 / DPI * 2  # one CSS pixel at 2x, in points


def load(name):
    return json.loads((RES / name).read_text())


def style(t):
    plt.rcParams.update({
        "font.family": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 9.5,
        "figure.facecolor": t["surface"],
        "axes.facecolor": t["surface"],
        "savefig.facecolor": t["surface"],
        "axes.edgecolor": t["axis"],
        "axes.labelcolor": t["ink2"],
        "axes.linewidth": 0.8,
        "xtick.color": t["ink2"],
        "ytick.color": t["ink2"],
        "xtick.labelcolor": t["ink2"],
        "ytick.labelcolor": t["ink2"],
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "xtick.minor.size": 0,
        "ytick.minor.size": 0,
        "text.color": t["ink"],
        "legend.frameon": False,
        "svg.fonttype": "none",
    })


def frame(ax, t, grid_axis="y"):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_visible(grid_axis != "y")
    ax.spines["bottom"].set_visible(grid_axis == "y")
    if grid_axis == "x":
        ax.spines["left"].set_color(t["axis"])
    ax.grid(axis=grid_axis, color=t["grid"], linewidth=0.8, which="major")
    ax.set_axisbelow(True)


def heading(fig, t, title, subtitle, y=0.985):
    fig.text(0.012, y, title, fontsize=13.5, fontweight="bold", color=t["ink"], va="top", ha="left")
    fig.text(0.012, y - 0.068, subtitle, fontsize=9.5, color=t["ink2"], va="top", ha="left")


def footnote(fig, t, text):
    fig.text(0.012, 0.012, text, fontsize=8, color=t["ink2"], va="bottom", ha="left")


def fmt_n(v, _=None):
    return f"{int(v):,}"


def fmt_ms(v, _=None):
    return f"{v / 1000:g} s" if v >= 1000 else f"{v:g} ms"


def fmt_ms_label(v):
    return f"{v / 1000:.2f} s" if v >= 1000 else f"{v:,.0f} ms"


def fmt_gb(v, _=None):
    return f"{v:g} GB"


def spread(ys, min_gap):
    """Nudge sorted label positions (log10 space) apart by at least min_gap."""
    order = np.argsort(ys)
    out = np.array(ys, dtype=float)
    for i in range(1, len(order)):
        a, b = order[i - 1], order[i]
        if out[b] - out[a] < min_gap:
            out[b] = out[a] + min_gap
    return out


def bench_rows():
    d = load("v5_benchmark.json")
    one = {}
    stack = {}
    for r in d:
        if r.get("depth") == 48:
            s = r.get("stack_s") or r.get("total_s") or r.get("seconds")
            if s is None:
                s = next(v for k, v in r.items() if k.endswith("_s") and isinstance(v, (int, float)))
            stack[(r["method"], r["n"])] = s
        elif r.get("ms"):
            assert r.get("finite", True)
            one[(r["method"], r["n"])] = r
    return one, stack


def line_end_labels(ax, t, ends, lines_of_text=1.45):
    """Name every line in a right-hand gutter, spaced apart, with a hairline leader to its last point."""
    from matplotlib.transforms import blended_transform_factory
    tr = blended_transform_factory(ax.transAxes, ax.transData)
    lo, hi = (np.log10(v) for v in ax.get_ylim())
    height_in = ax.get_position().height * ax.figure.get_figheight()
    min_gap = lines_of_text * 9 / 72 * (hi - lo) / height_in
    ys = spread([np.log10(e[1]) for e in ends], min_gap)
    for (x, y0, text, col), y in zip(ends, ys):
        ax.annotate(text, xy=(x, y0), xytext=(1.045, 10 ** y), textcoords=tr, color=t["ink"], fontsize=9,
                    va="center", ha="left", annotation_clip=False,
                    arrowprops=dict(arrowstyle="-", color=t["ink2"], lw=0.6, shrinkA=1, shrinkB=6, alpha=0.8))
        ax.plot([1.03], [10 ** y], marker="s", ms=6, color=col, transform=tr, clip_on=False)


def plot_series(ax, t, xs, ys, col, dashed=False, hollow=False):
    ax.plot(xs, ys, color=col, lw=2.0, ls=(0, (4, 3)) if dashed else "-", solid_capstyle="round",
            dash_capstyle="round", zorder=3)
    ax.plot(xs, ys, ls="none", marker="o", ms=6.5, mfc=t["surface"] if hollow else col, mec=t["surface"],
            mew=1.6, zorder=4)
    if hollow:
        ax.plot(xs, ys, ls="none", marker="o", ms=4.2, mfc=t["surface"], mec=col, mew=1.4, zorder=5)


# --------------------------------------------------------------------------------------------------
def fig_latency(t, mode):
    one, _ = bench_rows()
    ns = [512, 1024, 2048, 4096, 8192, 16384]
    fig, ax = plt.subplots(figsize=(8.8, 4.7))
    fig.subplots_adjust(left=0.085, right=0.74, top=0.84, bottom=0.15)
    ends = []
    for m in ("dense_fp16", "v3_fast", "v4_fast", "v5a_fast", "v5b_c32"):
        pts = [(n, one[(m, n)]["ms"]) for n in ns if (m, n) in one]
        col = t["series"][SLOT[m]]
        plot_series(ax, t, [p[0] for p in pts], [p[1] for p in pts], col)
        x, y = pts[-1]
        if m != "dense_fp16":
            ends.append((x, y, f"{LABEL[m]}  {fmt_ms_label(y)}", col))
    ax.set_yscale("log")
    ax.set_ylim(5, 6000)
    line_end_labels(ax, t, ends)
    dms = one[("dense_fp16", 2048)]["ms"]
    ax.annotate(f"dense  {dms:,.0f} ms", xy=(2048, dms), xytext=(-10, 14), textcoords="offset points",
                fontsize=9, color=t["ink"], ha="right", va="bottom")
    ax.annotate("cannot run past 2,048\n(state alone ≥ 16 GB at 4,096)", xy=(2048, dms), xytext=(-10, 13),
                textcoords="offset points", fontsize=8.5, color=t["ink2"], ha="right", va="top")
    ax.annotate("v3 / v4 / v5A not launched at 16,384\n(pre-launch estimate 15-20 GB)", xy=(16384, 2100),
                xytext=(5200, 7.5), fontsize=8.5, color=t["ink2"], ha="left")
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xlim(430, 19500)
    ax.set_ylim(5, 6000)
    ax.xaxis.set_major_locator(FixedLocator(ns))
    ax.xaxis.set_major_formatter(FuncFormatter(fmt_n))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_major_locator(FixedLocator([10, 30, 100, 300, 1000, 3000]))
    ax.yaxis.set_major_formatter(FuncFormatter(fmt_ms))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xlabel("sequence length N (graph vertices)")
    frame(ax, t)
    heading(fig, t, "One block of the triangle update, latency against N",
            "Apple M4 Pro, MLX + Metal, fp16, C = 128, family A. Dense, v3, v4 and v5 timed in one run, same 1 GB cache cap.")
    footnote(fig, t, "Lower is better. v5B uses fixed Alpert bases and C_h = 32: its own model, not a drop-in for dense. "
             "Source: results/v5_benchmark.json")
    save(fig, "bench_latency", mode)


def fig_memory(t, mode):
    one, _ = bench_rows()
    ns = [512, 1024, 2048, 4096, 8192, 16384]
    fig, ax = plt.subplots(figsize=(8.8, 4.7))
    fig.subplots_adjust(left=0.085, right=0.74, top=0.84, bottom=0.15)
    ends = []
    for m in ("dense_fp16", "v3_fast", "v4_fast", "v5a_fast", "v5b_c32"):
        pts = [(n, one[(m, n)]["active_peak_gb"]) for n in ns if (m, n) in one]
        col = t["series"][SLOT[m]]
        plot_series(ax, t, [p[0] for p in pts], [p[1] for p in pts], col)
        if m != "dense_fp16":
            x, y = pts[-1]
            ends.append((x, y, f"{LABEL[m]}  {y:.2f} GB", col))  # noqa: E501
    # dense: measured to 2048, then the storage lower bound used in RESULTS_V2 / V4 (4 x per doubling)
    dcol = t["series"][SLOT["dense_fp16"]]
    lb = [(2048, one[("dense_fp16", 2048)]["active_peak_gb"]), (4096, 16.0), (8192, 64.0), (16384, 256.0)]
    plot_series(ax, t, [p[0] for p in lb[1:]], [p[1] for p in lb[1:]], dcol, dashed=True, hollow=True)
    ax.plot([lb[0][0], lb[1][0]], [lb[0][1], lb[1][1]], color=dcol, lw=2.0, ls=(0, (4, 3)), zorder=2)
    ends.append((16384, 256.0, "dense  ≥ 256 GB\n(lower bound)", dcol))
    ax.set_yscale("log")
    ax.set_ylim(0.12, 500)
    line_end_labels(ax, t, ends)
    for yv, name in ((24.0, "24 GB unified memory"), (10.5, "10.5 GB watchdog")):
        ax.axhline(yv, color=t["ink2"], lw=1.1, ls=(0, (6, 4)), zorder=1)
        ax.text(470, yv * 1.08, name, color=t["ink2"], fontsize=8.5, va="bottom", ha="left")
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xlim(430, 19500)
    ax.set_ylim(0.12, 500)
    ax.xaxis.set_major_locator(FixedLocator(ns))
    ax.xaxis.set_major_formatter(FuncFormatter(fmt_n))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_major_locator(FixedLocator([0.25, 1, 4, 16, 64, 256]))
    ax.yaxis.set_major_formatter(FuncFormatter(fmt_gb))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xlabel("sequence length N (graph vertices)")
    frame(ax, t)
    heading(fig, t, "Peak active GPU memory for one block against N",
            "Same run as the latency figure. Hollow dashed points: dense storage lower bound where dense cannot run.")
    footnote(fig, t, "Lower is better. Every run was watched by a 5 ms memory guard at 10.5 GB; "
             "points estimated above 8 GB were not launched. Source: results/v5_benchmark.json")
    save(fig, "bench_memory", mode)


def _rounded_bar(ax, x0, y0, x1, y1, end, col, r_px=4.0):
    """Filled bar between data corners; only the data end ('right' or 'top') is rounded."""
    from matplotlib.patches import Polygon
    ax.figure.canvas.draw()
    T = ax.transData
    (X0, Y0), (X1, Y1) = T.transform([(x0, y0), (x1, y1)])
    r = r_px * DPI / 100.0
    if end == "right":
        r = min(r, abs(X1 - X0), abs(Y1 - Y0) / 2)
        th = np.linspace(0, np.pi / 2, 12)
        lo, hi = min(Y0, Y1), max(Y0, Y1)
        pts = [(X0, lo)] + [(X1 - r + r * np.cos(a), lo + r - r * np.sin(a)) for a in th[::-1]] \
            + [(X1 - r + r * np.cos(a), hi - r + r * np.sin(a)) for a in th] + [(X0, hi)]
    else:
        r = min(r, abs(Y1 - Y0), abs(X1 - X0) / 2)
        th = np.linspace(0, np.pi / 2, 12)
        L, R = min(X0, X1), max(X0, X1)
        pts = [(L, Y0)] + [(L + r - r * np.cos(a), Y1 - r + r * np.sin(a)) for a in th] \
            + [(R - r + r * np.cos(a), Y1 - r + r * np.sin(a)) for a in th[::-1]] + [(R, Y0)]
    data = T.inverted().transform(pts)
    ax.add_patch(Polygon(data, closed=True, fc=col, ec="none", zorder=3))


def rbar(ax, y, w, h, col, t, r_px=4.0):
    """Horizontal bar from 0 to w: rounded data end, square at the baseline."""
    _rounded_bar(ax, 0, y - h / 2, w, y + h / 2, "right", col, r_px)


def fig_n4096(t, mode):
    one, stack = bench_rows()
    peak = load("v5_roofline.json")["peaks"]["gemm_float16_4096_tflops"]
    floor_ms = 695e9 / (peak * 1e12) * 1e3
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.4), gridspec_kw=dict(wspace=0.55))
    fig.subplots_adjust(left=0.15, right=0.96, top=0.76, bottom=0.19)
    # left: one block
    ax = axs[0]
    rows = [("v3_fast", one[("v3_fast", 4096)]["ms"]), ("v4_fast", one[("v4_fast", 4096)]["ms"]),
            ("v5a_fast", one[("v5a_fast", 4096)]["ms"]), ("v5b_c32", one[("v5b_c32", 4096)]["ms"])]
    ax.set_xlim(0, 1300)
    ax.set_ylim(len(rows) - 0.4, -0.6)
    for i, (m, v) in enumerate(rows):
        rbar(ax, i, v, 0.46, t["series"][SLOT[m]], t)
        ax.text(v + 22, i, f"{v:,.0f} ms", va="center", ha="left", fontsize=9.5, color=t["ink"])
    ax.axvline(floor_ms, color=t["ink2"], lw=1.1, ls=(0, (6, 4)), zorder=4)
    ax.text(floor_ms + 14, -0.5, f"useful-work floor at measured peak: {floor_ms:.0f} ms",
            fontsize=8, color=t["ink2"], va="center")
    ax.set_yticks(range(len(rows)), [LABEL[m] for m, _ in rows])
    ax.tick_params(axis="y", labelcolor=t["ink"], labelsize=9.5)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_xlabel("ms per block")
    ax.set_title("One block", loc="left", fontsize=10.5, color=t["ink"], fontweight="bold", pad=8)
    frame(ax, t, "x")
    # right: 48-block stack
    ax = axs[1]
    rows = [("v3_fast", 85.0), ("v4_fast", stack[("v4_fast", 4096)]),
            ("v5a_fast", stack[("v5a_fast_q8", 4096)]), ("v5b_c32", stack[("v5b_c32", 4096)])]
    names = ["v3-fast †", "v4-fast", "v5A-fast-q8", "v5B (own model)"]
    ax.set_xlim(0, 100)
    ax.set_ylim(len(rows) - 0.4, -0.6)
    for i, (m, v) in enumerate(rows):
        rbar(ax, i, v, 0.46, t["series"][SLOT[m]], t)
        ax.text(v + 1.7, i, f"{v:.1f} s", va="center", ha="left", fontsize=9.5, color=t["ink"])
    ax.set_yticks(range(len(rows)), names)
    ax.tick_params(axis="y", labelcolor=t["ink"], labelsize=9.5)
    ax.set_xlabel("seconds for 48 stacked blocks")
    ax.set_title("48-block stack", loc="left", fontsize=10.5, color=t["ink"], fontweight="bold", pad=8)
    frame(ax, t, "x")
    heading(fig, t, "N = 4,096: where v5 stands",
            "fp16, C = 128, family A, 1 GB cache cap. v5A is 1.60x v4 per block and 1.63x on the stack; dense cannot run.",
            y=0.975)
    footnote(fig, t, f"† v3 stack from RESULTS_V3 (earlier session). Stack timings exclude compression.\n"
             f"Floor = 695 GFLOP useful work / {peak:.2f} TFLOPS measured fp16 GEMM peak. Source: results/v5_benchmark.json")
    save(fig, "bench_n4096", mode)


def fig_pareto(t, mode):
    one, _ = bench_rows()
    dr = {}
    for r in load("v4_drift.json"):
        dr.setdefault(r["config"], []).append(100 * r["drift"])
    drift = {k: max(v) for k, v in dr.items()}
    pts = [
        ("v3_fast", one[("v3_fast", 2048)]["ms"], 9.95, "v3-fast", SLOT["v3_fast"], (10, 10)),
        ("v4_fast", one[("v4_fast", 2048)]["ms"], drift["v4_b64_r12_fast"], "v4-fast", SLOT["v4_fast"], (-10, -16)),
        ("v5a_fast", one[("v5a_fast", 2048)]["ms"], drift["v5_b64_r12_fast"], "v5A-fast", SLOT["v5a_fast"], (-12, -18)),
        ("v5a_fast_q8", one[("v5a_fast_q8", 2048)]["ms"], drift["v5_b64_r12_fast_q8"], "v5A-fast-q8 (int8 near)",
         SLOT["v5a_fast"], (-14, 12)),
        ("v5a_accurate", one[("v5a_accurate", 2048)]["ms"], drift["v5_b64_early8_r32_k8"],
         "v5A-accurate, factored cores (k 8)", SLOT["v5a_fast"], (-12, 12)),
        ("v5a_accurate_full", one[("v5a_accurate_full", 2048)]["ms"], drift["v5_b64_early8_r32"],
         "v5A-accurate, full cores", SLOT["v5a_fast"], (12, -4)),
    ]
    fig, ax = plt.subplots(figsize=(8.4, 4.9))
    fig.subplots_adjust(left=0.09, right=0.96, top=0.80, bottom=0.15)
    dense_ms = one[("dense_fp16", 2048)]["ms"]
    ax.axvline(dense_ms, color=t["ink2"], lw=1.1, ls=(0, (6, 4)), zorder=1)
    ax.text(dense_ms * 1.04, 21, f"dense (exact): {dense_ms:,.0f} ms", color=t["ink2"], fontsize=8.5, va="center")
    ax.text(dense_ms * 0.96, 21, "← faster than dense", color=t["ink2"], fontsize=8.5, va="center", ha="right")
    for key, x, y, name, slot, off in pts:
        col = t["series"][slot]
        ax.plot([x], [y], ls="none", marker="o", ms=9, mfc=col, mec=t["surface"], mew=2.0, zorder=4)
        ha = "left" if off[0] > 0 else "right"
        ax.annotate(f"{name}\n{x:,.0f} ms · {y:.2f}%", (x, y), xytext=off, textcoords="offset points",
                    fontsize=8.5, color=t["ink"], ha=ha, va="center")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(120, 5000)
    ax.set_ylim(0.3, 25)
    ax.xaxis.set_major_locator(FixedLocator([200, 500, 1000, 2000]))
    ax.xaxis.set_major_formatter(FuncFormatter(fmt_ms))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_major_locator(FixedLocator([0.5, 1, 2, 5, 10, 20]))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}%"))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xlabel("latency of one block at N = 2,048 (ms)")
    ax.set_ylabel("relative drift after 48 blocks")
    frame(ax, t)
    ax.grid(axis="x", color=t["grid"], linewidth=0.8)
    heading(fig, t, "Speed against accuracy: no configuration is both fast and accurate yet",
            "Drift = max over three graph families, N = 1,024, b = 64, 48 chained blocks; latency from the v5 benchmark run.")
    footnote(fig, t, "Lower-left is better. The fast settings drift about 10% at b = 64; the 0.5% settings are 9-12x slower. "
             "Sources: results/v4_drift.json, results/v5_benchmark.json")
    save(fig, "bench_pareto", mode)


STAGES = [
    ("near a, b maps", ("A: near a,b maps",)),
    ("fiber passes (A and C)", ("fiber passes",)),
    ("skeleton restrict, maps, lift", ("A: skeleton",)),
    ("contraction: far GEMM,\ncorrections, near outputs", ("B:", "AB chunk")),
    ("stage C (incl. its fiber pass)", ("stage C total",)),
]


def fig_stages(t, mode):
    rows = {r["kind"]: r for r in load("v5_roofline.json")["breakdown"] if r["n"] == 4096}
    fig, ax = plt.subplots(figsize=(8.4, 4.6))
    fig.subplots_adjust(left=0.27, right=0.93, top=0.78, bottom=0.17)
    h = 0.34
    vmax = max(sum(val for key, val in rows[k]["breakdown_ms"].items() if key.startswith(p))
               for k in ("v4", "v5") for _, p in STAGES)
    ax.set_xlim(0, vmax * 1.12)
    ax.set_ylim(len(STAGES) - 0.45, -0.6)
    for k, (kind, slot, dy) in enumerate((("v4", SLOT["v4_fast"], -h / 2 - 0.02), ("v5", SLOT["v5a_fast"], h / 2 + 0.02))):
        r = rows[kind]
        for i, (_, prefs) in enumerate(STAGES):
            v = sum(val for key, val in r["breakdown_ms"].items() if key.startswith(prefs))
            rbar(ax, i + dy, v, h, t["series"][slot], t, r_px=3)
            ax.text(v + 4, i + dy, f"{v:.0f}", va="center", fontsize=8.5, color=t["ink"])
    ax.set_yticks(range(len(STAGES)), [s for s, _ in STAGES])
    ax.tick_params(axis="y", labelcolor=t["ink"], labelsize=9.5)
    ax.set_xlabel("ms per block (profiled, synchronised at each stage)")
    frame(ax, t, "x")
    from matplotlib.lines import Line2D
    handles = [Line2D([], [], ls="none", marker="s", ms=8, color=t["series"][SLOT["v4_fast"]],
                      label=f"v4 ({rows['v4']['ms']:.0f} ms block)"),
               Line2D([], [], ls="none", marker="s", ms=8, color=t["series"][SLOT["v5a_fast"]],
                      label=f"v5A ({rows['v5']['ms']:.0f} ms block)")]
    ax.legend(handles=handles, loc="lower right", fontsize=9, labelcolor=t["ink"], handletextpad=0.3)
    heading(fig, t, "Where the time goes at N = 4,096",
            "v5 collapses the contraction (one far GEMM, fused Metal near kernel); the per-entry maps and fiber passes remain.")
    footnote(fig, t, "256 MB cache cap, profiling hooks on. Stage C includes its own fiber pass, which is also counted in "
             "'fiber passes'. Source: results/v5_roofline.json")
    save(fig, "bench_stages", mode)


def fig_cache(t, mode):
    rows = [r for r in load("v5_roofline.json")["cache"] if r["kind"] == "v5"]
    key = lambda r: 1e9 if r["cache_mb"] == "default" else float(r["cache_mb"])  # noqa: E731
    rows.sort(key=key)
    names = [("uncapped" if r["cache_mb"] == "default" else
              (f"{int(r['cache_mb'])} MB" if float(r["cache_mb"]) < 1024 else f"{float(r['cache_mb']) / 1024:g} GB"))
             for r in rows]
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 4.3), gridspec_kw=dict(wspace=0.32))
    fig.subplots_adjust(left=0.08, right=0.97, top=0.76, bottom=0.2)
    col = t["series"][SLOT["v5a_fast"]]
    x = np.arange(len(rows))
    for ax, vals, fmt, title, ymax in (
        (axs[0], [r["ms"] for r in rows], lambda v: f"{v:.0f} ms", "ms per block (lower is faster)", 950),
        (axs[1], [r["guard_max_gb"] for r in rows], lambda v: f"{v:.2f} GB", "active + cache peak (GB; dashed: 0.9 GB target)", 8.4),
    ):
        ax.set_ylim(0, ymax)
        ax.set_xlim(-0.6, len(rows) - 0.4)
        for i, v in enumerate(vals):
            vbar(ax, i, v, 0.5, col, t)
            ax.text(i, v + ymax * 0.015, fmt(v), ha="center", va="bottom", fontsize=8.5, color=t["ink"])
        ax.set_xticks(x, names)
        ax.tick_params(axis="x", labelcolor=t["ink"], labelsize=9)
        ax.set_title(title, loc="left", fontsize=10.5, color=t["ink"], fontweight="bold", pad=8)
        frame(ax, t)
    axs[0].axhline(902, color=t["ink2"], lw=1.1, ls=(0, (6, 4)), zorder=4)
    axs[0].text(len(rows) - 0.45, 902 * 1.012, "v4, 1 GB cap: 902 ms", ha="right", va="bottom", fontsize=8, color=t["ink2"])
    axs[1].axhline(0.9, color=t["ink2"], lw=1.1, ls=(0, (6, 4)), zorder=4)
    axs[0].yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f}"))
    heading(fig, t, "Allocator cache cap: memory traded for speed (v5A, N = 4,096)",
            "MLX cache cap set with mx.set_cache_limit; one block per point, cache-sweep run.", y=0.975)
    footnote(fig, t, "Peak active memory is 1.58 GB in every case; only the cached free blocks change. "
             "Source: results/v5_roofline.json")
    save(fig, "bench_cache", mode)


def vbar(ax, x, v, w, col, t, r_px=4.0):
    """Vertical column from 0 to v: rounded cap, square at the baseline."""
    _rounded_bar(ax, x - w / 2, 0, x + w / 2, v, "top", col, r_px)


def save(fig, name, mode):
    FIG.mkdir(exist_ok=True)
    out = FIG / f"{name}_{mode}.png"
    fig.savefig(out, dpi=DPI)
    plt.close(fig)
    print("wrote", out.relative_to(ROOT))


def main():
    for mode, t in THEMES.items():
        style(t)
        fig_latency(t, mode)
        fig_memory(t, mode)
        fig_n4096(t, mode)
        fig_pareto(t, mode)
        fig_stages(t, mode)
        fig_cache(t, mode)


if __name__ == "__main__":
    main()
