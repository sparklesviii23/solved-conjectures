"""Render the v3 figures from results/v3_*.json."""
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


def load(name):
    p = RES / name
    return json.loads(p.read_text()) if p.exists() else None


def logx(a, ticks):
    a.set_xscale("log")
    a.set_xticks(ticks, [str(t) for t in ticks])
    a.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())


def fig_pareto():
    rows = load("v3_ablation.json")
    if not rows:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.4))
    a = ax[0]
    grid = [x for x in rows if x["design"] == "grid"]
    for i, G in enumerate((1, 4, 8, 16)):
        sel = [x for x in grid if x["G"] == G]
        a.scatter([x["latency_ms_2048"] for x in sel], [100 * x["drift"] for x in sel], s=[18 + 3 * x["p"] for x in sel],
                  color=SERIES[i], label=f"G = {G}", alpha=0.85, edgecolor="white", linewidth=0.8)
        for x in sel:
            a.annotate(f"r{x['r']}p{x['p']}", (x["latency_ms_2048"], 100 * x["drift"]), fontsize=5.5, color=INK2,
                       xytext=(3, 2), textcoords="offset points")
    a.axhline(2.0, color=INK2, ls=":", lw=1)
    a.axhline(5.0, color=INK2, ls="--", lw=1)
    a.text(a.get_xlim()[0], 2.1, "2% (accurate)", fontsize=7, color=INK2)
    a.text(a.get_xlim()[0], 5.2, "5% (fast)", fontsize=7, color=INK2)
    a.set_yscale("log")
    a.set_xlabel("one-block latency at N = 2048, fp16 (ms)")
    a.set_ylabel("48-block drift, family A, N = 512 (%)")
    a.set_title("(G, r, p) grid, cross-fiber bases every block (marker size ~ p)")
    a.legend(fontsize=7)
    b = ax[1]
    modes = [x for x in rows if x["G"] == 8]  # mode runs plus the grid runs of the same configuration
    fams = ["A_outerplanar", "B_genus1", "C_delaunay"]
    ml = ["static_basis", "bug_every_2", "bug_fiber", "hybrid_exact_4"]
    w = 0.1
    xs = np.arange(len(fams))
    k = 0
    for ri, (r, p) in enumerate(((8, 12), (16, 24))):
        for mi, m in enumerate(ml):
            vals = []
            for f in fams:
                v = [x["drift"] for x in modes if x["family"] == f and x["r"] == r and x["p"] == p and x["mode"] == m]
                vals.append(100 * v[0] if v else np.nan)
            b.bar(xs + (k - 3.5) * w, vals, w * 0.9, color=SERIES[mi], alpha=0.55 if ri == 0 else 1.0,
                  label=f"{m} (r{r}p{p})")
            k += 1
    b.set_xticks(xs, ["A outerplanar", "B genus 1", "C Delaunay"])
    b.set_yscale("log")
    b.axhline(2.0, color=INK2, ls=":", lw=1)
    b.set_ylabel("48-block drift (%)")
    b.set_title("refresh modes, G = 8 (light: r = 8, p = 12; dark: r = 16, p = 24)")
    b.legend(fontsize=6, ncol=2)
    fig.tight_layout()
    fig.savefig(FIG / "v3_pareto_drift_vs_speed.png")
    plt.close(fig)


def fig_speed():
    rows = load("v3_benchmark.json")
    if not rows:
        return
    ns = sorted({r["n"] for r in rows})
    style = {"dense_fp16": (INK, "-", "dense MLX fp16"), "dense_fp32": (INK2, "--", "dense MLX fp32"),
             "v2_r8": (SERIES[1], "--", "v2 persistent r = 8"), "v3_accurate": (SERIES[0], "-", "v3-accurate"),
             "v3_fast": (SERIES[2], "-", "v3-fast"), "native_r8": (SERIES[6], ":", "native skeleton (not dense-equivalent)")}
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2))
    for m, (col, ls, lab) in style.items():
        sel = sorted([r for r in rows if r["method"] == m], key=lambda r: r["n"])
        if not sel:
            continue
        if m.startswith("v3"):
            cfg = sel[0]
            lab += f" (G={cfg.get('G')}, r={cfg.get('r')}, p={cfg.get('p')})"
        ax[0].loglog([r["n"] for r in sel], [r["ms"] / 1e3 for r in sel], "o" + ls, color=col, label=lab, markersize=4)
        ax[1].loglog([r["n"] for r in sel], [r["peak_gb"] for r in sel], "o" + ls, color=col, label=lab, markersize=4)
    lb = sorted({(r["n"], r["dense_lower_bound_gb_fp16"]) for r in rows})
    ax[1].loglog([x[0] for x in lb], [x[1] for x in lb], ":", color=INK2, lw=1.2, label="dense fp16 lower bound 4N$^2$C")
    ax[1].axhline(10.5, color=SERIES[7], ls="-.", lw=1)
    ax[1].text(ns[0], 11.2, "10.5 GB guard", color=SERIES[7], fontsize=7)
    ax[0].set_title("one full block, C = 128, b = 64")
    ax[0].set_ylabel("seconds (median)")
    ax[1].set_title("peak footprint incl. resident state")
    ax[1].set_ylabel("GB")
    for a in ax:
        a.set_xlabel("N")
        logx(a, ns)
        a.legend(fontsize=6.5)
    fig.tight_layout()
    fig.savefig(FIG / "v3_speedup_and_vram.png")
    plt.close(fig)


def fig_breakdown():
    bd = load("v3_breakdown.json")
    audit = load("v3_v2_memory_audit.json")
    v3a = load("v3_memory_audit_v3.json")
    if not bd:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.0))
    a = ax[0]
    labels, segs = [], []
    for row in bd:
        labels.append(f"{row['method']}\nN={row['n']}")
        if row["method"].startswith("v2"):
            segs.append([("stage A (2 passes)", row["stage_a_ms"]), ("contraction", row["contract_ms"]),
                         ("stage C (2 passes)", row["stage_c_ms"])])
        else:
            segs.append([("fiber bases (A)", row["fiber_bases_ms"]),
                         ("A+B fused: rest", row["stage_ab_ms"] - row["fiber_bases_ms"]),
                         ("stage C (incl. bases)", row["stage_c_ms"])])
    names = []
    for s in segs:
        for nme, _ in s:
            if nme not in names:
                names.append(nme)
    left = np.zeros(len(segs))
    for i, nme in enumerate(names):
        vals = np.array([dict(s).get(nme, 0.0) for s in segs])
        a.barh(np.arange(len(segs)), vals, left=left, color=SERIES[i % len(SERIES)], label=nme, height=0.6,
               edgecolor="white", linewidth=1)
        left += vals
    a.set_yticks(np.arange(len(segs)), labels)
    a.invert_yaxis()
    a.set_xlabel("ms per block (fp16; v2: r = 8; v3_fast: G = 1, r = 12, p = 12)")
    a.set_title("where the time goes")
    a.legend(fontsize=6.5)
    b = ax[1]
    if audit:
        bars = []
        for rec in audit:
            d = rec["decomposition"]
            bars.append((f"v2 N={rec['n']}", [("resident state", d["raw_state_gb"]), ("live a, b, y", d["live_a_b_gb"] + d["live_y_gb"]),
                                             ("contraction scratch", d["contraction_scratch_gb"])], d["peak_gb"]))
        if v3a:
            for rec in v3a:
                bars.append((f"v3 (G={rec['G']}, r={rec['r']}, p={rec['p']}) N={rec['n']}", [("resident state", rec["state_gb"]),
                                                  ("live a, b, y", rec["live_gb"]),
                                                  ("contraction scratch", max(rec["peak_gb"] - rec["state_gb"] - rec["live_gb"], 0))],
                             rec["peak_gb"]))
        left = np.zeros(len(bars))
        cats = ["resident state", "live a, b, y", "contraction scratch"]  # v3: live = y; scratch = all other transients
        for i, c in enumerate(cats):
            vals = np.array([dict(x[1]).get(c, 0.0) for x in bars])
            b.barh(np.arange(len(bars)), vals, left=left, color=SERIES[i], label=c, height=0.6, edgecolor="white", linewidth=1)
            left += vals
        for i, x in enumerate(bars):
            b.text(x[2] + 0.05, i, f"peak {x[2]:.2f} GB", va="center", fontsize=7, color=INK)
        b.set_yticks(np.arange(len(bars)), [x[0] for x in bars])
        b.invert_yaxis()
        b.set_xlabel("GB (fp16, r = 8; for v3 'live' = y, 'scratch' = all transients)")
        b.set_title("where the memory goes (block peak)")
        b.legend(fontsize=6.5, loc="lower right")
    fig.tight_layout()
    fig.savefig(FIG / "v3_stage_breakdown.png")
    plt.close(fig)


if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    fig_pareto()
    fig_speed()
    fig_breakdown()
    print(sorted(p.name for p in FIG.glob("v3_*.png")))
