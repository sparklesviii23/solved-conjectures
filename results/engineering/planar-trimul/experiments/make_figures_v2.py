"""Render the v2 figures from results/exp5_*.json and results/exp6_dualtree_scaling.json."""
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


def logx(a, ticks):
    a.set_xscale("log")
    a.set_xticks(ticks, [str(t) for t in ticks])
    a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())


def load(name):
    p = RES / name
    return json.loads(p.read_text()) if p.exists() else None


def fig_speed():
    rows = load("exp5_bench.json")
    if not rows:
        return
    ns = sorted({r["n"] for r in rows})
    fig, ax = plt.subplots(1, 4, figsize=(16, 3.9))
    style = {("dense", 0): (INK, "-", "dense MLX"), ("v1_flat_h2", 8): (SERIES[1], "--", "v1 flat H$^2$ r=8"),
             ("v1_flat_h2", 16): (SERIES[3], "--", "v1 flat H$^2$ r=16"),
             ("persistent", 8): (SERIES[0], "-", "v2 persistent r=8"), ("persistent", 16): (SERIES[2], "-", "v2 persistent r=16")}
    for j, tag in enumerate(("fp32", "fp16")):
        a, m = ax[j], ax[2 + j]
        for (meth, rk), (col, ls, lab) in style.items():
            sel = sorted([r for r in rows if r["method"] == meth and r["rank"] == rk and r["dtype"] == tag
                          and r["b"] == 64 and np.isfinite(r.get("ms", np.nan))], key=lambda r: r["n"])
            if sel:
                a.loglog([r["n"] for r in sel], [r["ms"] / 1e3 for r in sel], "o" + ls, color=col, label=lab, markersize=4)
                m.loglog([r["n"] for r in sel], [r["peak_mb"] / 1024 for r in sel], "o" + ls, color=col, label=lab,
                         markersize=4)
        lb = sorted({(r["n"], r["dense_lower_bound_mb"]) for r in rows if r["dtype"] == tag and r["b"] == 64})
        m.loglog([x[0] for x in lb], [x[1] / 1024 for x in lb], ":", color=INK2, lw=1.5,
                 label="dense lower bound 4N$^2$C (z, a, b, y)")
        m.axhline(10.5, color=SERIES[7], lw=1, ls="-.")
        m.text(ns[0], 11.3, "10.5 GB run budget", color=SERIES[7], fontsize=7)
        a.set_title(f"one block latency, {tag}, C = 128, b = 64")
        a.set_ylabel("seconds (median)")
        m.set_title(f"peak footprint incl. resident state, {tag}")
        m.set_ylabel("GB")
        for x in (a, m):
            x.set_xlabel("N")
            logx(x, ns)
            x.legend(fontsize=6.5)
    fig.tight_layout()
    fig.savefig(FIG / "v2_speedup_and_vram.png")
    plt.close(fig)


def fig_dualtree():
    res = load("exp6_dualtree_scaling.json")
    if not res:
        return
    rows = res["rows"]
    lab = {"planar_2d_spectral": ("2D spectral (v1)", SERIES[0]), "linear_1d": ("1D index", SERIES[1]),
           "dual_tree": ("dual tree (v2)", SERIES[2])}
    fig, ax = plt.subplots(1, 4, figsize=(16, 3.9))
    for fam, ls in (("A_outerplanar", "-"), ("B_genus2", "--")):
        for o, (name, col) in lab.items():
            sel = sorted([r for r in rows if r["family"] == fam and r["ordering"] == o], key=lambda r: r["n"])
            ns = [r["n"] for r in sel]
            tag = f"{name}, {'A' if fam.startswith('A') else 'B g2'}"
            ax[0].loglog(ns, [r["tree_csp"] for r in sel], "o" + ls, color=col, label=tag, markersize=4)
            ax[1].semilogx(ns, [r["near_max"] for r in sel], "o" + ls, color=col, label=tag, markersize=4)
            s = res["summary"][f"{fam}/{o}"]
            ax[2].loglog(ns, [r["htree_s"] for r in sel], "o" + ls, color=col,
                         label=f"{tag} (slope {s['htree_wall_slope_512_8192']:.2f})", markersize=4)
            hs = [r for r in sel if "hh_flops" in r]
            ax[3].loglog([r["n"] for r in hs], [r["hh_flops"] for r in hs], "o" + ls, color=col,
                         label=f"{tag} (slope {s['hh_flop_slope_512_4096']:.2f})", markersize=4)
    ns = sorted({r["n"] for r in rows})
    ax[0].set_title("hierarchical sparsity constant C$_{sp}$ (b = 32)\n(dual tree at fill 1.0 coincides with 1D index)", fontsize=8.5)
    ax[1].set_title("max near-field degree, flat plan (b = 64)")
    ax[2].set_title("hierarchical A$_H$B$^T$ wall clock (dense output, CPU)")
    ax[3].set_title("formatted H$\\times$H operation count (H-format output)")
    nn = np.array([ns[0], ns[-1]], float)
    ax[2].loglog(nn, ax[2].get_ylim()[0] * 3 * (nn / nn[0]) ** 2, ":", color=INK2, lw=1, label="N$^2$ reference")
    for a in ax:
        a.set_xlabel("N")
        logx(a, ns)
        a.legend(fontsize=6)
    ax[0].set_ylabel("blocks per block row")
    ax[1].set_ylabel("near blocks per row")
    ax[2].set_ylabel("seconds")
    ax[3].set_ylabel("multiply-adds x 2")
    fig.tight_layout()
    fig.savefig(FIG / "v2_familyA_dualtree_scaling.png")
    plt.close(fig)


if __name__ == "__main__":
    fig_speed()
    fig_dualtree()
    print(sorted(p.name for p in FIG.glob("v2_*.png")))
