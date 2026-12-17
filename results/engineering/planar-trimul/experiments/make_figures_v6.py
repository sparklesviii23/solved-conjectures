"""v6 figures (light and dark), in the visual system of make_figures_benchmarks.py.

Reads results/v6_{p1,p2,p3,p4,p5}.json; writes
  figures/v6_fock_hankel_wormhole_{dark,light}.png
  figures/v6_fermion_boson_attn_{dark,light}.png
  figures/v6_recycle_defect_{dark,light}.png
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "experiments"))

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.ticker import FuncFormatter, NullLocator  # noqa: E402

from make_figures_benchmarks import DPI, THEMES, footnote, frame, heading, plot_series, style  # noqa: E402

RES = ROOT / "results"
FIG = ROOT / "figures"

# Fixed entity -> categorical slot for all v6 figures.
SLOT = {"base": 4, "v5": 1, "new": 0, "new2": 2, "alt": 3, "alt2": 6, "opt": 5, "alt3": 7}


def load(name):
    return json.loads((RES / f"v6_{name}.json").read_text())


def pct(v, _=None):
    if v >= 1:
        return f"{v * 100:.0f}%"
    if v >= 0.1:
        return f"{v * 100:.0f}%"
    if v >= 0.01:
        return f"{v * 100:.1f}%"
    return f"{v * 100:.2g}%"


def panel_title(ax, t, text):
    ax.set_title(text, loc="left", fontsize=10.5, color=t["ink"], fontweight="bold", pad=8)


def bar_panel(ax, t, labels, vals, cols, fmt=pct, xmax=None):
    y = np.arange(len(labels))[::-1]
    ax.barh(y, vals, color=cols, height=0.62, zorder=3)
    ax.set_yticks(y, labels, fontsize=8.6)
    for yy, v in zip(y, vals):
        ax.text(v, yy, "  " + fmt(v), va="center", ha="left", fontsize=8.4, color=t["ink"])
    ax.xaxis.set_major_formatter(FuncFormatter(pct))
    if xmax:
        ax.set_xlim(0, xmax)
    frame(ax, t, "x")
    ax.tick_params(axis="y", length=0)


def legend(ax, t, loc="best", ncol=1):
    lg = ax.legend(loc=loc, fontsize=8.2, ncol=ncol, handlelength=1.6, labelcolor=t["ink"])
    return lg


# ------------------------------------------------------------------------------------------------ fig 1
def fig_fock_hankel_wormhole(t, mode):
    p1, p2, p3 = load("p1"), load("p2"), load("p3")
    S = t["series"]
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.9))
    fig.subplots_adjust(left=0.105, right=0.985, top=0.78, bottom=0.14, wspace=0.42)

    # (a) P1, N = 1024
    rows = [r for r in p1["rows"] if r["N"] == 1024 and r["seed"] == 0]
    pick = [("flat SVD r 12", "flat_svd", 12, None, SLOT["base"]), ("flat SVD r 16", "flat_svd", 16, None, SLOT["base"]),
            ("v5 H² r 12", "v5_h2", 12, None, SLOT["v5"]), ("v5 H² r 16", "v5_h2", 16, None, SLOT["v5"]),
            ("Fock r_Z 6, m 2 (D 28)", "fock_project", 6, 2, SLOT["new"]),
            ("Fock r_Z 6, m 3 (D 84)", "fock_project", 6, 3, SLOT["new"]),
            ("Fock r_Z 8, m 3 (D 165)", "fock_project", 8, 3, SLOT["new"]),
            ("Fock skeleton r_Z 8, m 3", "fock_skeleton", 8, 3, SLOT["new2"])]
    labels, vals, cols = [], [], []
    for lab, m, r, mm, slot in pick:
        hit = [x for x in rows if x["method"] == m and x["r"] == r and (mm is None or x.get("m") == mm)]
        if hit:
            labels.append(lab)
            vals.append(hit[0]["err"])
            cols.append(S[slot])
    bar_panel(axs[0], t, labels, vals, cols, xmax=max(vals) * 1.3)
    panel_title(axs[0], t, "P1  gated operands of a rank-8 state")
    axs[0].set_xlabel("relative error of Y = A Bᵀ  (N 1,024)")

    # (b) P2, N = 1024
    ax = axs[1]
    acc = [r for r in p2["acc"] if r["N"] == 1024]
    series = [("per-operand SVD", "operand_svd", False, None, SLOT["base"], False),
              ("self-Gramian (v1–v5 rule)", "self_gramian", False, None, SLOT["v5"], False),
              ("self-Gramian + DC peel", "self_gramian", True, None, SLOT["alt"], True),
              ("Hankel + DC peel", "hankel", True, 1, SLOT["new"], False),
              ("Eckart–Young optimum", "optimal", True, None, SLOT["opt"], True)]
    for lab, m, peel, pw, slot, dashed in series:
        pts = sorted((r["r"], r["err_ring"]) for r in acc if r["method"] == m and r["peel"] == peel
                     and (pw is None or r["power"] == pw))
        plot_series(ax, t, [p[0] for p in pts], [p[1] for p in pts], S[slot], dashed=dashed)
        ax.plot([], [], color=S[slot], lw=2, ls=(0, (4, 3)) if dashed else "-", label=lab)
    ax.set_yscale("log")
    ax.set_xticks([8, 12, 16])
    ax.yaxis.set_major_formatter(FuncFormatter(pct))
    ax.yaxis.set_minor_locator(NullLocator())
    frame(ax, t)
    ax.set_xlabel("rank r")
    ax.set_ylabel("error / ‖A_ring B_ringᵀ‖  (float64)")
    ax.set_ylim(3e-4, 1e2)
    panel_title(ax, t, "P2  cancellation along k + DC 10²")
    legend(ax, t, "lower left")

    # (c) P3, N = 1024 per-block
    ax = axs[2]
    run = [r for r in p3["runs"] if r["N"] == 1024 and r["kind"] == "P3"][0]
    for name, lab, slot, dashed in (("static_r12", "static r 12", SLOT["v5"], False),
                                    ("static_r24", "static r 24", SLOT["base"], True),
                                    ("reverse_12_24", "reverse rank 12→24", SLOT["alt"], True),
                                    ("worm_a1_r12", "wormholes α 1, r 12", SLOT["new"], False)):
        row = [x for x in run["rows"] if x["name"] == name][0]
        ax.plot(np.arange(48), row["per_block"], color=S[slot], lw=1.8, ls=(0, (4, 3)) if dashed else "-",
                label=f"{lab}  (drift {pct(row['drift'])})")
    ax.axvline(24, color=t["ink2"], lw=0.8, ls=":")
    ax.set_yscale("log")
    ax.set_ylim(3e-7, 4e-2)
    ax.yaxis.set_major_formatter(FuncFormatter(pct))
    frame(ax, t)
    ax.set_xlabel("block l  (injection at 24)")
    ax.set_ylabel("per-block error of Y_l")
    panel_title(ax, t, "P3  48-block stack, family A")
    legend(ax, t, "lower right")

    heading(fig, t, "v6: Fock lift, Hankel truncation and wormholes against their stress cases",
            "Measured on the synthetic P1–P3 generators. The Fock lift loses on P1; the Hankel truncation and the"
            " wormholes win on P2 and P3.", y=0.975)
    footnote(fig, t, "CPU float32 except panel b (float64). Bases of v5 H² are randomized; the other H² rows use exact"
                     " block bases. Source: results/v6_p1.json, v6_p2.json, v6_p3.json.")
    fig.savefig(FIG / f"v6_fock_hankel_wormhole_{mode}.png", dpi=DPI)
    plt.close(fig)


# ------------------------------------------------------------------------------------------------ fig 2
def fig_fermion_boson(t, mode):
    d = load("p4")
    S = t["series"]
    sc = d["scaling"]
    ns = [r["N"] for r in sc]
    fig, axs = plt.subplots(1, 3, figsize=(15.5, 4.9))
    fig.subplots_adjust(left=0.06, right=0.985, top=0.78, bottom=0.14, wspace=0.34)
    ax = axs[0]
    for key, lab, slot, dashed in (("dense_ms", f"streamed exact softmax (slope {d['slope_dense_ms']:.2f})", SLOT["base"], False),
                                   ("fb_ms", f"fermion–boson (slope {d['slope_fb_ms']:.2f})", SLOT["new"], False),
                                   ("fermion_only_ms", "fermions only (no sea)", SLOT["alt"], True)):
        plot_series(ax, t, ns, [r[key] for r in sc], S[slot], dashed=dashed)
        ax.plot([], [], color=S[slot], lw=2, ls=(0, (4, 3)) if dashed else "-", label=lab)
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xticks(ns, [f"{n:,}" for n in ns])
    ax.xaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v / 1000:g} s" if v >= 1000 else f"{v:g} ms"))
    frame(ax, t)
    ax.set_xlabel("N")
    ax.set_ylabel("wall clock, one head (M4 Pro, MLX fp32)")
    panel_title(ax, t, "Latency")
    legend(ax, t, "upper left")

    ax = axs[1]
    for key, lab, slot, dashed in (("err_fb", "fermion–boson (near + top-32 bias, r_b 12, Taylor-2)", SLOT["new"], False),
                                   ("err_fermion_only", "fermions only, renormalized", SLOT["alt"], True)):
        plot_series(ax, t, ns, [r[key] for r in sc], S[slot], dashed=dashed)
        ax.plot([], [], color=S[slot], lw=2, ls=(0, (4, 3)) if dashed else "-", label=lab)
    wn = d["falsifier"]
    ax.plot([w["N"] for w in wn], [w["err"] for w in wn], ls="none", marker="X", ms=8, color=S[SLOT["alt2"]],
            label="white-noise falsifier (fermion–boson)")
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xticks(ns, [f"{n:,}" for n in ns])
    ax.xaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_major_formatter(FuncFormatter(pct))
    frame(ax, t)
    ax.set_xlabel("N")
    ax.set_ylabel("relative error vs exact softmax")
    panel_title(ax, t, "Accuracy on P4")
    legend(ax, t, "center right")

    ax = axs[2]
    ce = d["certs"]
    x = np.arange(len(ce))
    w = 0.26
    for j, (key, lab, slot) in enumerate((("iso_median", "isotropic Cauchy–Schwarz bound", SLOT["v5"]),
                                          ("aniso_median", "3-axis anisotropic bound", SLOT["new"]),
                                          ("true_median", "true logit spread", SLOT["opt"]))):
        ax.bar(x + (j - 1) * w, [c[key] for c in ce], w, color=S[slot], label=lab, zorder=3)
    ax.axhline(ce[0]["tau"], color=t["ink2"], lw=0.9, ls=(0, (4, 3)))
    ax.text(len(ce) - 0.5, ce[0]["tau"], f" τ {ce[0]['tau']:g}", va="bottom", ha="right", fontsize=8.4, color=t["ink2"])
    ax.set_xticks(x, [f"{c['N']:,}\n{c['iso_pass'] * 100:.0f}% / {c['aniso_pass'] * 100:.0f}%" for c in ce], fontsize=8.2)
    frame(ax, t)
    ax.set_xlabel("N, and share of (i, j) certified: isotropic / anisotropic")
    ax.set_ylabel("median spread bound over k (logit units)")
    ax.set_ylim(0, 12.5)
    panel_title(ax, t, "Spread certificates")
    legend(ax, t, "upper left", ncol=2)
    heading(fig, t, "v6: fermion–boson split softmax for triangle attention",
            "O(N²) work: exact near-band and top-bias keys plus a rank-12 bias condensate. Sub-cubic slope;"
            " slower than the exact GEMM softmax up to N 2,048, 1.17x faster at N 4,096.", y=0.975)
    footnote(fig, t, "d = d_v = 32, one head, fp32. Errors at N 4,096 on every 16th row chunk. Source: results/v6_p4.json.")
    fig.savefig(FIG / f"v6_fermion_boson_attn_{mode}.png", dpi=DPI)
    plt.close(fig)


# ------------------------------------------------------------------------------------------------ fig 3
def fig_recycle(t, mode):
    d = load("p5")
    S = t["series"]
    fig, axs = plt.subplots(1, 2, figsize=(13.2, 4.9))
    fig.subplots_adjust(left=0.075, right=0.985, top=0.78, bottom=0.14, wspace=0.3)
    taus = np.arange(1, d["params"]["n_recycle"] + 1)
    ax = axs[0]
    for name, lab, slot, dashed in (("h2", "H² every recycle (G 8)", SLOT["v5"], False),
                                    ("h2_G1", "H² every recycle (G 1)", SLOT["base"], True),
                                    ("deriv_dense_anchor", "∂τ derivative, dense anchor", SLOT["new"], False),
                                    ("deriv_h2_anchor", "∂τ derivative, H² anchor", SLOT["new2"], True),
                                    ("deriv_bf16", "∂τ derivative, bf16 anchors", SLOT["alt"], True),
                                    ("sigma_delta", "ΣΔ basis feedback", SLOT["alt2"], False)):
        row = [x for x in d["runs"] if x["r"] == 4 and x["name"] == name][0]
        tt, errs = taus, np.asarray(row["err"])
        if errs[0] == 0:  # dense anchor: recycle 1 is exact, not shown on the log axis
            tt, errs = taus[1:], errs[1:]
        plot_series(ax, t, tt, errs, S[slot], dashed=dashed)
        ax.plot([], [], color=S[slot], lw=2, ls=(0, (4, 3)) if dashed else "-", label=lab)
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(FuncFormatter(pct))
    ax.set_xticks(taus)
    frame(ax, t)
    ax.set_xlabel("recycle τ")
    ax.set_ylabel("relative error of Z^(τ) vs dense recycles")
    ax.set_ylim(1e-3, 1e-1)
    ax.yaxis.set_minor_locator(NullLocator())
    panel_title(ax, t, "P5  48 blocks, 10 recycles, r 4")
    legend(ax, t, "upper right", ncol=2)

    ax = axs[1]
    row = [x for x in d["runs"] if x["r"] == 4 and x["name"] == "deriv_dense_anchor"][0]
    dg = row["diag"]
    tt = [g["tau"] for g in dg]
    for key, lab, slot, dashed in (("rel_dA", "‖dA‖ / ‖A‖ (mean over blocks)", SLOT["alt"], False),
                                   ("eps_diff", "H² error on the differential products", SLOT["new"], False),
                                   ("eps_full", "H² error on the full product", SLOT["v5"], True)):
        plot_series(ax, t, tt, [g[key] for g in dg], S[slot], dashed=dashed)
        ax.plot([], [], color=S[slot], lw=2, ls=(0, (4, 3)) if dashed else "-", label=lab)
    plot_series(ax, t, taus, np.maximum(d["dZ"], 1e-7), S[SLOT["opt"]], dashed=True)
    ax.plot([], [], color=S[SLOT["opt"]], lw=2, ls=(0, (4, 3)), label="‖ΔZ‖ / ‖Z‖ (dense iteration)")
    ax.set_yscale("log")
    ax.yaxis.set_major_formatter(FuncFormatter(pct))
    ax.set_xticks(taus)
    frame(ax, t)
    ax.set_xlabel("recycle τ")
    panel_title(ax, t, "Why the error does not decay")
    legend(ax, t, "upper right")
    heading(fig, t, "v6: recycle-derivative defect correction",
            "Recycle 1 is exact (dense anchor). The differentials shrink, but their relative H² error grows,"
            " and each anchor carries all earlier errors forward.", y=0.975)
    footnote(fig, t, "N 256, b 32, C 8, γ 0.1, residual scale 0.1 (selected so the dense iteration contracts)."
                     " Source: results/v6_p5.json.")
    fig.savefig(FIG / f"v6_recycle_defect_{mode}.png", dpi=DPI)
    plt.close(fig)


if __name__ == "__main__":
    for mode, t in THEMES.items():
        style(t)
        fig_fock_hankel_wormhole(t, mode)
        fig_fermion_boson(t, mode)
        fig_recycle(t, mode)
    print("figures written")
