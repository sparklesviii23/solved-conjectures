"""Render the four report figures from results/*.json."""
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
ORD = {"planar_2d_spectral": ("2D spectral", SERIES[0]), "linear_1d": ("1D index", SERIES[1]),
       "random": ("random", SERIES[2])}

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
    if not p.exists():
        return None
    res = json.loads(p.read_text())
    extra = RES / name.replace(".json", "_n8192.json")
    if name.startswith("exp3_") and extra.exists():  # measured N = 8192 point; slopes stay 512-4096 fits
        res["rows"] += json.loads(extra.read_text())["rows"]
    return res


def fig_svd():
    rows = load("exp1_spectral_audit.json")
    if not rows:
        return
    kinds = ["heat", "yukawa", "attn"]
    fams = ["A_outerplanar", "B_genus1", "B_genus2", "C_grid", "C_delaunay"]
    fig, ax = plt.subplots(2, 3, figsize=(11, 6.4))
    for j, kind in enumerate(kinds):
        a = ax[0, j]
        for o, (lab, col) in ORD.items():
            r = next(x for x in rows if x["family"] == "A_outerplanar" and x["kind"] == kind and x["ordering"] == o)
            d = np.maximum(np.array(r["offdiag_tail"]), 1e-12)
            a.semilogy(np.arange(1, len(d) + 1), d, color=col, label=lab)
            if r.get("far_row_tail") and o != "random":
                f = np.maximum(np.array(r["far_row_tail"]), 1e-12)
                a.semilogy(np.arange(1, len(f) + 1), f, color=col, ls=":", lw=1.5,
                           label=f"{lab}, shared far-row basis")
        a.set_title(f"family A, {kind}: energy beyond rank k")
        a.set_xlabel("rank k")
        a.set_xlim(1, 40)
        if j == 0:
            a.set_ylabel("1 $-$ E$_k$ (sum over blocks)")
            a.legend(loc="upper right", fontsize=7)
        b = ax[1, j]
        x = np.arange(len(fams))
        w = 0.26
        for i, (o, (lab, col)) in enumerate(ORD.items()):
            vals = [1 - next(r for r in rows if r["family"] == f and r["kind"] == kind and r["ordering"] == o)
                    ["offdiag_energy"]["16"] for f in fams]
            b.bar(x + (i - 1) * w, np.maximum(vals, 1e-12), w * 0.9, color=col, label=lab)
        b.set_yscale("log")
        b.set_xticks(x, ["A", "B g1", "B g2", "C grid", "C Del."])
        b.set_title(f"{kind}: energy missed at rank 16 (1 $-$ E$_{{16}}$)")
        if j == 0:
            b.set_ylabel("unexplained energy fraction")
            b.legend(loc="upper left")
    fig.suptitle("Singular-value decay: non-adjacent off-diagonal blocks, same block set for every ordering "
                 "(N = 1024, b = 64, noise 1e-3)", color=INK)
    fig.tight_layout()
    fig.savefig(FIG / "singular_value_decay.png")
    plt.close(fig)


def fig_err():
    rows = load("exp2_accuracy_vs_rank.json")
    if not rows:
        return
    fams = ["A_outerplanar", "B_genus1", "C_delaunay"]
    fig, ax = plt.subplots(2, 3, figsize=(11, 6.4), sharey="row")
    for j, f in enumerate(fams):
        a = ax[0, j]
        for o, (lab, col) in ORD.items():
            if o == "random":  # no far field at all -> exact, nothing to plot on a log axis
                continue
            sel = sorted([r for r in rows if r["sweep"] == "main" and r["family"] == f and r["ordering"] == o
                          and r["b"] == 64 and r["eta"] == 1.0], key=lambda r: r["rank"])
            ff = sel[0]["far_fraction"]
            a.loglog([r["rank"] for r in sel], [max(r["rel_fro"], 1e-16) for r in sel], "o-", color=col,
                     label=f"{lab} (far {ff:.0%})")
        for mode, ls in (("htree_h_dense", "--"), ("htree_hh", ":")):
            sel = sorted([r for r in rows if r["sweep"] == mode and r["family"] == f
                          and r["ordering"] == "planar_2d_spectral"], key=lambda r: r["rank"])
            if sel:
                a.loglog([r["rank"] for r in sel], [max(r["rel_fro"], 1e-16) for r in sel], ls, color=INK2,
                         label="H-tree " + ("A$_H$B$^T$" if mode == "htree_h_dense" else "H$\\times$H") + ", b = 32")
        a.set_title(f"{f}: flat H$^2$, b = 64, $\\eta$ = 1", fontsize=9)
        a.set_xlabel("rank r")
        logx(a, [2, 4, 8, 16, 32])
        if j == 0:
            a.set_ylabel("relative Frobenius error")
        a.legend(fontsize=7)
        b = ax[1, j]
        for i, eta in enumerate((0.8, 1.0, 1.5, 2.0)):
            sel = sorted([r for r in rows if r["sweep"] == "main" and r["family"] == f
                          and r["ordering"] == "planar_2d_spectral" and r["b"] == 64 and r["eta"] == eta],
                         key=lambda r: r["rank"])
            b.loglog([r["rank"] for r in sel], [max(r["rel_fro"], 1e-16) for r in sel], "o-", color=SERIES[i],
                     label=f"$\\eta$ = {eta} (far {sel[0]['far_fraction']:.0%})")
        b.set_title(f"{f}: 2D spectral, b = 64, $\\eta$ sweep", fontsize=8.5)
        b.set_xlabel("rank r")
        logx(b, [2, 4, 8, 16, 32])
        if j == 0:
            b.set_ylabel("relative Frobenius error")
        b.legend(fontsize=7)
    fig.suptitle("Contraction error vs rank (N = 1024, mixed heat / Yukawa / attention channels; "
                 "random order has 0% far blocks and is exact, not shown)", color=INK)
    fig.tight_layout()
    fig.savefig(FIG / "error_vs_rank.png")
    plt.close(fig)


def fig_speed():
    data = {d: load(f"exp3_{d}.json") for d in ("cpu", "mps", "mlx")}
    data = {k: v for k, v in data.items() if v}
    if not data:
        return
    fig, ax = plt.subplots(1, len(data) + 1, figsize=(4 * (len(data) + 1), 3.8))
    for j, (dev, res) in enumerate(data.items()):
        a = ax[j]
        methods = sorted({(r["method"], r["rank"]) for r in res["rows"]})
        order = [m for m in methods if m[0].startswith("dense")] + [m for m in methods if not m[0].startswith("dense")]
        for i, (m, rk) in enumerate(order):
            sel = sorted([r for r in res["rows"] if (r["method"], r["rank"]) == (m, rk)], key=lambda r: r["n"])
            lab = m if rk == 0 else f"{m} r={rk}"
            lab += f"  (slope {res['slopes'].get(f'{m}_r{rk}', float('nan')):.2f})"
            col = INK if m == "dense" or m == "dense_fp32" else SERIES[i % len(SERIES)]
            ls = "--" if "fp16" in m else "-"
            a.loglog([r["n"] for r in sel], [r["ms"] / 1e3 for r in sel], "o" + ls, color=col, label=lab, markersize=4)
        a.set_title(f"{dev.upper()}: latency, C$_h$ = 128")
        a.set_xlabel("N")
        a.set_ylabel("seconds (median)")
        logx(a, sorted({r["n"] for r in res["rows"]}))
        a.legend(fontsize=6.5)
    a = ax[-1]
    res = data.get("cpu") or next(iter(data.values()))
    methods = sorted({(r["method"], r["rank"]) for r in res["rows"]})
    for i, (m, rk) in enumerate(methods):
        sel = sorted([r for r in res["rows"] if (r["method"], r["rank"]) == (m, rk)], key=lambda r: r["n"])
        col = INK if m == "dense" else SERIES[i % len(SERIES)]
        a.loglog([r["n"] for r in sel], [r["work_mb_per_ch"] for r in sel], "o-", color=col,
                 label=m if rk == 0 else f"{m} r={rk}", markersize=4)
    ns = np.array([128, max(r["n"] for r in res["rows"])])
    a.loglog(ns, ns ** 2 * 4 / 2 ** 20, ":", color=INK2, label="one N$\\times$N fp32 output")
    a.set_title("working memory per channel (CPU, live tensors)")
    a.set_xlabel("N")
    a.set_ylabel("MB per channel")
    logx(a, sorted({r["n"] for r in res["rows"]}))
    a.legend(fontsize=6.5)
    fig.tight_layout()
    fig.savefig(FIG / "speedup_and_vram.png")
    plt.close(fig)


def fig_stack():
    res = load("exp4_deep_stack_stability.json")
    if not res:
        return
    f = res["forward"]
    fig, ax = plt.subplots(1, 4 if "gradient" in res else 2, figsize=(15, 3.6))
    L = np.arange(f["depth"])
    for i, (k, v) in enumerate(f["drift"].items()):
        col = INK if k == "adaptive" else SERIES[i]
        ax[0].semilogy(L, v, color=col, label=("adaptive" if k == "adaptive" else f"r = {k}"))
    ax[0].axhline(0.01, color=INK2, ls=":", lw=1)
    ax[0].text(f["depth"] - 1, 0.0115, "1%", color=INK2, fontsize=7, ha="right")
    ax[0].set_title(f"48-block drift, N = {f['n']}, C = {f['c']}")
    ax[0].set_xlabel("block l")
    ax[0].set_ylabel("$\\|z_l - z_l^{dense}\\| / \\|z_l^{dense}\\|$")
    ax[0].legend(fontsize=7)
    for i, (k, v) in enumerate(f["local"].items()):
        ax[1].semilogy(L, v, color=SERIES[i], label=f"r = {k}")
    ax[1].axhline(f["tau"], color=INK2, ls=":", lw=1)
    ax[1].set_title("per-block contraction error (dense input)")
    ax[1].set_xlabel("block l")
    ax[1].set_ylabel("$\\|y - y^{dense}\\| / \\|y^{dense}\\|$")
    ax[1].legend(fontsize=7)
    if "gradient" in res:
        g = res["gradient"]
        ratio = np.array(g["grad_norm"]["h2"]) / np.array(g["grad_norm"]["dense"])
        ax[2].semilogy(np.arange(g["depth"]), np.maximum(np.abs(ratio - 1), 1e-9), color=SERIES[0],
                       label="|$\\|g_{h2}\\| / \\|g_{dense}\\|$ $-$ 1|")
        ax[2].set_title(f"weight gradients vs dense, r = {g['rank']}, N = {g['n']}\n"
                        f"(1 $-$ cosine <= {1 - min(g['grad_cosine']):.1e}, float32 rounding level)", fontsize=8.5)
        ax[2].set_xlabel("block l")
        ax[2].set_ylabel("relative gradient-norm deviation")
        ax[2].legend(fontsize=7)
        ax[3].plot(g["train_loss"]["dense"], color=INK, label="dense")
        ax[3].plot(g["train_loss"]["h2"], color=SERIES[0], ls="--", label=f"H$^2$ r = {g['rank']}")
        ax[3].set_title("40 Adam steps, 48 blocks (N = 256, C = 32)")
        ax[3].set_xlabel("step")
        ax[3].set_ylabel("loss")
        ax[3].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(FIG / "deep_stack_stability.png")
    plt.close(fig)


if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    fig_svd()
    fig_err()
    fig_speed()
    fig_stack()
    print(sorted(p.name for p in FIG.glob("*.png")))
