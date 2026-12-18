"""Figures for BMH-Net (dark and light, Okabe-Ito palette). Every plotted number is read from results/*.json.

  bmh_vs_gmt_vs_dense_scaling_{dark,light}.png
  bmh_accuracy_contacts_ablations_{dark,light}.png
  bmh_woodbury_snr_and_falsifier_{dark,light}.png

Run:  python -m benchmarks.make_bmh_figures

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator  # noqa: E402

from benchmarks.make_figures import (DPI, FIG, MB_TICKS, OKABE, THEMES, fmt_mb, fmt_ms, fmt_n, footnote,  # noqa: E402
                                     frame, heading, label_end, load, panel_title, style)
from bmh import criteria as Cr  # noqa: E402

C_DENSE, C_V1, C_BMH = OKABE["vermillion"], OKABE["blue"], OKABE["green"]
ABL = ["BMH-NoWoodbury", "BMH-NoBoseSmooth", "BMH-NoSpectralInit", "BMH-NoDilated", "BMH-3DOnly"]


def logx(ax, Ns):
    ax.set_xscale("log", base=2)
    ax.xaxis.set_major_locator(FixedLocator(Ns))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.xaxis.set_major_formatter(FuncFormatter(fmt_n))
    ax.tick_params(axis="x", labelrotation=45)


# --------------------------------------------------------------------------- 1. scaling
def fig_scaling(t, mode):
    sc, sc1 = load("bmh_scaling.json"), load("gmt_scaling.json")
    rows = sc["rows"]
    Ns = [r["N"] for r in rows]
    g1 = [r for r in sc1["gmt"]]
    dm = [r for r in sc1["dense"] if not r.get("skipped")]
    ds = [r for r in sc1["dense"] if r.get("skipped")]
    fig, axes = plt.subplots(1, 3, figsize=(14.2, 5.0))
    fig.subplots_adjust(left=0.06, right=0.965, top=0.78, bottom=0.2, wspace=0.42)
    fits, f1 = sc.get("fits", {}), sc1.get("fits", {})
    heading(fig, t, "Benchmark C: BMH-Net (GPU only) against GMT-Net v1 and the dense pair tensor",
            f"Forward time α = {fits.get('time_alpha', float('nan')):.2f} (BMH) and "
            f"{f1.get('gmt_time_alpha_N_ge_2048', float('nan')):.2f} (GMT-Net v1) for N ≥ {Cr.FIT_N_MIN:,}; "
            f"dense pair tensor α = {f1.get('dense_time_alpha_N_ge_512', float('nan')):.2f}, not launched above "
            f"N = {max(r['N'] for r in dm):,}.")
    # latency
    ax = axes[0]
    frame(ax, t, "both")
    ax.plot(Ns, [r["default"]["ms"] for r in rows], "-o", color=C_BMH, lw=2, ms=4)
    ax.plot([r["N"] for r in g1], [r["ms"] for r in g1], "-o", color=C_V1, lw=2, ms=4)
    ax.plot([r["N"] for r in dm], [r["ms"] for r in dm], "-o", color=C_DENSE, lw=2, ms=4)
    ax.set_yscale("log")
    logx(ax, Ns)
    ax.yaxis.set_major_formatter(FuncFormatter(fmt_ms))
    label_end(ax, Ns[4], rows[4]["default"]["ms"], "BMH-Net", C_BMH, dy=-14, dx=6, ha="left")
    label_end(ax, g1[-1]["N"], g1[-1]["ms"], "GMT-Net v1", C_V1, dy=10, dx=-6, ha="right")
    label_end(ax, dm[-1]["N"], dm[-1]["ms"], "Dense", C_DENSE, dy=10, dx=-6, ha="right")
    panel_title(ax, t, "Forward latency")
    ax.set_xlabel("N (vertices)")
    # memory
    ax = axes[1]
    frame(ax, t, "both")
    ax.plot(Ns, [r["fixed"]["peak_mb"] for r in rows], "-o", color=C_BMH, lw=2, ms=4)
    ax.plot(Ns, [r["default"]["peak_mb"] for r in rows], "--", color=C_BMH, lw=1.4)
    ax.plot([r["N"] for r in g1], [r["peak_mb"] for r in g1], "-o", color=C_V1, lw=2, ms=4)
    ax.plot([r["N"] for r in dm], [r["peak_mb"] for r in dm], "-o", color=C_DENSE, lw=2, ms=4)
    ax.plot([r["N"] for r in ds], [r["mem_lower_bound_gb"] * 1024 for r in ds], ":", color=C_DENSE, lw=1.6)
    ax.set_yscale("log")
    logx(ax, Ns)
    ax.yaxis.set_major_locator(FixedLocator(MB_TICKS))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_major_formatter(FuncFormatter(fmt_mb))
    label_end(ax, Ns[3], rows[3]["fixed"]["peak_mb"], f"BMH-Net (chunk 1, β = {fits.get('mem_beta_fixed_chunk', float('nan')):.2f})",
              C_BMH, dy=-16, dx=4, ha="left")
    label_end(ax, ds[-1]["N"], ds[-1]["mem_lower_bound_gb"] * 1024, "Dense lower bound\n(not launched)", C_DENSE,
              dy=0, dx=-6, ha="right")
    label_end(ax, g1[-1]["N"], g1[-1]["peak_mb"], "GMT-Net v1", C_V1, dy=12, dx=-6, ha="right")
    panel_title(ax, t, "Peak memory")
    ax.set_xlabel("N (vertices)")
    # preprocessing
    ax = axes[2]
    frame(ax, t, "both")
    ax.plot(Ns, [r["corr_ms"] for r in rows], "-o", color=C_BMH, lw=2, ms=4)
    ax.plot(Ns, [r["prep_ms"] for r in rows], "--", color=C_BMH, lw=1.4)
    ax.plot([r["N"] for r in g1], [r["corr_ms"] for r in g1], "-o", color=C_V1, lw=2, ms=4)
    ax.set_yscale("log")
    logx(ax, Ns)
    ax.yaxis.set_major_formatter(FuncFormatter(fmt_ms))
    ax.legend(handles=[Line2D([], [], color=C_BMH, lw=2, marker="o", ms=4,
                              label=f"BMH E_corr (GPU), α = {fits.get('corr_alpha', float('nan')):.2f}"),
                       Line2D([], [], color=C_BMH, lw=1.4, ls="--", label="BMH all preprocessing"),
                       Line2D([], [], color=C_V1, lw=2, marker="o", ms=4, label="v1 E_corr (CPU)")],
              loc="upper left", frameon=False, fontsize=8.4, labelcolor=t["ink"])
    panel_title(ax, t, "Preprocessing (E_corr)")
    ax.set_xlabel("N (vertices)")
    footnote(fig, t, "Apple M4 Pro, 24 GB. Median of repeated single passes, K = 8 fibers, 8 blocks. BMH dashed line in "
                     "the memory panel: default fiber chunk. v1 and Dense rows: results/gmt_scaling.json (v1 run).")
    fig.savefig(FIG / f"bmh_vs_gmt_vs_dense_scaling_{mode}.png", dpi=DPI)
    plt.close(fig)


# --------------------------------------------------------------------------- 2. accuracy, contacts, ablations
def fig_accuracy(t, mode):
    ab, v1 = load("bmh_ab.json"), load("bench_ab.json")
    full = [ab[f"BMH-Full/seed{s}"] for s in Cr.SEEDS if f"BMH-Full/seed{s}" in ab]
    dense, gmt = v1["Dense"]["test"]["all"], v1["GMT-Full"]["test"]["all"]
    fig, axes = plt.subplots(1, 4, figsize=(15.5, 5.0), gridspec_kw=dict(width_ratios=[1, 1, 1, 1.5]))
    fig.subplots_adjust(left=0.05, right=0.97, top=0.78, bottom=0.2, wspace=0.5)
    bm = {k: np.mean([r["test"]["all"][k] for r in full]) for k in ("rmsd", "agreement", "contacts", "overlap")}
    heading(fig, t, "Benchmark A: BMH-Full against Dense and GMT-Net v1 (same splits, budget and parameter count)",
            f"BMH-Full mean of {len(full)} seeds: RMSD {bm['rmsd']:.2f} Å, agreement {bm['agreement']:.3f}, contacts "
            f"{bm['contacts']:.2f}. Dense: {dense['rmsd']:.2f} Å, {dense['agreement']:.3f}, {dense['contacts']:.2f}.")
    names = ["Dense", "GMT-Full v1", "BMH-Full"]
    cols = [C_DENSE, C_V1, C_BMH]
    for ax, key, title, better, ref in ((axes[0], "rmsd", "Kabsch RMSD (Å), lower is better", "low", None),
                                        (axes[1], "agreement", "Distance agreement, higher is better", "high", None),
                                        (axes[2], "contacts", "Contact recovery, higher is better", "high",
                                         Cr.CONTACT_MIN)):
        frame(ax, t, "y")
        vals = [dense[key], gmt[key], bm[key]]
        ax.bar(range(3), vals, color=cols, width=0.62)
        for s, r in enumerate(full):
            ax.plot(2 + (s - 1) * 0.12, r["test"]["all"][key], "o", ms=4.5, color=t["ink"], zorder=3)
        top = max(r["test"]["all"][key] for r in full)
        for i, v in enumerate(vals):
            ax.annotate(f"{v:.2f}" if key != "agreement" else f"{v:.3f}", (i, max(v, top) if i == 2 else v),
                        xytext=(0, 5), textcoords="offset points", ha="center", va="bottom", fontsize=8.6,
                        color=t["ink"], fontweight="bold")
        if ref is not None:
            ax.axhline(ref, color=t["ink2"], lw=1, ls=":")
            ax.text(2.45, ref, f"gate {ref}", ha="right", va="bottom", fontsize=8, color=t["ink2"])
        ax.set_xticks(range(3))
        ax.set_xticklabels(names, rotation=20)
        panel_title(ax, t, title)
    # ablations
    ax = axes[3]
    frame(ax, t, "x")
    s0 = ab.get("BMH-Full/seed0")
    labels = ["BMH-Full"] + [a for a in ABL if f"{a}/seed0" in ab]
    vals = [s0["test"]["all"]["agreement"]] + [ab[f"{a}/seed0"]["test"]["all"]["agreement"] for a in labels[1:]]
    y = np.arange(len(labels))[::-1]
    ax.barh(y, vals, color=[C_BMH] + [t["ink2"]] * (len(labels) - 1), height=0.62)
    for yi, v, lab in zip(y, vals, labels):
        d = v - vals[0]
        txt = f"{v:.3f}" if lab == "BMH-Full" else f"{v:.3f} (Δ {d:+.3f})"
        ax.text(v, yi, "  " + txt, va="center", fontsize=8.6, color=t["ink"], fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels([l.replace("BMH-", "") for l in labels])
    ax.set_xlim(0, max(vals) * 1.45)
    ax.set_xlabel("distance agreement (seed 0)")
    panel_title(ax, t, "Benchmark B: ablations")
    footnote(fig, t, f"Dots: individual BMH-Full seeds. Ablation differences below {Cr.RESOLUTION} are inside the "
                     "evaluation-to-evaluation fluctuation of one run. Data: results/bmh_ab.json, results/bench_ab.json.")
    fig.savefig(FIG / f"bmh_accuracy_contacts_ablations_{mode}.png", dpi=DPI)
    plt.close(fig)


# --------------------------------------------------------------------------- 3. Woodbury SNR and falsifier
def fig_snr(t, mode):
    inv, fa, fa1 = load("bmh_invariants.json"), load("bmh_falsifier.json"), load("falsifier.json")
    sn = inv["3b_contact_snr"]["mean"]
    fig, axes = plt.subplots(1, 3, figsize=(14.2, 5.0), gridspec_kw=dict(width_ratios=[1.2, 1, 1.4]))
    fig.subplots_adjust(left=0.06, right=0.97, top=0.78, bottom=0.2, wspace=0.42)
    bd = fa["BMH-Full"]["test"]
    fl = fa1["floors"]
    heading(fig, t, "Contact signal, E_corr recall and the 10D rank-12 falsifier",
            f"Segment-pair SNR: raw {sn['seg_snr_raw']:.1f}, filtered {sn['seg_snr_bose']:.1f}, filtered + Woodbury "
            f"{sn['seg_snr_bose_woodbury']:.1f}. Falsifier distance error: BMH {bd['dist']:.3f}, SMACOF "
            f"{fl['smacof_dist']:.3f} (ratio {bd['dist'] / fl['smacof_dist']:.2f}).")
    ax = axes[0]
    frame(ax, t, "y")
    labs = ["raw\n(v1 score)", "Bose-Einstein\nfiltered", "filtered +\nWoodbury"]
    seg = [sn["seg_snr_raw"], sn["seg_snr_bose"], sn["seg_snr_bose_woodbury"]]
    ver = [sn["snr_raw"], sn["snr_bose"], sn["snr_bose_woodbury"]]
    x = np.arange(3)
    ax.bar(x - 0.18, seg, 0.34, color=OKABE["blue"])
    ax.bar(x + 0.18, ver, 0.34, color=OKABE["sky"])
    for xi, v in zip(x - 0.18, seg):
        ax.text(xi, v, f"{v:.1f}", ha="center", va="bottom", fontsize=8.4, color=t["ink"], fontweight="bold")
    for xi, v in zip(x + 0.18, ver):
        ax.text(xi, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8.4, color=t["ink"])
    ax.set_xticks(x)
    ax.set_xticklabels(labs)
    ax.text(0.98, 0.97, "dark: segment-pair SNR\nlight: vertex-pair SNR", transform=ax.transAxes, ha="right", va="top",
            fontsize=8.2, color=t["ink2"])
    panel_title(ax, t, "Contact signal-to-noise (validation)")
    ax = axes[1]
    frame(ax, t, "y")
    labs = ["v1 top-k\nk = 4", "v1 top-k\nk = 6", "BMH E_corr\nk = 6"]
    rec = [sn["rec_v1_k4"], sn["rec_v1_k6"], sn["rec_bmh"]]
    prec = [sn["prec_v1_k4"], sn["prec_v1_k6"], sn["prec_bmh"]]
    ax.bar(x - 0.18, rec, 0.34, color=[C_V1, C_V1, C_BMH])
    ax.bar(x + 0.18, prec, 0.34, color=[C_V1, C_V1, C_BMH], alpha=0.45)
    for xi, v in zip(x - 0.18, rec):
        ax.text(xi, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8.4, color=t["ink"], fontweight="bold")
    for xi, v in zip(x + 0.18, prec):
        ax.text(xi, v, f"{v:.2f}", ha="center", va="bottom", fontsize=8.4, color=t["ink"])
    ax.set_xticks(x)
    ax.set_xticklabels(labs)
    ax.set_ylim(0, 1.12)
    ax.text(0.02, 0.97, "solid: contact-pair recall\npale: edge precision", transform=ax.transAxes, ha="left", va="top",
            fontsize=8.2, color=t["ink2"])
    panel_title(ax, t, "E_corr recall and precision")
    ax = axes[2]
    frame(ax, t, "y")
    bl = fa["BMH-Full"]["blocks"]
    xs = np.arange(len(bl["labels"]))
    handles = [ax.plot(xs, bl["rel_dist"], "-o", color=C_BMH, lw=2, ms=4,
                       label=f"BMH-Full (final {bd['dist']:.3f})")[0]]
    for val, lab, c, ls in ((fa1["GMT-Full"]["test"]["dist"], "GMT-Net v1", C_V1, "--"),
                            (fa1["Dense"]["test"]["dist"], "Dense after MDS", C_DENSE, "--"),
                            (Cr.NEAR_FLOOR_RATIO * fl["smacof_dist"], f"D2 gate ({Cr.NEAR_FLOOR_RATIO} × SMACOF)",
                             t["ink2"], ":"),
                            (fl["smacof_dist"], "SMACOF best 3D fit", t["ink2"], "--")):
        handles.append(ax.axhline(val, color=c, lw=1.2, ls=ls, label=f"{lab} ({val:.3f})"))
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(FixedLocator((0.2, 0.5, 1, 2, 5, 10)))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.legend(handles=handles, loc="center left", bbox_to_anchor=(0.0, 0.42), frameon=False, fontsize=8.2,
              labelcolor=t["ink"])
    ax.set_xticks(xs)
    ax.set_xticklabels([f"{l}\n{'R^' + str(d) if d else ''}" for l, d in zip(bl["labels"], bl["dims"])], fontsize=8)
    ax.set_ylabel("relative distance error |d̂ − d| / |d|")
    panel_title(ax, t, "10D falsifier: error after each block")
    footnote(fig, t, "SNR and E_corr: locked validation split (results/bmh_invariants.json, test 3b). Falsifier: test "
                     "split of falsifier_bench, 300 s training (results/bmh_falsifier.json, results/falsifier.json).")
    fig.savefig(FIG / f"bmh_woodbury_snr_and_falsifier_{mode}.png", dpi=DPI)
    plt.close(fig)


def main():
    FIG.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        style(t)
        fig_scaling(t, mode)
        fig_accuracy(t, mode)
        fig_snr(t, mode)
    print("figures written")


if __name__ == "__main__":
    main()
