"""Render the v5 figures from results/v5_*.json."""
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
LABEL = {"dense_fp16": "dense fp16", "v3_fast": "v3-fast", "v4_fast": "v4-fast", "v5a_fast": "v5A-fast",
         "v5a_fast_q8": "v5A-fast-q8", "v5a_accurate": "v5A-accurate (k 8)", "v5b_c32": "v5B native C_h 32",
         "v5a_accurate_full": "v5A-accurate (full cores)"}


def load(name):
    p = RES / name
    return json.loads(p.read_text()) if p.exists() else None


def logx(a, ticks):
    a.set_xscale("log")
    a.set_xticks(ticks, [str(t) for t in ticks])
    a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())


def fig_roofline():
    d = load("v5_roofline.json")
    if not d:
        return
    pk = d["peaks"]
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.6), gridspec_kw=dict(width_ratios=[1, 1.1], wspace=0.55))
    a = ax[0]
    names, vals, cols = [], [], []
    for dt, c in (("float32", SERIES[0]), ("bfloat16", SERIES[1]), ("float16", SERIES[2])):
        for n in (1024, 4096):
            names.append(f"GEMM {dt.replace('float', 'fp').replace('bfp', 'bf')} {n}^3")
            vals.append(pk[f"gemm_{dt}_{n}_tflops"])
            cols.append(c)
    for row in d["breakdown"]:
        if row.get("eff_tflops"):
            names.append(f"{row['kind']} block N={row['n']}")
            vals.append(row["eff_tflops"])
            cols.append(SERIES[6] if row["kind"] == "v5" else SERIES[3])
    y = np.arange(len(names))
    a.barh(y, vals, color=cols, height=0.7)
    peak = max(pk[f"gemm_float16_{n}_tflops"] for n in (1024, 4096))
    for i, v in enumerate(vals):
        a.text(v + 0.05, i, f"{v:.2f} ({100 * v / peak:.0f}%)", va="center", fontsize=7, color=INK)
    a.set_yticks(y, names, fontsize=7)
    a.invert_yaxis()
    a.set_xlabel("TFLOPS (block: analytic work / measured time)")
    a.set_title(f"Measured M4 Pro throughput (fp16 GEMM peak {peak:.2f} TFLOPS; copy {pk['copy_fp32_gbs']:.0f} GB/s)")
    b = ax[1]
    rows = [r for r in d["breakdown"] if r.get("n") == 4096 and r.get("breakdown_ms")]
    groups = [("fiber passes (A and C)", ("fiber passes",)),
              ("stage C (incl. its fiber pass)", ("stage C total",)),
              ("near a, b maps", ("A: near a,b maps",)),
              ("skeleton restrict + maps + lift", ("A: skeleton",)),
              ("near projections", ("B: near projections", "B: projections")),
              ("far x far GEMM (+ build / extract)", ("B: far core GEMMs", "B: build + far GEMM")),
              ("far correction, T2, T3, T4", ("B: far correction", "B: near T2", "B: near T3", "B: near T4",
                                              "B: corr, M2", "B: T4c")),
              ("T1 near x near (v5: fused near output)", ("B: near T1", "B: fused near"))]
    x = np.arange(len(groups))
    w = 0.38
    for j, r in enumerate(rows):
        vals = [sum(v for k, v in r["breakdown_ms"].items() if k.startswith(pref)) for _, pref in groups]
        b.barh(x + (j - 0.5) * w, vals, w, color=[SERIES[3], SERIES[6]][j % 2],
               label=f"{r['kind']} (block {r['ms']:.0f} ms, hooks off)")
    b.set_yticks(x, [g for g, _ in groups], fontsize=7)
    b.invert_yaxis()
    b.set_xlabel("ms per block (profiling hooks on: synchronizing)")
    b.set_title("Stage breakdown, N = 4096, fast operating point")
    b.legend(fontsize=7)
    fig.savefig(FIG / "v5_roofline_and_breakdown.png")
    plt.close(fig)


def fig_speed_vram():
    rows = load("v5_benchmark.json")
    if not rows:
        return
    one = [r for r in rows if r.get("depth", 1) == 1]
    ns = sorted({r["n"] for r in one})
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.4))
    for i, m in enumerate(LABEL):
        sel = sorted([r for r in one if r["method"] == m and r.get("ms")], key=lambda r: r["n"])
        if not sel:
            continue
        kw = dict(color=SERIES[i], marker="o", label=LABEL[m], ls="--" if m in ("dense_fp16", "v5b_c32") else "-")
        ax[0].plot([r["n"] for r in sel], [r["ms"] for r in sel], **kw)
        ax[1].plot([r["n"] for r in sel], [r["active_peak_gb"] for r in sel], **kw)
        for r in one:
            if r["method"] == m and r.get("failed"):
                ax[1].scatter([r["n"]], [10.5], marker="x", color=SERIES[i], s=40)
    for a in ax:
        logx(a, ns)
        a.set_yscale("log")
        a.set_xlabel("N (vertices)")
    ax[0].set_ylabel("one block, median of chained blocks (ms)")
    ax[0].set_title("Latency, family A, C = 128, b = 64, fp16 entries (one run)")
    ax[1].set_ylabel("peak MLX active memory incl. state (GB)")
    ax[1].set_title("Peak memory (x: watchdog stop; missing: estimate > 8 GB, not launched)", fontsize=8.5)
    for n, gb, lab in ((4096, 0.65, "T2: 0.65 GB"), (8192, 1.8, "T2: 1.8 GB")):
        ax[1].scatter([n], [gb], marker="_", s=300, color=INK, zorder=5)
        ax[1].annotate(lab, (n, gb), fontsize=6.5, color=INK2, xytext=(-12, -12), textcoords="offset points")
    ax[0].legend(fontsize=7)
    fig.savefig(FIG / "v5_speedup_and_vram.png")
    plt.close(fig)


if __name__ == "__main__":
    fig_roofline()
    fig_speed_vram()
