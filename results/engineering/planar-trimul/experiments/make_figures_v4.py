"""Render the v4 figures from results/v4_*.json."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RES, FIG = ROOT / "results", ROOT / "figures"
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
INK, INK2 = "#191919", "#666666"
plt.rcParams.update({
    "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e6",
    "grid.linewidth": 0.6, "lines.linewidth": 2, "lines.markersize": 5, "legend.frameon": False,
    "axes.titlesize": 9.5, "axes.titlecolor": INK, "figure.dpi": 150, "savefig.bbox": "tight",
})
LABEL = {"dense_fp16": "dense fp16", "v3_fast": "v3-fast", "v4a_fast": "v4A-fast", "v4a_accurate": "v4A-accurate",
         "v4c_r8": "v4C r 8", "v4c_r16": "v4C r 16"}


def load(name):
    p = RES / name
    return json.loads(p.read_text()) if p.exists() else None


def logx(a, ticks):
    a.set_xscale("log")
    a.set_xticks(ticks, [str(t) for t in ticks])
    a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())


def fig_speed_vram():
    rows = load("v4_benchmark.json")
    if not rows:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.4))
    ns = sorted({r["n"] for r in rows})
    for i, m in enumerate(LABEL):
        sel = sorted([r for r in rows if r["method"] == m and r.get("ms")], key=lambda r: r["n"])
        if not sel:
            continue
        kw = dict(color=SERIES[i], marker="o", label=LABEL[m], ls="--" if m == "dense_fp16" else "-")
        ax[0].plot([r["n"] for r in sel], [r["ms"] for r in sel], **kw)
        ax[1].plot([r["n"] for r in sel], [r["peak_gb"] for r in sel], **kw)
        for r in rows:
            if r["method"] == m and r.get("failed"):
                ax[1].scatter([r["n"]], [10.5], marker="x", color=SERIES[i], s=40)
    for a in ax:
        logx(a, ns)
        a.set_yscale("log")
        a.set_xlabel("N (vertices)")
    ax[0].set_ylabel("one block, median of chained blocks (ms)")
    ax[0].set_title("Latency, family A, C = 128, b = 64, fp16 entries")
    ax[1].set_ylabel("peak MLX memory incl. state (GB)")
    ax[1].set_title("Peak memory (x: stopped by the watchdog; N = 16384: all estimated > 8 GB, not launched)", fontsize=8)
    for n, gb, lab, off in ((4096, 0.6, "T2: 0.6 GB", (-12, -12)), (8192, 1.8, "T2: 1.8 GB", (-12, -12)),
                            (16384, 10.5, "T2: 10.5 GB", (-30, -14))):
        ax[1].scatter([n], [gb], marker="_", s=300, color=INK, zorder=5)
        ax[1].annotate(lab, (n, gb), fontsize=6.5, color=INK2, xytext=off, textcoords="offset points")
    ax[0].legend(fontsize=7)
    fig.savefig(FIG / "v4_speedup_and_vram.png")
    plt.close(fig)


def fig_drift():
    rows = load("v4_drift.json")
    if not rows:
        return
    fams = ["A_outerplanar", "B_genus1", "C_delaunay"]
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw=dict(width_ratios=[1.35, 1]))
    for a, pre, title in ((ax[0], False, "N = 512, b = 32 (r / b = 0.5 to 0.75)"),
                          (ax[1], True, "N = 1024, b = 64")):
        cfgs = [c for c in dict.fromkeys(r["config"] for r in rows) if c.startswith("b64_") == pre]
        x = np.arange(len(cfgs))
        for j, f in enumerate(fams):
            v = [next((100 * r["drift"] for r in rows if r["config"] == c and r["family"] == f), np.nan) for c in cfgs]
            a.bar(x + (j - 1) * 0.26, v, 0.24, color=SERIES[j], label=f.replace("_", " "))
        a.axhline(0.5, color=INK, ls="--", lw=1)
        a.text(-0.5, 0.55, "T3: 0.5%", fontsize=7, color=INK)
        a.set_yscale("log")
        a.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}"))
        a.yaxis.set_minor_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:g}" if str(v)[0] in "235" else ""))
        a.set_xticks(x, [c.replace("b64_", "") for c in cfgs], rotation=35, ha="right", fontsize=7)
        a.set_ylabel("48-block drift vs dense fp32 (%)")
        a.set_title(title)
    ax[0].legend(fontsize=7)
    fig.savefig(FIG / "v4_drift_to_zero.png")
    plt.close(fig)


def fig_qtt():
    d = load("v4_qtt.json")
    if not d:
        return
    rows = d["rows"]
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2))
    fams = ["A_outerplanar", "B_genus1", "C_delaunay", "noise"]
    for j, f in enumerate(fams):
        for eps, ls in ((1e-2, "-"), (1e-3, "--")):
            sel = sorted([r for r in rows if r["family"] == f and r["eps"] == eps], key=lambda r: r["n"])
            ax[0].plot([r["n"] for r in sel], [r["chi"] for r in sel], ls=ls, marker="o", color=SERIES[j],
                       label=f"{f.replace('_', ' ')}, eps {eps:g}")
        sel = sorted([r for r in rows if r["family"] == f and r["eps"] == 1e-2], key=lambda r: r["n"])
        ax[1].plot([r["n"] for r in sel], [r["qtt_bytes"] / 2 ** 20 for r in sel], marker="o", color=SERIES[j],
                   label=f"QTT eps 1e-2, {f.replace('_', ' ')}")
    sel = sorted([r for r in rows if r["family"] == "A_outerplanar" and r["eps"] == 1e-2], key=lambda r: r["n"])
    ax[1].plot([r["n"] for r in sel], [r["h2_bytes"] / 2 ** 20 for r in sel], color=INK, ls=":", marker="s", label="H^2 state, family A (r 12)")
    ax[1].plot([r["n"] for r in sel], [r["dense_bytes"] / 2 ** 20 for r in sel], color=INK2, ls="--", label="dense fp32")
    ns = sorted({r["n"] for r in rows})
    for a in ax:
        logx(a, ns)
        a.set_yscale("log")
        a.set_xlabel("N (vertices)")
    ax[0].set_ylabel("max QTT bond chi")
    ax[0].set_title("QTT bond dimension of one pair channel (TT-SVD)")
    ax[1].set_ylabel("storage per channel (MB)")
    ax[1].set_title("QTT vs H^2 vs dense storage")
    ax[0].legend(fontsize=6, ncol=2)
    ax[1].legend(fontsize=6)
    fig.savefig(FIG / "v4_qtt_entanglement.png")
    plt.close(fig)


if __name__ == "__main__":
    fig_speed_vram()
    fig_drift()
    fig_qtt()
