"""Figures for KBC-Net (dark and light, Okabe-Ito palette). Every plotted number is read from results/*.json.

  kbc_vs_all_scaling_{dark,light}.png
  kbc_accuracy_contacts_ablations_{dark,light}.png
  kbc_condensation_and_falsifier_{dark,light}.png

Run:  python -m benchmarks.make_kbc_figures

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator  # noqa: E402

from benchmarks.make_bmh_figures import logx  # noqa: E402
from benchmarks.make_figures import (DPI, FIG, MB_TICKS, OKABE, THEMES, fmt_mb, fmt_ms, footnote,  # noqa: E402
                                     frame, heading, load, panel_title, style)
from kbc import criteria as Cr  # noqa: E402

C_DENSE, C_V1, C_BMH, C_KBC = (OKABE[k] for k in ("vermillion", "blue", "green", "orange"))
NAMES = ["Dense", "GMT v1", "BMH", "KBC"]
COLS = [C_DENSE, C_V1, C_BMH, C_KBC]


def line(c, label, ls="-", marker="o"):
    return Line2D([], [], color=c, lw=2, ls=ls, marker=marker, ms=4, label=label)


def legend(ax, t, handles, **kw):
    ax.legend(handles=handles, frameon=False, fontsize=8.2, labelcolor=t["ink"], **kw)


def kbc_full():
    ab = load("kbc_ab.json")
    return ab, [ab[f"KBC-Full/seed{s}"] for s in Cr.SEEDS if f"KBC-Full/seed{s}" in ab]


def fig_scaling(t, mode):
    sk, sb, s1 = load("kbc_scaling.json"), load("bmh_scaling.json"), load("gmt_scaling.json")
    rk, rb, rg = sk["rows"], sb["rows"], s1["gmt"]
    rd = [r for r in s1["dense"] if not r.get("skipped")]
    rs = [r for r in s1["dense"] if r.get("skipped")]
    Ns = [r["N"] for r in rk]
    fk = sk["fits"]
    fig, axes = plt.subplots(1, 3, figsize=(14.2, 5.4))
    fig.subplots_adjust(left=0.06, right=0.98, top=0.79, bottom=0.2, wspace=0.3)
    heading(fig, t, "Benchmark C: time, memory and preprocessing from N = 256 to 32,768",
            f"KBC-Net for N ≥ {Cr.FIT_N_MIN:,}: forward α = {fk['time_alpha']:.2f}, memory β = {fk['mem_beta']:.2f}, "
            f"preprocessing α = {fk['prep_alpha']:.2f}. Dense forward α = {s1['fits']['dense_time_alpha_N_ge_512']:.2f}.")
    ax = axes[0]
    for rows, c, get in ((rd, C_DENSE, lambda r: r["ms"]), (rg, C_V1, lambda r: r["ms"]),
                         (rb, C_BMH, lambda r: r["default"]["ms"]), (rk, C_KBC, lambda r: r["default"]["ms"])):
        ax.plot([r["N"] for r in rows], [get(r) for r in rows], "-o", color=c, lw=2, ms=4)
    ax.yaxis.set_major_formatter(FuncFormatter(fmt_ms))
    panel_title(ax, t, "Forward latency")
    ax = axes[1]
    ax.plot([r["N"] for r in rd], [r["peak_mb"] for r in rd], "-o", color=C_DENSE, lw=2, ms=4)
    ax.plot([r["N"] for r in rs], [r["mem_lower_bound_gb"] * 1024 for r in rs], ":", color=C_DENSE, lw=1.6)
    ax.plot([r["N"] for r in rg], [r["peak_mb"] for r in rg], "-o", color=C_V1, lw=2, ms=4)
    ax.plot([r["N"] for r in rb], [r["fixed"]["peak_mb"] for r in rb], "-o", color=C_BMH, lw=2, ms=4)
    ax.plot(Ns, [r["chunked"]["peak_mb"] for r in rk], "-o", color=C_KBC, lw=2, ms=4)
    ax.axhline(Cr.MEM_LIMIT_GB * 1024, color=t["ink2"], lw=1, ls="--")
    panel_title(ax, t, "Peak memory (fixed chunk)")
    ax = axes[2]
    ax.plot([r["N"] for r in rg], [r["corr_ms"] for r in rg], "-o", color=C_V1, lw=2, ms=4)
    ax.plot([r["N"] for r in rb], [r["prep_ms"] for r in rb], "-o", color=C_BMH, lw=2, ms=4)
    ax.plot(Ns, [r["prep_ms"] for r in rk], "-o", color=C_KBC, lw=2, ms=4)
    panel_title(ax, t, "Preprocessing")
    for k, ax in enumerate(axes):
        frame(ax, t, "both")
        ax.set_yscale("log")
        logx(ax, Ns)
        ax.yaxis.set_minor_locator(NullLocator())
        if k == 1:
            ax.yaxis.set_major_locator(FixedLocator(MB_TICKS))
            ax.yaxis.set_major_formatter(FuncFormatter(fmt_mb))
        else:
            ax.yaxis.set_major_formatter(FuncFormatter(fmt_ms))
        lo, hi = ax.get_ylim()
        ax.set_ylim(lo, hi * 12)
        ax.set_xlabel("N (vertices)")
    legend(axes[0], t, [line(c, n) for c, n in zip(COLS, NAMES)], loc="upper right", ncol=2)
    legend(axes[1], t, [line(C_DENSE, "Dense lower bound (not launched)", ":", ""),
                        line(t["ink2"], f"limit {Cr.MEM_LIMIT_GB} GiB", "--", "")], loc="upper left")
    legend(axes[2], t, [line(C_V1, "GMT v1 (CPU, contact search only)"), line(C_BMH, "BMH (all preprocessing)"),
                        line(C_KBC, "KBC (all preprocessing)")], loc="upper left")
    footnote(fig, t, "Apple M4 Pro, 24 GiB. Medians of repeated passes. Dense and GMT v1: results/gmt_scaling.json. BMH: "
                     "results/bmh_scaling.json. KBC: results/kbc_scaling.json.")
    fig.savefig(FIG / f"kbc_vs_all_scaling_{mode}.png", dpi=DPI)
    if mode == "light": fig.savefig(FIG / f"kbc_vs_all_scaling_{mode}.pdf")
    plt.close(fig)


def fig_accuracy(t, mode):
    ab, full = kbc_full()
    v1, bmh = load("bench_ab.json"), load("bmh_ab.json")
    get = lambda r, k: r["test"]["all"][k]                                         # noqa: E731
    b_rows = [bmh[f"BMH-Full/seed{s}"] for s in Cr.SEEDS]
    fig, axes = plt.subplots(1, 5, figsize=(17.5, 5.2), gridspec_kw=dict(width_ratios=[1, 1, 1, 1, 1.5]))
    fig.subplots_adjust(left=0.035, right=0.985, top=0.78, bottom=0.17, wspace=0.42)
    m = {k: float(np.mean([get(r, k) for r in full])) for k in ("rmsd", "agreement", "contacts", "overlap")}
    d = v1["Dense"]["test"]["all"]
    heading(fig, t, "Benchmark A and B: KBC-Net against Dense, GMT-Net v1 and BMH-Net (same splits and budget)",
            f"KBC-Full, mean of {len(full)} seeds: RMSD {m['rmsd']:.4f}, agreement {m['agreement']:.3f}, near pairs "
            f"{m['contacts']:.4f}, overlap {100 * m['overlap']:.5f}%. Dense: {d['rmsd']:.4f}, {d['agreement']:.3f}, "
            f"{d['contacts']:.2f}, {100 * d['overlap']:.2f}%.")
    for ax, (key, title, fmt, gate, sc) in zip(axes, (
            ("rmsd", "RMSD, lower is better", "{:.4f}", None, 1), ("agreement", "Agreement, higher is better", "{:.3f}", None, 1),
            ("contacts", "Near-pair recovery, higher is better", "{:.2f}", Cr.CONTACT_MIN, 1),
            ("overlap", "Overlap (%), lower is better", "{:.5f}", Cr.OVERLAP_MAX, 100))):
        frame(ax, t, "y")
        dots = {2: [sc * get(r, key) for r in b_rows], 3: [sc * get(r, key) for r in full]}
        vals = [sc * d[key], sc * get(v1["GMT-Full"], key), np.mean(dots[2]), np.mean(dots[3])]
        ax.bar(range(4), vals, color=COLS, width=0.64)
        for i, q in dots.items():
            ax.plot(i + 0.14 * (np.arange(len(q)) - (len(q) - 1) / 2), q, "o", ms=4, color=t["ink"], zorder=3)
        for i, v in enumerate(vals):
            ax.annotate(fmt.format(v), (i, max([v] + dots.get(i, []))), xytext=(0, 5), textcoords="offset points",
                        ha="center", va="bottom", fontsize=8.6, color=t["ink"], fontweight="bold")
        if gate is not None:
            ax.axhline(gate * sc, color=t["ink2"], lw=1, ls=":")
        ax.set_xticks(range(4))
        ax.set_xticklabels(NAMES)
        ax.set_ylim(0, 1.12 * max(vals + dots[2] + dots[3]))
        panel_title(ax, t, title)
    ax = axes[4]
    frame(ax, t, "x")
    names = ["KBC-Full"] + [a for a in Cr.ABLATIONS if f"{a}/seed0" in ab]
    vals = [get(ab[f"{a}/seed0"], "agreement") for a in names]
    y = np.arange(len(names))[::-1]
    ax.barh(y, vals, color=[C_KBC] + [t["ink2"]] * (len(names) - 1), height=0.62)
    for yi, v, n in zip(y, vals, names):
        ax.text(v, yi, f"  {v:.3f}" + ("" if n == names[0] else f" ({v - vals[0]:+.3f})"), va="center", fontsize=8.6,
                color=t["ink"], fontweight="bold")
    ax.set_yticks(y)
    ax.set_yticklabels([n.replace("KBC-", "") for n in names])
    ax.set_xlim(0, max(vals) * 1.38)
    ax.set_xlabel("distance agreement (seed 0)")
    panel_title(ax, t, "Ablations")
    footnote(fig, t, "Dots: single seeds. Dotted lines: gates. Data: results/bench_ab.json, results/bmh_ab.json, "
                     "results/kbc_ab.json.")
    fig.savefig(FIG / f"kbc_accuracy_contacts_ablations_{mode}.png", dpi=DPI)
    if mode == "light": fig.savefig(FIG / f"kbc_accuracy_contacts_ablations_{mode}.pdf")
    plt.close(fig)


def fig_condensation(t, mode):
    inv, (_, full) = load("kbc_invariants.json"), kbc_full()
    bsn = load("bmh_invariants.json")["3b_contact_snr"]["mean"]
    fk, fb, f1 = load("kbc_falsifier.json")["KBC-Full"], load("bmh_falsifier.json")["BMH-Full"], load("falsifier.json")
    fig, axes = plt.subplots(1, 3, figsize=(14.2, 5.2), gridspec_kw=dict(width_ratios=[1.1, 1, 1.5]))
    fig.subplots_adjust(left=0.05, right=0.98, top=0.78, bottom=0.18, wspace=0.28)
    prec = float(np.mean([r["condensate"]["precision"] for r in full]))
    rec = float(np.mean([r["condensate"]["contact_pair_recall"] for r in full]))
    fl = f1["floors"]["smacof_dist"]
    heading(fig, t, "Sample modes, dynamic pair condensation and the 10D rank-12 falsifier",
            f"Dynamic edge precision {prec:.2f} at contact-pair recall {rec:.2f}. Falsifier distance error: KBC "
            f"{fk['test']['dist']:.3f}, SMACOF {fl:.3f} (ratio {fk['test']['dist'] / fl:.2f}).")
    ax = axes[0]
    frame(ax, t, "y")
    snr = inv["3_sample_modes"]["snr"]
    rk = sorted(snr, key=int)
    x = np.arange(len(rk))
    for off, key, c in ((-0.19, "cosine", OKABE["sky"]), (0.19, "covariance", C_KBC)):
        v = [snr[r][key] for r in rk]
        ax.bar(x + off, v, 0.36, color=c)
        for xi, q in zip(x + off, v):
            ax.text(xi, q, f"{q:.1f}", ha="center", va="bottom", fontsize=8, color=t["ink"])
    ax.axhline(Cr.SNR_KEEP_MIN * inv["3_sample_modes"]["raw_segment_snr"], color=t["ink2"], lw=1, ls=":")
    ax.set_xticks(x)
    ax.set_xticklabels(rk)
    ax.set_ylim(0, 1.28 * max(q for r in snr.values() for q in r.values()))
    ax.set_xlabel("sample modes kept")
    legend(ax, t, [line(OKABE["sky"], "cosine score", marker=""), line(C_KBC, "covariance score", marker=""),
                   line(t["ink2"], f"gate: {Cr.SNR_KEEP_MIN:.0%} of raw", ":", "")], loc="upper left")
    panel_title(ax, t, "Segment-pair SNR (validation)")
    ax = axes[1]
    frame(ax, t, "y")
    groups = [("GMT v1\nk = 6", bsn["prec_v1_k6"], bsn["rec_v1_k6"], C_V1), ("BMH\nk = 6", bsn["prec_bmh"], bsn["rec_bmh"], C_BMH),
              ("KBC\ncondensed", prec, rec, C_KBC)]
    for i, (_, p_, r_, c) in enumerate(groups):
        ax.bar(i - 0.19, p_, 0.36, color=c)
        ax.bar(i + 0.19, r_, 0.36, color=c, alpha=0.45)
        ax.text(i - 0.19, p_, f"{p_:.2f}", ha="center", va="bottom", fontsize=8.4, color=t["ink"], fontweight="bold")
        ax.text(i + 0.19, r_, f"{r_:.2f}", ha="center", va="bottom", fontsize=8.4, color=t["ink"])
    ax.set_xticks(range(3))
    ax.set_xticklabels([g[0] for g in groups])
    ax.set_ylim(0, 1.3)
    ax.text(0.02, 0.98, "solid: edge precision\npale: contact-pair recall", transform=ax.transAxes, va="top",
            fontsize=8.2, color=t["ink2"])
    panel_title(ax, t, "Long-range edges")
    ax = axes[2]
    frame(ax, t, "y")
    st = fk["stages"]
    xs = np.arange(len(st["labels"]))
    hs = [ax.plot(xs, st["rel_dist"], "-o", color=C_KBC, lw=2, ms=4, label=f"KBC ({fk['test']['dist']:.3f})")[0]]
    for v, lab, c, ls in ((f1["Dense"]["test"]["dist"], "Dense after MDS", C_DENSE, "--"),
                          (f1["GMT-Full"]["test"]["dist"], "GMT v1", C_V1, "--"), (fb["test"]["dist"], "BMH", C_BMH, "--"),
                          (Cr.NEAR_FLOOR_RATIO * fl, f"gate {Cr.NEAR_FLOOR_RATIO} × SMACOF", t["ink2"], ":"),
                          (fl, "SMACOF best 3D fit", t["ink2"], "--")):
        hs.append(ax.axhline(v, color=c, lw=1.3, ls=ls, label=f"{lab} ({v:.3f})"))
    top = max(st["rel_dist"] + [f1["Dense"]["test"]["dist"]])
    ax.set_ylim(0, 1.45 * top)
    ax.set_xticks(xs)
    ax.set_xticklabels(st["labels"], fontsize=8.4)
    ax.set_xlabel("solver stage (numbers: Guttman steps)")
    legend(ax, t, hs, loc="upper right", ncol=2)
    panel_title(ax, t, "10D falsifier: relative distance error")
    footnote(fig, t, "SNR: results/kbc_invariants.json. Edge quality: KBC on the test split, v1 and BMH on the validation "
                     "split (results/bmh_invariants.json). Falsifier: results/*falsifier.json.")
    fig.savefig(FIG / f"kbc_condensation_and_falsifier_{mode}.png", dpi=DPI)
    if mode == "light": fig.savefig(FIG / f"kbc_condensation_and_falsifier_{mode}.pdf")
    plt.close(fig)


def main():
    FIG.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        style(t)
        fig_scaling(t, mode)
        fig_accuracy(t, mode)
        fig_condensation(t, mode)
    print("figures written")


if __name__ == "__main__":
    main()
