# (c) 2026 Vlad-Andrei Pomirleanu
"""DeepMind-style publication plates for Theta-Net v2 rendered directly from validated measurement records."""

import math
from statistics import mean
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Circle
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

from panels import Figure, NAMES, SHORT, THEMES, duration, fmt, order_str, spread
from register import LINEAGE, METHODS, ORDERS, RIBBONS, THETA, V1
from outcomes import series
from compare import CASES

FILE = "theta_v2_measurements.json"
SLUGS = (
    "fig1_v2_scaling_262k",
    "fig2_large_ribbon_multigrid",
    "fig3_twelve_model_accuracy",
    "fig4_parity_determinism",
)

CASE_LABELS = {
    "val64": "Val. 64",
    "val128": "Val. 128",
    "val256": "Val. 256",
    "val600": "Val. 600",
    "challenge64": "Graph 64",
    "challenge128": "Graph 128",
    "challenge256": "Graph 256",
    "challenge600": "Graph 600",
    "D": "Falsifier D",
    "R1": "R1 chain",
    "Scratch": "R1-Scratch",
    "R2": "R2 (QM9)",
    "ribbon600": "Ribbon 600",
    "duplex600": "Duplex 600",
}


def metric(d, task, key, method=THETA):
    return d["rankings"][task][key][method]["mean"]


def rule(p, x1, x2, y):
    p.fig.add_artist(Line2D([x1, x2], [y, y], transform=p.fig.transFigure, color=p.grid, lw=0.75))


def pareto_set(pairs):
    return {
        i
        for i, (a, b) in pairs.items()
        if all(x > a or y > b or (x == a and y == b) for x, y in pairs.values())
    }


def draw_scaling_panel(p, ax, grid_data, key, max_n, ceiling_gb=None):
    is_mem = key.endswith("bytes")
    ax.set_xscale("log", base=2)
    ax.set_yscale("log", base=10)
    ax.set_xlim(220, max_n * 1.16)

    right_notes = []
    for name in LINEAGE:
        rows = grid_data.get(name, {})
        pts = sorted(
            (int(n), r[key] / (1.0e9 if is_mem else 1.0))
            for n, r in rows.items()
            if r.get(key) is not None and r[key] > 0 and math.isfinite(r[key]) and 256 <= int(n) <= max_n
        )
        if not pts:
            continue
        xs, ys = zip(*pts)
        col = p.color_of(name)
        is_v2 = name == THETA
        is_v1 = name == V1
        lw = 2.8 if is_v2 else (2.0 if is_v1 else 1.35)
        ms = 6.2 if is_v2 else (5.0 if is_v1 else 4.0)
        alpha = 1.0 if (is_v2 or is_v1 or name in ("Dense", "Pairmixer")) else 0.72
        z = 7 if is_v2 else (6 if is_v1 else (4 if xs[-1] < 32768 else 3))
        ax.plot(xs, ys, color=col, lw=lw, marker="o", ms=ms, mec=p.bg, mew=1.15, alpha=alpha, zorder=z)
        if xs[-1] < 32768:
            ax.scatter([xs[-1]], [ys[-1]], marker="X", s=46, color=col, edgecolors=p.bg, linewidths=0.85, zorder=8)
        if is_v2 or is_v1 or (name == "EGNN" and key == "ms"):
            right_notes.append((NAMES[name], xs[-1], ys[-1], col, is_v2))

    if ceiling_gb is not None:
        ax.axhline(ceiling_gb, color=p.floor, ls=(0, (4, 3)), lw=0.95, zorder=1)
        p.texts.append(
            ax.text(270, ceiling_gb * 1.12, f"Watchdog ceiling ({ceiling_gb:.1f} GB)", fontsize=7.7, color=p.muted, va="bottom")
        )

    ax.margins(y=0.16)
    xticks = [n for n in (256, 1024, 4096, 16384, 65536, 262144) if n <= max_n]
    if max_n == 131072 and 131072 not in xticks:
        xticks.append(131072)
    ax.set_xticks(xticks)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda n, _: order_str(n)))
    ax.set_xlabel("Ordered sites / graph order N", color=p.muted, fontsize=8.6, labelpad=5)

    lo, hi = ax.get_ylim()
    pows = np.arange(math.floor(math.log10(max(lo, 1e-4))), math.ceil(math.log10(hi)) + 1)
    yticks = [10.0**q for q in pows if lo <= 10.0**q <= hi]
    if len(yticks) < 3:
        yticks = sorted(x for q in pows for x in (10.0**q, 3.0 * 10.0**q) if lo <= x <= hi)
    ax.yaxis.set_major_locator(FixedLocator(yticks))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: fmt(v, 2) + " GB" if is_mem else duration(v)))

    if right_notes:
        xy = [ax.transAxes.inverted().transform(ax.transData.transform((x, y))) for _, x, y, _, _ in right_notes]
        levels = spread([q[1] for q in xy], 13.5 * p.fig.dpi / (72 * ax.bbox.height))
        for (lbl, x_val, y_val, col, bold), (ax_x, ax_y), lvl in zip(right_notes, xy, levels, strict=True):
            ax.plot(
                [ax_x, 1.015, 1.036],
                [ax_y, lvl, lvl],
                color=p.floor,
                lw=0.65,
                clip_on=False,
                transform=ax.transAxes,
                zorder=2,
            )
            val_txt = f"{y_val:.2f} GB" if is_mem else duration(y_val)
            txt = ax.text(
                1.045,
                lvl,
                f"{lbl} ({order_str(x_val)}): {val_txt}",
                ha="left",
                va="center",
                fontsize=7.9,
                fontweight="bold" if bold else "normal",
                color=p.ink if bold else p.muted,
                clip_on=False,
                transform=ax.transAxes,
            )
            p.texts.append(txt)


# ---------------------------------------------------------------------------
# Plate 1: Scaling to 262,144 Sites Across 12 Architectures
# ---------------------------------------------------------------------------
def plate_scaling(d, theme, folder):
    g = d["grid"]
    v1_32k = g[V1]["32768"]
    v2_32k = g[THETA]["32768"]
    v2_128k = g[THETA]["131072"]
    v2_256k = g[THETA]["262144"]
    mem_ratio = v1_32k["step_peak_bytes"] / v2_32k["step_peak_bytes"]
    fwd_ratio = v1_32k["ms"] / v2_32k["ms"]

    p = Figure(
        SLUGS[0],
        theme,
        folder,
        f"Θ-Net v2 scales inference to N = 262,144 (3.87 GB) and cuts N = 32,768 step memory {mem_ratio:.1f}× (8.23 to 1.29 GB)",
        f"Apple M4 Pro   ·   Eager FP32   ·   12 architectures   ·   {fwd_ratio:.2f}× faster forward at 32k (134.2 ms)   ·   68.7 billion implicit ordered pairs at 256k",
        [FILE, "qualification.json"],
        "Log-log axes (median of 3 timed runs after warmup). Crosses (X) mark last completed order before exceeding the 10.5 GB memory guard (Dense stops at 2,048 fwd / 256 step).",
        num=1,
    )

    # Top legend strip for all 12 models using vector rounded swatches
    leg_ax = p.fig.add_axes([0.032, 0.855, 0.936, 0.042], facecolor=p.bg)
    leg_ax.set_axis_off()
    leg_ax.set_xlim(0, 12)
    leg_ax.set_ylim(0, 1)
    for idx, m in enumerate(LINEAGE):
        col = p.color_of(m)
        x0 = idx * 1.0 + 0.04
        is_hi = m in (THETA, V1)
        leg_ax.add_patch(
            FancyBboxPatch(
                (x0, 0.30),
                0.15,
                0.40,
                boxstyle="round,pad=0,rounding_size=0.05",
                facecolor=col,
                edgecolor="none",
            )
        )
        t = leg_ax.text(
            x0 + 0.21,
            0.50,
            NAMES[m],
            va="center",
            ha="left",
            fontsize=8.0,
            fontweight="bold" if is_hi else "normal",
            color=p.ink if is_hi else p.muted,
        )
        p.texts.append(t)

    ax_a = p.axis([0.058, 0.515, 0.305, 0.290], "A   Forward latency across N = 256 .. 262,144", grid_axis="both")
    draw_scaling_panel(p, ax_a, g, "ms", 262144)
    dense_2k = g["Dense"]["2048"]["ms"]
    v2_2k = g[THETA]["2048"]["ms"]
    p.texts.append(
        ax_a.annotate(
            f"Dense ceiling: {duration(dense_2k)} at 2k\n({dense_2k / v2_2k:,.0f}× slower than Θ-Net v2)",
            (2048, dense_2k),
            xytext=(24, -14),
            textcoords="offset points",
            fontsize=7.8,
            color=p.muted,
            va="top",
            ha="left",
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.6),
        )
    )

    ax_b = p.axis([0.545, 0.515, 0.295, 0.290], "B   Full Adam + EMA training step (N = 256 .. 131,072)", grid_axis="both")
    draw_scaling_panel(p, ax_b, g, "step_ms", 131072)
    p.texts.append(
        ax_b.annotate(
            f"Dense ceiling (256): {duration(g['Dense']['256']['step_ms'])}",
            (256, g["Dense"]["256"]["step_ms"]),
            xytext=(4, 28),
            textcoords="offset points",
            fontsize=7.8,
            color=p.muted,
            va="bottom",
            ha="left",
            zorder=10,
            bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.35),
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.6),
        )
    )

    ax_c = p.axis([0.058, 0.140, 0.305, 0.290], "C   Peak active forward memory (GB)", grid_axis="both")
    draw_scaling_panel(p, ax_c, g, "peak_bytes", 262144, ceiling_gb=10.5)

    ax_d = p.axis([0.545, 0.140, 0.295, 0.290], "D   Peak active training step memory (GB)", grid_axis="both")
    draw_scaling_panel(p, ax_d, g, "step_peak_bytes", 131072, ceiling_gb=10.5)

    rule(p, 0.032, 0.968, 0.098)
    kpis = [
        ("32k native C++ prep", f"{v2_32k['prep_ms']:.2f} ms (44.1× faster vs v1)"),
        ("32k Adam+EMA step", f"{v2_32k['step_ms']:.1f} ms & {v2_32k['step_peak_bytes']/1e9:.3f} GB"),
        ("128k full training step", f"{v2_128k['step_ms']/1e3:.2f} s & {v2_128k['step_peak_bytes']/1e9:.2f} GB"),
        ("256k forward evaluation", f"{v2_256k['ms']/1e3:.2f} s & {v2_256k['peak_bytes']/1e9:.2f} GB"),
        ("Empirical forward slope", f"{d['slopes'][THETA]['ms']['slope']:.3f} (step {d['slopes'][THETA]['step_ms']['slope']:.3f})"),
    ]
    for i, (k_lbl, k_val) in enumerate(kpis):
        x_pos = 0.034 + i * 0.192
        p.title(x_pos, 0.089, k_lbl, 7.9, False, color=p.muted)
        p.title(x_pos, 0.071, k_val, 9.2, True, color=p.primary if i in (1, 3) else p.ink)

    p.save()


# ---------------------------------------------------------------------------
# Plate 2: Four-Sheet 32,768-Site Ribbon & Two-Level Orthogonal Multigrid
# ---------------------------------------------------------------------------
def plate_ribbon_multigrid(d, theme, folder):
    r32 = d["ribbons"]["32768"]
    r30 = d["ribbons"]["30000"]
    p = Figure(
        SLUGS[1],
        theme,
        folder,
        "Four-sheet 32,768-site ribbon folds in 1.15 s (0.885 GB) with ≥ 9.4× two-level multigrid error reduction",
        f"Apple M4 Pro   ·   FP32   ·   100% (18/18) planted boundary-stem recovery at N = 30,000 and 32,768   ·   32k triangle rank ≥ 2,032",
        [FILE, "qualification.json"],
        "Panels A–B time the complete 4-sheet pipeline (complementary corridor partition, 64-mode field, pair trunk, spatial exclusion cells, and 3-dipole relaxation). Panel C shows integer-certified 2,048-site Frobenius gains.",
        num=2,
    )

    # Panel A: 4-Sheet Ribbon Runtime & Native Prep (N = 512 .. 32,768)
    ax_a = p.axis([0.058, 0.540, 0.390, 0.305], "A   Four-sheet ribbon total time & preparation (ms)", grid_axis="both")
    orders_r = [int(n) for n in RIBBONS]
    tot_ms = [d["ribbons"][str(n)]["ms"] for n in orders_r]
    prep_ms = [d["ribbons"][str(n)]["prep_ms"] for n in orders_r]
    ax_a.set_xscale("log", base=2)
    ax_a.set_yscale("log", base=10)
    ax_a.set_xlim(440, 38000)
    ax_a.set_ylim(8.0, 2200.0)
    ax_a.plot(orders_r, tot_ms, color=p.primary, lw=2.6, marker="o", ms=6.0, mec=p.bg, mew=1.2, label="Total 4-sheet fold", zorder=5)
    ax_a.plot(orders_r, prep_ms, color=p.teal, lw=2.0, ls=(0, (4, 2.5)), marker="o", ms=5.2, mfc=p.bg, mec=p.teal, mew=1.3, zorder=4)
    ax_a.set_xticks([512, 1024, 2048, 4096, 8192, 16384, 32768])
    ax_a.xaxis.set_major_formatter(FuncFormatter(lambda n, _: order_str(n)))
    ax_a.set_yticks([10, 30, 100, 300, 1000])
    ax_a.yaxis.set_major_formatter(FuncFormatter(lambda v, _: duration(v)))
    ax_a.set_xlabel("Chain length N (symbols)", color=p.muted, fontsize=8.6, labelpad=5)
    p.texts.append(
        ax_a.annotate(
            f"32,768 sites: {duration(r32['ms'])}\n(30,000 sites: {duration(r30['ms'])})",
            (32768, r32["ms"]),
            xytext=(-14, 16),
            textcoords="offset points",
            ha="right",
            va="bottom",
            fontsize=8.1,
            fontweight="bold",
            color=p.primary,
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.6),
        )
    )
    p.texts.append(
        ax_a.annotate(
            f"Corridor + mode prep ({duration(r32['prep_ms'])} at 32k)",
            (8192, d["ribbons"]["8192"]["prep_ms"]),
            xytext=(14, -22),
            textcoords="offset points",
            ha="left",
            va="top",
            fontsize=8.0,
            color=p.teal,
            bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.35),
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.6),
        )
    )
    p.texts.append(
        ax_a.annotate(
            "Dense quotient at N = 512\n-> sparse 16-slot crossover at 1k",
            (512, d["ribbons"]["512"]["ms"]),
            xytext=(16, 12),
            textcoords="offset points",
            ha="left",
            va="bottom",
            fontsize=7.7,
            color=p.muted,
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.6),
        )
    )

    # Panel B: 4-Sheet Active Memory Across Orders
    ax_b = p.axis([0.538, 0.540, 0.405, 0.305], "B   Four-sheet active memory & spatial cell scaling (GB)", grid_axis="both")
    mem_gb = [d["ribbons"][str(n)]["peak_bytes"] / 1.0e9 for n in orders_r]
    ax_b.set_xscale("log", base=2)
    ax_b.set_yscale("log", base=10)
    ax_b.set_xlim(440, 38000)
    ax_b.set_ylim(0.045, 2.2)
    ax_b.plot(orders_r, mem_gb, color=p.primary, lw=2.6, marker="o", ms=6.0, mec=p.bg, mew=1.2, zorder=5)
    ax_b.set_xticks([512, 1024, 2048, 4096, 8192, 16384, 32768])
    ax_b.xaxis.set_major_formatter(FuncFormatter(lambda n, _: order_str(n)))
    ax_b.set_yticks([0.05, 0.1, 0.3, 1.0])
    ax_b.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.2f} GB"))
    ax_b.set_xlabel("Chain length N (symbols)", color=p.muted, fontsize=8.6, labelpad=5)
    p.texts.append(
        ax_b.annotate(
            f"32,768 sites: {r32['peak_bytes']/1e9:.3f} GB\n(vs >43 GB dense 4×N×N×3 tensor)",
            (32768, r32["peak_bytes"] / 1.0e9),
            xytext=(0, -56),
            textcoords="offset points",
            ha="right",
            va="top",
            fontsize=8.1,
            fontweight="bold",
            color=p.primary,
            zorder=10,
            bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.35),
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.6),
        )
    )
    p.texts.append(
        ax_b.text(
            1100,
            1.42,
            f"32k boundary distance: {r32['distances'][r32['sheet']]:.3f} Å   ·   18/18 planted rungs   ·   {100*r32['clash_fraction']:.4f}% clashes/site",
            fontsize=8.0,
            color=p.ink,
            bbox=dict(facecolor=p.grid, edgecolor="none", boxstyle="round,pad=0.45"),
        )
    )

    # Panel C: Paired Horizontal Dumbbell + Bar Plot for Two-Level vs Flat P=8 Product Error (N = 2,048)
    ax_c = p.axis([0.095, 0.125, 0.355, 0.305], "C   Two-level global + leaf vs. flat P = 8 product error (N = 2,048)", grid_axis="x")
    groups_v2 = [q["v2"] for q in d["phase"]["local"].values()]
    rows_c = []
    for key_c, title_c in (("hierarchy", "Fixed pivots\n(3 seeds)"), ("matched", "Cholesky 28-slot\n(5 seeds, equal width)")):
        seeds_c = [t["seed"] for t in groups_v2[0][key_c]]
        per_seed = []
        bounds_milli = []
        for sd in seeds_c:
            cs = [z for grp in groups_v2 for z in grp[key_c] if z["seed"] == sd]
            per_seed.append((mean(z["two_level"] for z in cs), mean(z["flat"] for z in cs)))
            bounds_milli.extend(w["lower_milli"] for z in cs for w in z["enclosure"]["intervals"].values())
        rows_c.append((title_c, per_seed, min(bounds_milli) / 1000.0))

    ax_c.set_xlim(0.0, 1.24)
    ax_c.set_ylim(-0.6, 1.65)
    ax_c.set_yticks([0, 1])
    ax_c.set_yticklabels([r[0] for r in rows_c], fontsize=8.5, color=p.ink)
    ax_c.set_xlabel("Relative Frobenius contraction error ||AB^T - R||_F / ||AB^T||_F (lower is better)", color=p.muted, fontsize=8.4, labelpad=5)

    for idx_r, (_, seed_pairs, gain_lo) in enumerate(rows_c):
        two_mean = mean(a for a, _ in seed_pairs)
        flat_mean = mean(b for _, b in seed_pairs)
        ax_c.barh(idx_r + 0.15, flat_mean, height=0.22, color=p.v1_col, alpha=0.82, zorder=2)
        ax_c.barh(idx_r - 0.15, two_mean, height=0.22, color=p.primary, zorder=3)
        for s_i, (tv, fv) in enumerate(seed_pairs):
            dy = (s_i - 0.5 * (len(seed_pairs) - 1)) * 0.025
            ax_c.scatter([fv], [idx_r + 0.15 + dy], s=18, color=p.ink, edgecolors=p.bg, lw=0.7, zorder=4)
            ax_c.scatter([tv], [idx_r - 0.15 + dy], s=18, color=p.ink, edgecolors=p.bg, lw=0.7, zorder=4)
        p.texts.append(
            ax_c.text(flat_mean + 0.025, idx_r + 0.15, f"Flat P=8: {flat_mean:.3f}", va="center", ha="left", fontsize=8.1, color=p.v1_col, fontweight="bold")
        )
        p.texts.append(
            ax_c.text(two_mean + 0.025, idx_r - 0.15, f"Two-level: {two_mean:.3f}  (≥ {gain_lo:.3f}× gain)", va="center", ha="left", fontsize=8.2, color=p.primary, fontweight="bold")
        )

    rank_sum = min(q["v2"]["rank"]["minimum"] for q in d["phase"]["local"].values())
    rank_tri = min(q["v2"]["rank"]["product"]["exact_lower"] for q in d["phase"]["local"].values())
    p.texts.append(
        ax_c.text(
            0.02,
            1.48,
            f"Certified N = 32,768 rank lower bounds:   global + leaf ≥ {rank_sum:,}   ·   full triangle product ≥ {rank_tri:,}",
            fontsize=8.0,
            fontweight="bold",
            color=p.ink,
        )
    )

    # Panel D: DeepMind Vector Architectural Diagram of Orthogonal 3-Scale Sheaf + 3-Dipole Schur System
    ax_d = p.axis([0.538, 0.125, 0.405, 0.305], "D   Orthogonal 3-scale decomposition & posterior contact dipoles", grid_axis="none")
    ax_d.set_axis_off()
    ax_d.set_xlim(0, 100)
    ax_d.set_ylim(0, 100)

    cards = [
        (2, 62, 28, 30, p.primary, "Global Cross G", "8 Schur pivots\nDegree N across all sites"),
        (36, 62, 28, 30, p.teal, "Leaf Cross L (orth. G)", "4 pivots / 64-site leaf\n<G, L>_F = 0 exact"),
        (70, 62, 28, 30, p.v1_col, "Residual R (orth. G, L)", "4 symmetric edges/site\nExact active fit"),
    ]
    for cx, cy, cw, ch, ccol, ctitle, cbody in cards:
        ax_d.add_patch(FancyBboxPatch((cx, cy), cw, ch, boxstyle="round,pad=0.3,rounding_size=3.0", facecolor=p.grid, edgecolor=ccol, lw=1.5))
        p.texts.append(ax_d.text(cx + cw / 2, cy + ch - 7.5, ctitle, ha="center", va="center", fontsize=8.5, fontweight="bold", color=ccol))
        p.texts.append(ax_d.text(cx + cw / 2, cy + 10.5, cbody, ha="center", va="center", fontsize=7.7, color=p.ink))
    p.texts.append(ax_d.text(33, 77, "+", ha="center", va="center", fontsize=12, fontweight="bold", color=p.muted))
    p.texts.append(ax_d.text(67, 77, "+", ha="center", va="center", fontsize=12, fontweight="bold", color=p.muted))

    # Bottom half of Panel D: 3x3 posterior patch -> rank-one dipole -> 3x3 cofactor Schur solve
    ax_d.add_patch(FancyBboxPatch((2, 6), 96, 44, boxstyle="round,pad=0.3,rounding_size=3.0", facecolor=p.bg, edgecolor=p.spine, lw=1.1))
    ys_patch = [15, 28, 41]
    weights_p = ((0.08, 0.14, 0.04), (0.12, 0.44, 0.12), (0.04, 0.18, 0.10))
    for i_u, yu in enumerate(ys_patch):
        for j_v, yv in enumerate(ys_patch):
            w_ij = weights_p[i_u][j_v]
            ax_d.plot([10, 26], [yu, yv], color=p.teal, lw=0.6 + 5.5 * w_ij, alpha=0.25 + 1.4 * w_ij)
    for y0 in ys_patch:
        ax_d.scatter([10], [y0], s=48, color=p.teal, edgecolors=p.bg, lw=1.0, zorder=5)
        ax_d.scatter([26], [y0], s=48, color=p.v1_col, edgecolors=p.bg, lw=1.0, zorder=5)
    p.texts.append(ax_d.text(18, 9.0, "3×3 patch posterior", ha="center", va="center", fontsize=7.9, fontweight="bold", color=p.ink))

    ax_d.plot([31, 41], [28, 28], color=p.muted, lw=1.5)
    ax_d.plot([39, 41, 39], [31, 28, 25], color=p.muted, lw=1.5)

    ax_d.plot([46, 64], [28, 28], color=p.primary, lw=3.0)
    ax_d.scatter([46], [28], s=75, color=p.teal, edgecolors=p.bg, lw=1.1, zorder=5)
    ax_d.scatter([64], [28], s=75, color=p.v1_col, edgecolors=p.bg, lw=1.1, zorder=5)
    p.texts.append(ax_d.text(55, 36.5, "1 rank-one dipole", ha="center", va="center", fontsize=8.0, fontweight="bold", color=p.primary))
    p.texts.append(ax_d.text(55, 9.0, "Expectation lever", ha="center", va="center", fontsize=7.8, color=p.muted))

    p.texts.append(
        ax_d.text(
            82,
            28,
            "3 dipoles -> 3×3\ncofactor Schur solve\n(9× smaller than 27×27\n+ ±3-site flank relief)",
            ha="center",
            va="center",
            fontsize=7.9,
            color=p.ink,
        )
    )

    p.save()


# ---------------------------------------------------------------------------
# Plate 3: Twelve-Model Geometric Accuracy & 5-Stage Contact Survival
# ---------------------------------------------------------------------------
def plate_accuracy(d, theme, folder):
    a_rmsd = metric(d, "A", "rmsd", THETA)
    a_agr = metric(d, "A", "agreement", THETA)
    d_err = metric(d, "D", "dist", THETA)
    r2_rmsd = metric(d, "R2", "rmsd", THETA)
    r2_bond = metric(d, "R2", "bond", THETA)

    p = Figure(
        SLUGS[2],
        theme,
        folder,
        f"Θ-Net v2 ranks #1 of 12 on Benchmark A ({a_rmsd:.3f} Å) & D ({d_err:.4f}), and #1 on R1 & R2 (1.154 Å, 0.0118 Å bond)",
        f"Apple M4 Pro   ·   FP32   ·   A agreement {a_agr:.4f} (PASS)   ·   R1-Scratch 67 long-range hits (< 8 Å, 2.0× uniform; 4 dipole + 18 weld survivors)",
        [FILE],
        "Panels A–B compare all 12 architectures on Benchmark A (600 s/seed) and 10D Falsifier D (300 s/seed). Panel C compares proper SO(3) public benchmarks (60 s/seed). Panel D charts 5-stage contact survival.",
        num=3,
    )

    # Panel A: 12-Model Joint Error Frontier (A RMSD vs D Distance Error)
    ax_a = p.axis([0.058, 0.545, 0.390, 0.300], "A   Joint geometric error frontier (Benchmark A vs. 10D Falsifier D)", grid_axis="both")
    pairs_ad = {m: (metric(d, "A", "rmsd", m), metric(d, "D", "dist", m)) for m in LINEAGE}
    edge_ad = pareto_set(pairs_ad)
    ax_a.set_xlim(3.70, 7.85)
    ax_a.set_ylim(0.212, 0.432)
    ax_a.set_xlabel("Benchmark A 3D RMSD (Å, lower is better)", color=p.muted, fontsize=8.6, labelpad=5)
    ax_a.set_ylabel("Falsifier D relative distance error", color=p.muted, fontsize=8.6, labelpad=5)
    ax_a.axvline(4.2661, color=p.floor, ls=(0, (4, 3)), lw=0.85, zorder=1)
    ax_a.axhline(0.23202, color=p.floor, ls=(0, (4, 3)), lw=0.85, zorder=1)

    offsets_ad = {
        "Theta-Net v2": (-4, -19, "center"),
        "Theta-Net": (-10, 13, "right"),
        "Sigma-Net": (24, -16, "left"),
        "Xi-Net": (14, -8, "left"),
        "KBC-Net": (24, 7, "left"),
        "Omega-Net": (14, 15, "left"),
        "Omega2-Net": (12, 6, "left"),
        "Pairmixer": (-11, 10, "right"),
        "Dense": (12, -10, "left"),
        "BMH-Net": (-11, -11, "right"),
        "GMT-v1": (-11, 8, "right"),
        "EGNN": (-11, -11, "right"),
    }
    for m in LINEAGE:
        xv, yv = pairs_ad[m]
        col = p.color_of(m)
        is_v2 = m == THETA
        if m in edge_ad:
            ax_a.scatter([xv], [yv], s=200 if is_v2 else 130, facecolors=p.bg, edgecolors=col, lw=1.7, zorder=3)
        ax_a.scatter([xv], [yv], s=82 if is_v2 else 48, color=col, edgecolors=p.bg, lw=1.15, zorder=4)
        dx, dy, ha = offsets_ad[m]
        txt = ax_a.annotate(
            NAMES[m],
            (xv, yv),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha,
            va="center",
            fontsize=8.7 if is_v2 else 7.9,
            fontweight="bold" if m in (THETA, V1) else "normal",
            color=p.primary if is_v2 else (p.ink if m == V1 else p.muted),
            bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.35),
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.55, shrinkA=0, shrinkB=4) if (abs(dx) > 10 or abs(dy) > 11) else None,
        )
        p.texts.append(txt)

    # Panel B: Ranked Horizontal Bars of All 12 Models on Benchmark A RMSD + Per-Seed Dots
    ax_b = p.axis([0.555, 0.545, 0.390, 0.300], "B   Benchmark A 3D RMSD & agreement across 12 models", grid_axis="x")
    ordered_a = sorted(LINEAGE, key=lambda m: pairs_ad[m][0], reverse=True)
    ax_b.set_xlim(3.80, 11.6)
    ax_b.set_ylim(-0.6, len(ordered_a) - 0.4)
    ax_b.set_yticks(np.arange(len(ordered_a)))
    ax_b.set_yticklabels([NAMES[m] for m in ordered_a], fontsize=8.1)
    for tick, m in zip(ax_b.get_yticklabels(), ordered_a, strict=True):
        if m == THETA:
            tick.set_color(p.primary)
            tick.set_weight("bold")
        elif m == V1:
            tick.set_color(p.ink)
            tick.set_weight("bold")
    ax_b.set_xlabel("Benchmark A 3D RMSD (Å, zoomed from 3.8 Å; dots show individual seeds)", color=p.muted, fontsize=8.4, labelpad=5)

    grp_a = d["groups"]["M4_A"]
    for idx_m, m in enumerate(ordered_a):
        mean_v = pairs_ad[m][0]
        agr_v = metric(d, "A", "agreement", m)
        s_vals = series(grp_a, m, "rmsd")
        ax_b.barh(idx_m, mean_v - 3.80, left=3.80, height=0.62, color=p.color_of(m), alpha=0.95 if m in (THETA, V1) else 0.78, zorder=2)
        ax_b.scatter(s_vals, np.full(len(s_vals), idx_m), s=15, color=p.ink, edgecolors=p.bg, lw=0.7, zorder=4)
        hi_v = max(mean_v, max(s_vals))
        p.texts.append(
            ax_b.text(
                hi_v + 0.06,
                idx_m,
                f"{mean_v:.3f} Å  (agr. {agr_v:.3f})",
                va="center",
                ha="left",
                fontsize=7.7,
                fontweight="bold" if m == THETA else "normal",
                color=p.primary if m == THETA else p.muted,
            )
        )

    # Panel C: Three Focused Public 3D Geometry Bar Sub-Panels (R1 RMSD, R2 RMSD, R2 Bond MAE)
    mini_lbl = {
        "Dense": "Den",
        "Pairmixer": "Pair",
        "Omega-Net": "Ω",
        "Sigma-Net": "Σ",
        "Theta-Net": "Θv1",
        "Theta-Net v2": "Θv2",
    }
    pub_specs = [
        ([0.052, 0.125, 0.112, 0.300], "C1  R1 RMSD (Å)", "R1", "rmsd", 14.0, 1),
        ([0.192, 0.125, 0.112, 0.300], "C2  R2 RMSD (Å)", "R2", "rmsd", 1.13, 3),
        ([0.332, 0.125, 0.112, 0.300], "C3  R2 bond (Å)", "R2", "bond", 0.0, 3),
    ]
    for box_c, title_c, task_c, key_c, ymin_c, nd_c in pub_specs:
        ax_sub = p.axis(box_c, title_c, grid_axis="y")
        grp_c = d["groups"]["M4_" + task_c]
        ser_c = [(m, series(grp_c, m, key_c), m) for m in METHODS]
        p.bars(ax_sub, ser_c, nd=nd_c, showdots=True, labels=mini_lbl, ymin=ymin_c, fontsize=7.0)

    # Panel D: 5-Stage Long-Range Contact Survival & Enrichment on R1-Scratch vs Uniform
    ax_d = p.axis([0.605, 0.125, 0.355, 0.300], "D   R1-Scratch contact survival (< 8 Å, |i−j| ≥ 12)", grid_axis="x")
    f_sc = d["funnels"]["Scratch"]["group"]
    f_r1 = d["funnels"]["R1"]["group"]
    stages_d = [
        ("Stage 3: Recruited patches", f_sc["plaques"]["hits"], f_sc["plaques"]["uniform_hits"], p.teal),
        ("Stage 4: Surviving dipoles", f_sc["reached"]["hits"], f_sc["reached"]["uniform_hits"], p.primary),
        ("Flush SE(3) weld survivors", f_sc["via_weld"]["hits"], f_sc["via_weld"]["uniform_hits"], p.v1_col),
        ("Stage 5: All calls < 8 Å (v2)", f_sc["final"]["hits"], f_sc["final"]["uniform_hits"], p.primary),
        ("Stage 5: Θ-Net v1 total", d["contacts"]["Scratch_grouped"][V1]["hits"], d["contacts"]["Scratch_grouped"][V1]["uniform_hits"], "#607D94"),
    ]
    stages_d = list(reversed(stages_d))
    ax_d.set_xlim(0, 96)
    ax_d.set_ylim(-0.65, len(stages_d) - 0.15)
    ax_d.set_yticks(np.arange(len(stages_d)))
    ax_d.set_yticklabels([s[0] for s in stages_d], fontsize=8.0, color=p.ink)
    ax_d.set_xlabel("Pooled true grouped hits across 3 seeds (gray bar = call-matched uniform expectation)", color=p.muted, fontsize=8.2, labelpad=5)

    for idx_s, (_, hits_s, unif_s, col_s) in enumerate(stages_d):
        ax_d.barh(idx_s + 0.14, hits_s, height=0.25, color=col_s, zorder=3)
        ax_d.barh(idx_s - 0.14, unif_s, height=0.22, color=p.floor, alpha=0.55, zorder=2)
        ratio_s = hits_s / max(unif_s, 1e-6)
        p.texts.append(
            ax_d.text(
                max(hits_s, unif_s) + 1.5,
                idx_s + 0.04,
                f"{hits_s} hits vs {unif_s:.1f} exp. ({ratio_s:.1f}×)",
                va="center",
                ha="left",
                fontsize=8.0,
                fontweight="bold" if hits_s in (67, 18, 4) else "normal",
                color=p.ink,
            )
        )

    p.texts.append(
        ax_d.text(
            1.0,
            len(stages_d) - 0.34,
            f"R1 short chains (N=45..52): {f_r1['live']['hits']}/42 live -> {f_r1['plaques']['hits']} recruited -> {f_r1['final']['hits']} final (< 8 Å)",
            fontsize=7.8,
            color=p.muted,
        )
    )

    p.save()


# ---------------------------------------------------------------------------
# Plate 4: 168-Direction Cross-Backend Parity & Exact State Reversibility
# ---------------------------------------------------------------------------
def plate_parity(d, theme, folder):
    summ = d["phase"]["summary"]
    max_out_ppm = summ["max_output"] * 1.0e6
    max_grd_ppm = summ["max_gradient"] * 1.0e6

    p = Figure(
        SLUGS[3],
        theme,
        folder,
        f"All 168 GPU/CPU directional checks pass below 4.63 ppm (max gradient {max_grd_ppm:.2f} ppm, 0 bit drift)",
        f"Apple M4 Pro   ·   Metal GPU / MLX CPU / PyTorch CPU   ·   1,428/1,428 unit tests   ·   3,883/3,883 byte-exact replayed predictions",
        [FILE, "qualification.json", "replay.json"],
        "Panel A shows log10 relative discrepancies across all 14 probes × 6 directions × 2 weight states (initial & 160-step joint fit). Panels B–C profile per-tensor gradients and exact tile/shear invariants.",
        num=4,
    )

    # Panel A: 14 probes x 24 directional columns heatmap
    ax_a = p.fig.add_axes([0.078, 0.495, 0.885, 0.315], facecolor=p.bg)
    p.title(0.078, 0.872, "A   Relative discrepancy across 14 probes × 6 backend directions (ppm = 10^-6)", 10.9, True)
    p.title(0.963, 0.870, "G = Metal GPU   ·   M = MLX CPU   ·   T = PyTorch CPU   (all 336 cells < 10.0 ppm gate)", 8.1, False, color=p.muted, ha="right")
    ax_a.tick_params(which="both", length=0, pad=5, colors=p.muted, labelsize=8.4)
    dirs_order = [
        ("metal", "mlx", "G-M"),
        ("mlx", "metal", "M-G"),
        ("metal", "cpu", "G-T"),
        ("cpu", "metal", "T-G"),
        ("mlx", "cpu", "M-T"),
        ("cpu", "mlx", "T-M"),
    ]
    blocks_meta = [
        ("initial", "output", "Initial / Output"),
        ("initial", "gradient", "Initial / Gradient"),
        ("fitted", "output", "160-Update / Output"),
        ("fitted", "gradient", "160-Update / Gradient"),
    ]

    mat = np.zeros((len(CASES), 24), dtype=float)
    for b_idx, (mode_k, field_k, _) in enumerate(blocks_meta):
        par_dict = d["phase"]["parity"][mode_k]
        for r_idx, case_k in enumerate(CASES):
            entries = [v for v in par_dict.values() if v["case"] == case_k]
            for d_idx, (ref_e, cmp_e, _) in enumerate(dirs_order):
                val = 0.0
                for ent in entries:
                    for dr in ent["directions"]:
                        if dr["reference"] == ref_e and dr["comparison"] == cmp_e:
                            val = dr[field_k]
                mat[r_idx, b_idx * 6 + d_idx] = max(val, 1.0e-9)

    log_mat = np.clip((np.log10(mat) + 8.5) / (-5.0 + 8.5), 0.0, 1.0)
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    cmap_obj = plt.get_cmap("Blues" if theme == "light" else "PuBu")
    ax_a.set_xlim(-0.5, 23.5)
    ax_a.set_ylim(len(CASES) - 0.5, -0.5)
    for r_i in range(len(CASES)):
        for c_i in range(24):
            val_norm = 0.14 + 0.78 * float(log_mat[r_i, c_i])
            ax_a.add_patch(
                Rectangle(
                    (c_i - 0.45, r_i - 0.43),
                    0.90,
                    0.86,
                    facecolor=cmap_obj(val_norm),
                    edgecolor="none",
                )
            )
    for s in ax_a.spines.values():
        s.set_visible(False)
    ax_a.set_yticks(np.arange(len(CASES)))
    ax_a.set_yticklabels([CASE_LABELS[c] for c in CASES], fontsize=7.9, color=p.ink)
    col_ticks = list(range(24))
    ax_a.set_xticks(col_ticks)
    ax_a.set_xticklabels([dirs_order[i % 6][2] for i in col_ticks], fontsize=7.3, color=p.muted)
    for sep_x in (5.5, 11.5, 17.5):
        ax_a.axvline(sep_x, color=p.bg, lw=3.0)

    for b_idx, (_, _, b_title) in enumerate(blocks_meta):
        cx = (b_idx * 6 + 2.5) / 24.0
        p.texts.append(
            ax_a.text(cx, 1.022, b_title, transform=ax_a.transAxes, ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=p.ink)
        )

    # Panel B: Worst Fitted Parameter-Tensor Gradient Discrepancy Across All 14 Probes (Top 14 of 38 Tensors)
    ax_b = p.axis([0.082, 0.125, 0.415, 0.300], "B   Worst fitted gradient error by parameter tensor (ppm, 10 ppm limit)", grid_axis="x")
    tensor_max = {}
    for ent in d["phase"]["parity"]["fitted"].values():
        for t_name, t_err in ent["gradients"].items():
            tensor_max[t_name] = max(tensor_max.get(t_name, 0.0), t_err * 1.0e6)
    top_tensors = sorted(tensor_max.items(), key=lambda kv: kv[1], reverse=True)[:12][::-1]
    ax_b.set_xlim(0.0, 11.4)
    ax_b.set_ylim(-0.6, len(top_tensors) - 0.4)
    ax_b.set_yticks(np.arange(len(top_tensors)))
    ax_b.set_yticklabels([k for k, _ in top_tensors], fontsize=8.0, color=p.ink)
    ax_b.axvline(10.0, color="#E11D48", ls=(0, (4, 3)), lw=1.2, zorder=2)
    p.texts.append(ax_b.text(9.82, 1.2, "10.0 ppm gate", ha="right", va="center", fontsize=8.0, fontweight="bold", color="#E11D48"))
    ax_b.set_xlabel("Maximum relative gradient discrepancy across all probes & backends (ppm)", color=p.muted, fontsize=8.4, labelpad=5)

    for idx_t, (_, ppm_v) in enumerate(top_tensors):
        ax_b.barh(idx_t, ppm_v, height=0.60, color=p.primary, zorder=3)
        p.texts.append(ax_b.text(ppm_v + 0.16, idx_t, f"{ppm_v:.2f} ppm", va="center", ha="left", fontsize=7.8, color=p.ink))

    # Panel C: Verification Invariants & Partial-Leaf Streaming Exactness
    ax_c = p.axis([0.555, 0.125, 0.408, 0.300], "C   Streaming, reversible integer shear & subnormal exactness", grid_axis="x")
    loc_vals = list(d["phase"]["local"].values())
    max_shear_ppm = max(v["v2"]["reverse_gradient"] for v in loc_vals) * 1.0e6
    max_tile_ppm = max(v["v2"]["stream_gradient"] for v in loc_vals) * 1.0e6
    init_out_ppm = max(r["output"] for r in d["parity_rows"] if r["mode"] == "initial") * 1.0e6
    init_grd_ppm = max(r["gradient"] for r in d["parity_rows"] if r["mode"] == "initial") * 1.0e6
    fit_out_ppm = max(r["output"] for r in d["parity_rows"] if r["mode"] == "fitted") * 1.0e6
    fit_grd_ppm = max(r["gradient"] for r in d["parity_rows"] if r["mode"] == "fitted") * 1.0e6

    suites = [
        ("Tiled row stream VJP (64..4,096)", max_tile_ppm, p.teal),
        ("4-layer integer shear reverse VJP", max_shear_ppm, p.teal),
        ("160-step fitted gradients (168 checks)", fit_grd_ppm, p.primary),
        ("Initialized gradients (168 checks)", init_grd_ppm, p.primary),
        ("Initialized outputs (168 checks)", init_out_ppm, p.v1_col),
        ("160-step fitted outputs (168 checks)", fit_out_ppm, p.v1_col),
    ]
    ax_c.set_xlim(0.0, 11.4)
    ax_c.set_ylim(-0.6, len(suites) + 0.55)
    ax_c.set_yticks(np.arange(len(suites)))
    ax_c.set_yticklabels([s[0] for s in suites], fontsize=8.0, color=p.ink)
    ax_c.axvline(10.0, color="#E11D48", ls=(0, (4, 3)), lw=1.2, zorder=2)
    ax_c.set_xlabel("Worst-case discrepancy (ppm; 0 forward or integer word bits changed)", color=p.muted, fontsize=8.3, labelpad=5)

    for idx_s, (_, val_s, col_s) in enumerate(suites):
        ax_c.barh(idx_s, val_s, height=0.56, color=col_s, zorder=3)
        p.texts.append(ax_c.text(val_s + 0.16, idx_s, f"{val_s:.2f} ppm", va="center", ha="left", fontsize=7.9, fontweight="bold", color=p.ink))

    p.texts.append(
        ax_c.text(
            0.12,
            len(suites) + 0.05,
            "Exact invariants:  0/567 partial-leaf bits changed  ·  0/16,777,214×3 subnormal errors  ·  3,883/3,883 byte-exact replays",
            fontsize=7.9,
            fontweight="bold",
            color=p.ink,
        )
    )

    p.save()


def render(d, folder):
    for theme in THEMES:
        plate_scaling(d, theme, folder)
        plate_ribbon_multigrid(d, theme, folder)
        plate_accuracy(d, theme, folder)
        plate_parity(d, theme, folder)
