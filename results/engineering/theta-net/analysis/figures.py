# (c) 2026 Vlad-Andrei Pomirleanu
"""DeepMind-style publication plates rendered directly from validated measurement records."""

import math
import numpy as np
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FixedLocator, FuncFormatter, MaxNLocator, NullLocator
from panels import Figure, COLORS, NAMES, SHORT, THEMES, fmt, duration, spread
from register import LINEAGE, METHODS, THETA, PUBLIC, ORDERS, ABLATIONS
from outcomes import LABELS, series
from evidence import require

FILE = "theta_measurements.json"
SLUGS = (
    "fig1_lineage_pareto",
    "fig2_teichmuller_contacts",
    "fig3_public_geometry",
    "fig4_scaling_parity",
)
BLUE = COLORS[THETA]
AMBER = COLORS["GMT-v1"]
TEAL = COLORS["EGNN"]
MAGENTA = COLORS["Dense"]
ORANGE = COLORS["Pairmixer"]


def metric(d, task, key, method=THETA):
    return d["rankings"][task][key][method]["mean"]


def rule(p, x1, x2, y):
    p.fig.add_artist(Line2D([x1, x2], [y, y], transform=p.fig.transFigure, color=p.grid, lw=0.75))


def frontier(pairs):
    return {
        i
        for i, (a, b) in pairs.items()
        if all(x > a or y > b or (x == a and y == b) for x, y in pairs.values())
    }


def common_order(d):
    def row(method, n):
        return d["grid"][method].get(str(n), {})

    valid = {
        n: [m for m in LINEAGE if row(m, n).get("ms") and row(m, n).get("peak_bytes")]
        for n in ORDERS
    }
    at = max(ORDERS, key=lambda n: (len(valid[n]), n))
    return at, {m: (row(m, at)["ms"], row(m, at)["peak_bytes"] / 1.0e9) for m in valid[at]}


# ---------------------------------------------------------------------------
# Plate 1: 11-Generation Accuracy & Speed Pareto Frontier
# ---------------------------------------------------------------------------
def lineage(d, theme, folder):
    at, times = common_order(d)
    pairs = {m: (metric(d, "A", "rmsd", m), metric(d, "D", "dist", m)) for m in LINEAGE}
    rank_a = d["rankings"]["A"]["rmsd"][THETA]["rank"]
    rank_d = d["rankings"]["D"]["dist"][THETA]["rank"]
    dense_ms = times["Dense"][0]
    theta_ms = times[THETA][0]
    speedup = dense_ms / theta_ms

    p = Figure(
        SLUGS[0],
        theme,
        folder,
        f"Θ-Net ranks #{rank_a} on Benchmark A ({pairs[THETA][0]:.3f} Å) and #{rank_d} on Falsifier D ({pairs[THETA][1]:.4f})",
        f"Apple M4 Pro   ·   FP32   ·   {len(LINEAGE)} architectures   ·   3 seeds per method (1 on D for GMT-v1, BMH-Net)   ·   {speedup:,.0f}× faster than Dense at N = {at:,}",
        [FILE, "measurements.json", "lineage.json"],
        "Panels A–B plot continuous mean errors and median N = 2,048 forward latency; halos mark Pareto-nondominated models. Panels C–D rank all 11 architectures with per-seed dots.",
        size=(19.2, 12.6),
    )

    # Panel A: Physical Joint Error Frontier (A RMSD vs D Relative Distance Error)
    ax_a = p.axis([0.058, 0.562, 0.395, 0.295], "A   Joint geometric error frontier (A vs. D)", grid_axis="both")
    ax_a.set_xlim(4.08, 7.82)
    ax_a.set_ylim(0.214, 0.432)
    ax_a.set_xlabel("Benchmark A 3D RMSD (Å, lower is better)", color=p.muted, fontsize=8.9, labelpad=6)
    ax_a.set_ylabel("Falsifier D relative distance error", color=p.muted, fontsize=8.9, labelpad=6)
    ax_a.axhline(0.240, color=p.floor, ls=(0, (4, 3)), lw=0.95, zorder=1)
    ax_a.axvline(4.400, color=p.floor, ls=(0, (4, 3)), lw=0.95, zorder=1)

    edge_ad = frontier(pairs)
    offsets_a = {
        "Theta-Net": (0, -18, "center"),
        "Sigma-Net": (16, -15, "left"),
        "Xi-Net": (14, -4, "left"),
        "KBC-Net": (18, 9, "left"),
        "Omega-Net": (14, 15, "left"),
        "Omega2-Net": (11, 6, "left"),
        "Pairmixer": (-11, 8, "right"),
        "Dense": (11, -10, "left"),
        "BMH-Net": (-11, -12, "right"),
        "GMT-v1": (-11, 8, "right"),
        "EGNN": (-11, -11, "right"),
    }
    for m in LINEAGE:
        x, y = pairs[m]
        is_theta = m == THETA
        if m in edge_ad:
            ax_a.scatter([x], [y], s=190 if is_theta else 135, facecolors=p.bg, edgecolors=COLORS[m], lw=1.6, zorder=3)
        ax_a.scatter([x], [y], s=78 if is_theta else 52, color=COLORS[m], edgecolors=p.bg, lw=1.2, zorder=4)
        dx, dy, ha = offsets_a[m]
        txt = ax_a.annotate(
            NAMES[m],
            (x, y),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha,
            va="center",
            fontsize=8.3 if not is_theta else 9.0,
            fontweight="bold" if is_theta else "normal",
            color=p.ink if is_theta else p.muted,
            bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.45),
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.55, shrinkA=0, shrinkB=4) if (abs(dx) > 9 or abs(dy) > 12) else None,
        )
        p.texts.append(txt)
    p.texts.append(ax_a.text(7.74, 0.2435, "D gate 0.240", ha="right", va="bottom", fontsize=7.8, color=p.muted))
    p.texts.append(ax_a.text(4.44, 0.424, "A gate 4.40 Å", ha="left", va="top", fontsize=7.8, color=p.muted))

    # Panel B: Speed vs Accuracy Pareto Frontier at N = 2,048
    ax_b = p.axis([0.538, 0.562, 0.422, 0.295], f"B   Accuracy vs. forward latency at N = {at:,}", grid_axis="both")
    speed_pairs = {m: (times[m][0], pairs[m][0]) for m in LINEAGE if m in times}
    edge_sp = frontier(speed_pairs)
    ax_b.set_xscale("log", base=10)
    ax_b.set_xlim(18.0, 175000.0)
    ax_b.set_ylim(4.08, 7.82)
    ax_b.set_xticks([30, 100, 300, 1000, 10000, 100000])
    ax_b.xaxis.set_major_formatter(FuncFormatter(lambda v, _: duration(v)))
    ax_b.set_xlabel(f"Median forward latency at N = {at:,} (log scale)", color=p.muted, fontsize=8.9, labelpad=6)
    ax_b.set_ylabel("Benchmark A 3D RMSD (Å)", color=p.muted, fontsize=8.9, labelpad=6)

    env = sorted((speed_pairs[k] for k in edge_sp), key=lambda q: q[0])
    if env:
        sx = [env[0][0]] + [q[0] for q in env] + [140000.0]
        sy = [7.70] + [q[1] for q in env] + [env[-1][1]]
        ax_b.step(sx, sy, where="post", color=p.floor, lw=1.05, ls=(0, (4, 3)), zorder=1)

    offsets_b = {
        "EGNN": (14, 0, "left"),
        "Sigma-Net": (12, 12, "left"),
        "Theta-Net": (13, -10, "left"),
        "Xi-Net": (11, 8, "left"),
        "Omega2-Net": (11, 6, "left"),
        "BMH-Net": (11, -6, "left"),
        "Omega-Net": (12, 10, "left"),
        "GMT-v1": (11, 6, "left"),
        "KBC-Net": (12, 10, "left"),
        "Pairmixer": (-11, 10, "right"),
        "Dense": (-11, 10, "right"),
    }
    for m, (lx, ry) in speed_pairs.items():
        is_theta = m == THETA
        if m in edge_sp:
            ax_b.scatter([lx], [ry], s=190 if is_theta else 135, facecolors=p.bg, edgecolors=COLORS[m], lw=1.6, zorder=3)
        ax_b.scatter([lx], [ry], s=78 if is_theta else 52, color=COLORS[m], edgecolors=p.bg, lw=1.2, zorder=4)
        dx, dy, ha = offsets_b[m]
        txt = ax_b.annotate(
            f"{NAMES[m]} ({duration(lx)})" if m in (THETA, "Dense", "Pairmixer") else NAMES[m],
            (lx, ry),
            xytext=(dx, dy),
            textcoords="offset points",
            ha=ha,
            va="center",
            fontsize=8.2 if not is_theta else 8.8,
            fontweight="bold" if is_theta else "normal",
            color=p.ink if is_theta else p.muted,
            bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.45),
            arrowprops=dict(arrowstyle="-", color=p.floor, lw=0.55, shrinkA=0, shrinkB=4),
        )
        p.texts.append(txt)

    # Panel C: Ranked Horizontal Bars for Benchmark A RMSD
    ax_c = p.axis([0.095, 0.118, 0.358, 0.338], "C   Benchmark A 3D RMSD across 11 methods (Å)", grid_axis="x")
    order_a = sorted(LINEAGE, key=lambda m: pairs[m][0])
    y_pos = np.arange(len(order_a))[::-1]
    ax_c.set_ylim(-0.65, len(order_a) - 0.35)
    ax_c.set_xlim(0.0, 9.35)
    ax_c.set_yticks(y_pos, labels=[NAMES[m] for m in order_a], fontsize=8.5)
    for tick, m in zip(ax_c.get_yticklabels(), order_a, strict=True):
        if m == THETA:
            tick.set_color(p.ink)
            tick.set_weight("bold")
    ax_c.axvline(4.400, color=p.floor, ls=(0, (4, 3)), lw=0.95, zorder=1)
    g_a = d["groups"]["M4_A"]
    for yy, m in zip(y_pos, order_a, strict=True):
        val = pairs[m][0]
        agr = metric(d, "A", "agreement", m)
        p.add_hbar(ax_c, yy, val, COLORS[m], height=0.62)
        seeds = series(g_a, m, "rmsd")
        ax_c.scatter(seeds, np.full(len(seeds), yy), s=16, color=p.ink, edgecolor=p.bg, lw=0.75, alpha=0.82, zorder=4)
        hi_x = max(val, max(seeds))
        lbl = ax_c.text(
            hi_x + 0.14,
            yy,
            f"{val:.3f}  (agr {agr:.3f})",
            va="center",
            ha="left",
            fontsize=8.0,
            fontweight="bold" if m == THETA else "normal",
            color=p.ink if m == THETA else p.muted,
        )
        p.texts.append(lbl)

    # Panel D: Ranked Horizontal Bars for 10D Falsifier D
    ax_d = p.axis([0.575, 0.118, 0.385, 0.338], "D   10D Falsifier D relative distance error", grid_axis="x")
    order_d = sorted(LINEAGE, key=lambda m: pairs[m][1])
    y_pos_d = np.arange(len(order_d))[::-1]
    ax_d.set_ylim(-0.65, len(order_d) - 0.35)
    ax_d.set_xlim(0.0, 0.505)
    ax_d.set_yticks(y_pos_d, labels=[NAMES[m] for m in order_d], fontsize=8.5)
    for tick, m in zip(ax_d.get_yticklabels(), order_d, strict=True):
        if m == THETA:
            tick.set_color(p.ink)
            tick.set_weight("bold")
    ax_d.axvline(0.240, color=p.floor, ls=(0, (4, 3)), lw=0.95, zorder=1)
    g_d = d["groups"]["M4_D"]
    for yy, m in zip(y_pos_d, order_d, strict=True):
        val = pairs[m][1]
        sq = metric(d, "D", "sq", m)
        p.add_hbar(ax_d, yy, val, COLORS[m], height=0.62)
        seeds = series(g_d, m, "dist")
        ax_d.scatter(seeds, np.full(len(seeds), yy), s=16, color=p.ink, edgecolor=p.bg, lw=0.75, alpha=0.82, zorder=4)
        hi_x = max(val, max(seeds))
        lbl = ax_d.text(
            hi_x + 0.008,
            yy,
            f"{val:.5f}  (sq {sq:.3f})",
            va="center",
            ha="left",
            fontsize=8.0,
            fontweight="bold" if m == THETA else "normal",
            color=p.ink if m == THETA else p.muted,
        )
        p.texts.append(lbl)

    p.save()


# ---------------------------------------------------------------------------
# Plate 2: Teichmüller Contact Funnel, Screw Holonomy & Bootstrap Intervals
# ---------------------------------------------------------------------------
def schematic(p, box):
    p.title(box[0], box[1] + box[3] + 0.027, "B   Chiral 5′ screw offset & flush coaxial weld", 11.0, True)
    ax = p.fig.add_axes(box, facecolor=p.bg)
    ax.set_xlim(-1.6, 11.6)
    ax.set_ylim(-0.6, 9.8)
    ax.axis("off")

    def txt(x, y, s, col=None, size=8.6, bold=False, ha="center"):
        t = ax.text(
            x, y, s, ha=ha, va="center", color=col or p.muted, fontsize=size, fontweight="bold" if bold else "normal"
        )
        p.texts.append(t)

    # Top diagram: Antiparallel duplex center (15.15 A) vs 5' major-groove crossing (< 8.0 A)
    xs = np.arange(10)
    for y_row, left_end, right_end in ((8.35, "5′", "3′"), (6.35, "3′", "5′")):
        ax.plot([0, 9], [y_row, y_row], lw=1.5, color=p.spine, zorder=1)
        ax.scatter(xs, np.full_like(xs, y_row, dtype=float), s=44, facecolor=p.grid, edgecolor=p.spine, lw=1.0, zorder=2)
        txt(-0.78, y_row, left_end, p.muted, 8.4, True)
        txt(9.78, y_row, right_end, p.muted, 8.4, True)

    # Paired duplex rung at index (6, 6) -> 15.15 A
    ax.plot([6, 6], [6.35, 8.35], lw=2.0, color=AMBER, ls=(0, (4, 2.5)), zorder=3)
    ax.scatter([6, 6], [8.35, 6.35], s=82, color=AMBER, edgecolor=p.bg, lw=1.2, zorder=5)
    txt(7.95, 7.35, "Duplex rung\n15.15 Å (0% < 8 Å)", AMBER, 8.3, True)

    # Chiral 5' half-pitch shift (-1, -5) -> < 8.0 A major-groove crossing
    ax.plot([5, 1], [8.35, 6.35], lw=2.6, color=BLUE, zorder=4)
    ax.scatter([5, 1], [8.35, 6.35], s=90, color=BLUE, edgecolor=p.bg, lw=1.2, zorder=6)
    txt(4.8, 9.18, "−1 site (5′ turn)", BLUE, 8.4, True)
    txt(1.6, 5.52, "−5 sites (half helical pitch, < 8.0 Å)", BLUE, 8.4, True)

    # Bottom diagram: Flush coaxial cylinder weld across junction
    for start, end, col, stem_lbl in ((0, 4, TEAL, "Stem A (K = 0)"), (5, 9, BLUE, "Stem B (K = 0)")):
        u = np.linspace(start, end, 80)
        wave = 0.18 * np.sin((u - 4.5) * 0.85)
        pts = np.arange(start, end + 1)
        pwave = 0.18 * np.sin((pts - 4.5) * 0.85)
        for y_base in (1.35, 3.15):
            ax.plot(u, y_base + wave, lw=2.4, color=col, zorder=3)
            ax.scatter(pts, y_base + pwave, s=54, color=col, edgecolor=p.bg, lw=1.0, zorder=5)
        for k, pw in zip(pts, pwave, strict=True):
            ax.plot([k, k], [1.35 + pw, 3.15 + pw], lw=1.05, color=col, alpha=0.48, zorder=2)
        txt(0.5 * (start + end), 4.02, stem_lbl, col, 8.3, True)

    # Flush covalent step on top strand vs opposite-strand < 8.0 A coaxial contact on bottom strand
    w4 = 0.18 * math.sin(-0.5 * 0.85)
    w5 = 0.18 * math.sin(0.5 * 0.85)
    ax.plot([4, 5], [3.15 + w4, 3.15 + w5], lw=2.2, color=p.ink, zorder=4)
    ax.plot([4, 5], [1.35 + w4, 1.35 + w5], lw=2.6, color=AMBER, ls=(0, (3, 2)), zorder=4)
    txt(4.5, 4.68, "Flush 1-step covalent bridge (gap = 1)", p.ink, 8.2)
    txt(4.5, 0.22, "Opposite junction strands (|i − j| ≥ 12)   ·   5.90 Å < 8.0 Å (14.7% precision)", p.ink, 8.3, True)


def contacts(d, theme, folder):
    n_r1, n_sc = (d["uncertainty"][k]["inputs"] for k in ("R1", "Scratch"))
    sc_q = d["contacts"]["Scratch_grouped"][THETA]
    r1_q = d["contacts"]["R1_grouped"][THETA]
    weld_sc = d["funnels"]["Scratch"]["group"]["coaxial"]
    weld_enr = weld_sc["hits"] / max(weld_sc["uniform_hits"], 1e-9)

    p = Figure(
        SLUGS[1],
        theme,
        folder,
        f"Coaxial welds reach {weld_enr:.1f}× uniform enrichment; R1-Scratch recovers {sc_q['hits']} grouped contacts vs. {sc_q['uniform_hits']:.2f} expected",
        f"Apple M4 Pro   ·   FP32   ·   3 seeds   ·   4-symbol sequence input (< 8.0 Å, |i − j| ≥ 12)   ·   {n_r1} distinct R1 ({r1_q['hits']} final hits) and {n_sc} R1-Scratch inputs",
        [FILE, "criteria.json", "prior.json"],
        "Panel A plots grouped test enrichment by stage; Panel B illustrates the screw shift and coaxial weld; Panels C–E report test F1, 95% bootstrap excess hits, and validation ablations.",
        size=(19.4, 12.8),
    )

    # Panel A: Visual 6-row Stage Enrichment Funnel (R1-Scratch and R1)
    ax_f = p.axis([0.112, 0.558, 0.440, 0.300], "A   Multi-stage grouped contact enrichment funnel (Hits / Uniform)", grid_axis="x")
    stage_defs = [
        ("proposals", "1. All proposals"),
        ("live", "2. Live sheaf slots"),
        ("plaques", "3. Ising plaques"),
        ("coaxial", "Coaxial welds"),
        ("reached", "4. Imposed (< 8 Å)"),
        ("final", "5. Final 3D calls"),
    ]
    y_idx = np.arange(len(stage_defs))[::-1]
    ax_f.set_ylim(-0.65, len(stage_defs) - 0.35)
    ax_f.set_xscale("symlog", linthresh=1.0)
    ax_f.set_xlim(0.0, 175.0)
    ax_f.set_xticks([0, 1, 3, 10, 50])
    ax_f.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}×"))
    ax_f.set_yticks(y_idx, labels=[lbl for _, lbl in stage_defs], fontsize=8.6)
    ax_f.axvline(1.0, color=p.floor, ls=(0, (4, 3)), lw=1.0, zorder=1)
    ax_f.set_xlabel("Enrichment over call-matched uniform control (symlog scale)", color=p.muted, fontsize=8.8, labelpad=6)

    fun_sc = d["funnels"]["Scratch"]["group"]
    fun_r1 = d["funnels"]["R1"]["group"]
    for yy, (key, _) in zip(y_idx, stage_defs, strict=True):
        for dy, tab, col, tag in ((0.16, fun_sc[key], BLUE, "Scratch"), (-0.16, fun_r1[key], TEAL, "R1")):
            u_exp = tab["uniform_hits"]
            ratio = (tab["hits"] / u_exp) if u_exp > 0 else 0.0
            p.add_hbar(ax_f, yy + dy, max(ratio, 0.025 if tab["calls"] > 0 else 0.0), col, height=0.28)
            info = f"{tag}: {tab['hits']:,}/{tab['calls']:,}" + (f" ({ratio:.2f}×)" if ratio > 0 else " (0 hits)")
            t = ax_f.text(
                max(ratio, 0.04) * (1.13 if ratio >= 1.0 else 1.0) + (0.08 if ratio < 1.0 else 0.0),
                yy + dy,
                info,
                va="center",
                ha="left",
                fontsize=7.6,
                fontweight="bold" if (key in ("coaxial", "final") and tag == "Scratch") or (key == "plaques" and tag == "R1") else "normal",
                color=p.ink if ratio > 1.2 else p.muted,
            )
            p.texts.append(t)

    # Panel B: Architectural Vector Diagram
    schematic(p, [0.592, 0.552, 0.375, 0.306])

    # Panel C1 (Bottom-Left): R1-Scratch 5-Method Grouped Contact F1 (%)
    ax_c1 = p.axis([0.055, 0.118, 0.215, 0.310], "C   R1-Scratch grouped test F1 (%)")
    f1_rows = []
    unif_f1 = 100.0 * sc_q["uniform_f1"]
    for m in METHODS:
        val = 100.0 * d["contacts"]["Scratch_grouped"][m]["f1"]
        f1_rows.append((m, [val], m))
    p.bars(ax_c1, f1_rows, nd=2, rule=unif_f1, percent=True, showdots=False)

    # Panel C2 (Bottom-Mid): 95% Cluster-Bootstrap Excess Hits (Hits - Uniform) on R1-Scratch
    ax_c2 = p.axis([0.320, 0.118, 0.235, 0.310], "D   95% bootstrap excess hits (R1-Scratch)", grid_axis="x")
    y_m = np.arange(len(METHODS))[::-1]
    ax_c2.set_ylim(-0.6, len(METHODS) - 0.4)
    ax_c2.set_xlim(-42.0, 66.0)
    ax_c2.set_yticks(y_m, labels=[NAMES[m] for m in METHODS], fontsize=8.5)
    for tick, m in zip(ax_c2.get_yticklabels(), METHODS, strict=True):
        if m == THETA:
            tick.set_color(p.ink)
            tick.set_weight("bold")
    ax_c2.axvline(0.0, color=p.floor, ls=(0, (4, 3)), lw=1.05, zorder=1)
    ax_c2.set_xlabel("Grouped hits minus uniform expectation", color=p.muted, fontsize=8.7, labelpad=6)
    unc_sc = d["uncertainty"]["Scratch"]["methods"]
    for yy, m in zip(y_m, METHODS, strict=True):
        lo, hi, _ = unc_sc[m]["intervals"]["excess"]
        q_m = d["contacts"]["Scratch_grouped"][m]
        pt = q_m["hits"] - q_m["uniform_hits"]
        col = COLORS[m]
        ax_c2.plot([lo, hi], [yy, yy], color=col, lw=3.2, solid_capstyle="round", zorder=3)
        ax_c2.scatter([pt], [yy], s=58 if m == THETA else 44, color=col, edgecolor=p.bg, lw=1.2, zorder=5)
        lbl_x = hi + 1.8 if hi >= 0 else 1.8
        t = ax_c2.text(
            lbl_x,
            yy,
            f"[{lo:+.1f}, {hi:+.1f}]",
            va="center",
            ha="left",
            fontsize=7.9,
            fontweight="bold" if m == THETA else "normal",
            color=p.ink if m == THETA else p.muted,
        )
        p.texts.append(t)

    # Panel D (Bottom-Right): 6-Way Fixed-State Validation Ablations (Full Human Labels!)
    ax_ab = p.axis([0.648, 0.118, 0.318, 0.310], "E   Validation ablations (grouped F1 %)", grid_axis="x")
    ab_names = {
        "full": "Full Θ-Net",
        "no_weld": "No coaxial weld",
        "no_shift": "No screw shift",
        "old_modes": "Rank-4 DCT modes",
        "disjoint": "Disjoint triples",
        "sheet_zero": "Sheet 0 only",
    }
    y_ab = np.arange(len(ABLATIONS))[::-1]
    ax_ab.set_ylim(-0.65, len(ABLATIONS) - 0.35)
    ax_ab.set_xlim(0.0, 4.45)
    ax_ab.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}%"))
    ax_ab.set_yticks(y_ab, labels=[ab_names[k] for k in ABLATIONS], fontsize=8.3)
    for tick, k in zip(ax_ab.get_yticklabels(), ABLATIONS, strict=True):
        if k == "full":
            tick.set_color(p.ink)
            tick.set_weight("bold")
    ax_ab.set_xlabel("Pooled validation F1 (blue: R1-Scratch, teal: R1)", color=p.muted, fontsize=8.6, labelpad=6)
    for yy, k in zip(y_ab, ABLATIONS, strict=True):
        for dy, task, col in ((0.16, "Scratch", BLUE), (-0.16, "R1", TEAL)):
            v = d["ablations"][task][k]
            vals = [100.0 * a["distinct_table"]["f1"] for a in v["seeds"].values() if a["distinct_table"]["f1"] is not None]
            mean_v = float(np.mean(vals)) if vals else 0.0
            p.add_hbar(ax_ab, yy + dy, mean_v, col if k == "full" else ( "#4C7BB8" if task == "Scratch" else "#2E7D73" ), height=0.28)
            if vals:
                ax_ab.scatter(vals, np.full(len(vals), yy + dy), s=13, color=p.ink, edgecolor=p.bg, lw=0.65, alpha=0.8, zorder=4)
            hi_v = max([mean_v, *vals])
            t = ax_ab.text(
                hi_v + 0.08,
                yy + dy,
                f"{mean_v:.2f}%",
                va="center",
                ha="left",
                fontsize=7.6,
                fontweight="bold" if k == "full" else "normal",
                color=p.ink if k == "full" else p.muted,
            )
            p.texts.append(t)

    p.save()


# ---------------------------------------------------------------------------
# Plate 3: Symmetric Public 3D Geometry Benchmarks (R1, R1-Scratch, R2)
# ---------------------------------------------------------------------------
def public(d, theme, folder):
    ranks = [d["rankings"][task]["rmsd"][THETA]["rank"] for task in PUBLIC]
    count = [d["splits"]["parts"][task]["test"]["count"] for task in PUBLIC]
    r2_bond = metric(d, "R2", "bond", THETA)
    sc_rmsd = metric(d, "Scratch", "rmsd", THETA)
    sc_refl = 100.0 * metric(d, "Scratch", "reflected", THETA)

    p = Figure(
        SLUGS[2],
        theme,
        folder,
        f"Public 3D geometry: Θ-Net leads R1-Scratch ({sc_rmsd:.2f} Å, {sc_refl:.1f}% reflections) and reaches {r2_bond:.4f} Å R2 bond MAE",
        f"Apple M4 Pro   ·   FP32   ·   3 seeds per method   ·   60 s training budget per seed   ·   Proper SO(3) alignment ({count[0]} R1, {count[1]} R1-Scratch, {count[2]} R2 test entries)",
        [FILE, "public.json", "scratch.json"],
        "Bars show 3-seed means; dots show individual seeds. RMSD and R2 agreement axes use focused baselines to resolve close clusters; dashed 50% line marks random handedness.",
        size=(19.8, 13.4),
    )
    titles = ("Proper SO(3) RMSD (Å)", "Distance Agreement", "Bond Length MAE (Å)", "Mirror Reflections (%)")
    ymins = {
        ("R1", "rmsd"): 13.5,
        ("Scratch", "rmsd"): 17.5,
        ("R2", "rmsd"): 1.12,
        ("R2", "agreement"): 0.89,
    }
    digits = {
        ("R1", "rmsd"): 2,
        ("Scratch", "rmsd"): 2,
        ("R2", "rmsd"): 3,
        ("R1", "agreement"): 3,
        ("Scratch", "agreement"): 3,
        ("R2", "agreement"): 3,
        ("R1", "bond"): 3,
        ("Scratch", "bond"): 3,
        ("R2", "bond"): 4,
        ("R1", "reflected"): 1,
        ("Scratch", "reflected"): 1,
        ("R2", "reflected"): 1,
    }
    for i, task in enumerate(PUBLIC):
        g = d["groups"]["M4_" + task]
        for j, k in enumerate(("rmsd", "agreement", "bond", "reflected")):
            label = f"{LABELS.get(task, task)}   ·   {titles[j]}"
            ax = p.axis([0.052 + j * 0.242, 0.678 - i * 0.285, 0.194, 0.174], label)
            values = [
                (m, [v * (100.0 if j == 3 else 1.0) for v in series(g, m, k)], m) for m in METHODS
            ]
            p.bars(
                ax,
                values,
                nd=digits[(task, k)],
                rule=50.0 if j == 3 else None,
                percent=j == 3,
                ymin=ymins.get((task, k), 0.0),
            )
    p.save()


# ---------------------------------------------------------------------------
# Plate 4: Linear Scaling to N = 32,768 (Including Dense/Pairmixer Ceilings) & Parity
# ---------------------------------------------------------------------------
def parity_panel(p, d, box):
    keys = ("initial", "fitted")
    entries = []
    for mode in keys:
        for engines in (("metal", "mlx"), ("metal", "cpu"), ("mlx", "cpu")):
            group = [
                s for s in d["phase"]["parity"][mode].values() if set(s["engines"]) == set(engines)
            ]
            require(group)
            entries.append(
                [1.0e6 * max(g[x] for g in group) for x in ("max_output", "max_gradient")]
            )
    ax = p.axis(box, "D   Cross-backend discrepancy across 144 directions (ppm)")
    pos = np.array([0, 1.35, 2.7, 4.7, 6.05, 7.4])
    ax.set_ylim(0, 12.6)
    ax.set_xlim(-0.85, 8.25)
    ax.set_yticks([0, 2, 4, 6, 8, 10])
    ax.axhline(10.0, color=p.floor, lw=1.05, ls=(0, (4, 3)))
    ax.set_xticks(pos, labels=["M / L", "M / T", "L / T"] * 2, fontsize=8.4)
    ax.set_xlabel("Backend pair (16,777,214 subnormals: 0 bit errors)", color=p.muted, fontsize=8.7, labelpad=6)
    for x, pair in zip(pos, entries, strict=True):
        for delta, y, col in zip((-0.30, 0.30), pair, (TEAL, BLUE), strict=True):
            p.add_bar(ax, x + delta, y, col, width=0.52)
            t = ax.annotate(
                f"{y:.2f}",
                (x + delta, y),
                xytext=(0, 5 if y < 8.85 else 15),
                textcoords="offset points",
                va="bottom",
                ha="center",
                fontsize=7.9,
                bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.45),
                weight="bold",
                color=p.ink,
            )
            p.texts.append(t)
    for x, y, name in ((1.35, 11.65, "Initialized state"), (6.05, 11.65, "160-step fitted state")):
        p.texts.append(
            ax.text(x, y, name, va="center", ha="center", fontsize=9.1, color=p.muted, weight="bold")
        )
    x0 = box[0] + box[2] + 0.022
    for y_sw, col_sw, lbl_sw in ((0.402, TEAL, "Forward output"), (0.371, BLUE, "Param. gradient")):
        p.fig.add_artist(
            FancyBboxPatch(
                (x0, y_sw - 0.0055),
                0.0095,
                0.011,
                boxstyle="round,pad=0.0,rounding_size=0.002",
                transform=p.fig.transFigure,
                facecolor=col_sw,
                edgecolor="none",
            )
        )
        p.title(x0 + 0.014, y_sw, lbl_sw, 8.8, True, col_sw)
    p.title(x0, 0.322, "M   M4 Pro Metal", 8.5, False, p.muted)
    p.title(x0, 0.293, "L    MLX CPU", 8.5, False, p.muted)
    p.title(x0, 0.264, "T    PyTorch CPU", 8.5, False, p.muted)
    p.title(x0, 0.215, "Acceptance gate", 8.7, True, p.ink)
    p.title(x0, 0.186, "< 10.0 ppm (10⁻⁵)", 8.5, False, p.muted)


def scaling(d, theme, folder):
    n_max = max(ORDERS)
    t_max = d["grid"][THETA][str(n_max)]
    test = d["phase"]["summary"]
    upper = 1.0e6 * max(test["max_gradient"], test["max_output"])
    sl_fwd = d["slopes"][THETA]["ms"]["slope"]
    sl_stp = d["slopes"][THETA]["step_ms"]["slope"]

    p = Figure(
        SLUGS[3],
        theme,
        folder,
        f"Linear Θ(N) scaling to N = {n_max:,} ({duration(t_max['ms'])} forward, {duration(t_max['step_ms'])} update; slopes {sl_fwd:.3f} and {sl_stp:.3f})",
        f"Apple M4 Pro   ·   FP32   ·   Seed 0 (1 warmup, 3 timed samples)   ·   {test['directional']} GPU/CPU parity checks (max {upper:.2f} ppm)   ·   × marks 10.5 GB preflight ceiling",
        [FILE, "qualification.json", "criteria.json"],
        "Dense and Pairmixer terminate at N ≤ 2,048 (forward) and N ≤ 512 (update) under the 10.5 GB host guard. Optimizer steps include loss, reverse pass, clipping, Adam and EMA.",
        size=(19.6, 12.8),
    )

    # Panel A: Forward latency across ALL 11 methods (showing Dense 97.6s & Pairmixer 12.0s!)
    ax_fwd = p.axis([0.056, 0.562, 0.318, 0.298], "A   Median forward pass latency (256 to 32,768)")
    p.lines(ax_fwd, d["grid"], "ms", n_max)
    d2048 = d["grid"]["Dense"]["2048"]["ms"]
    p2048 = d["grid"]["Pairmixer"]["2048"]["ms"]
    p.texts.append(
        ax_fwd.annotate(
            f"Dense {duration(d2048)} (ceiling)",
            (2048, d2048),
            xytext=(-12, 8),
            textcoords="offset points",
            ha="right",
            va="bottom",
            fontsize=8.0,
            fontweight="bold",
            color=MAGENTA,
        )
    )
    p.texts.append(
        ax_fwd.annotate(
            f"Pairmixer {duration(p2048)} (ceiling)",
            (2048, p2048),
            xytext=(10, -2),
            textcoords="offset points",
            ha="left",
            va="center",
            fontsize=7.9,
            color=ORANGE,
        )
    )

    # Panel B: Full Adam + EMA update time across all methods with step measurements
    ax_stp = p.axis([0.548, 0.562, 0.312, 0.298], "B   Full supervised Adam + EMA step time")
    p.lines(ax_stp, d["grid"], "step_ms", n_max)
    step_caps = [
        ("Dense", "256", (7, -1), "left", "center", True),
        ("Pairmixer", "512", (8, 6), "left", "bottom", False),
        ("KBC-Net", "1024", (8, 4), "left", "bottom", False),
        ("Omega2-Net", "4096", (8, 4), "left", "bottom", False),
        ("Omega-Net", "512", (8, -2), "left", "center", False),
        ("EGNN", "8192", (8, -5), "left", "top", False),
    ]
    for m_cap, n_cap, xy_off, ha_c, va_c, is_b in step_caps:
        v_cap = d["grid"][m_cap][n_cap]["step_ms"]
        p.texts.append(
            ax_stp.annotate(
                f"{NAMES[m_cap]} {duration(v_cap)}",
                (int(n_cap), v_cap),
                xytext=xy_off,
                textcoords="offset points",
                ha=ha_c,
                va=va_c,
                fontsize=7.7,
                fontweight="bold" if is_b else "normal",
                color=COLORS[m_cap],
                bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.45),
            )
        )

    # Panel C: Peak device allocation (Optimizer step + Dense/Pairmixer/Theta forward reference!)
    ax_mem = p.axis([0.056, 0.132, 0.318, 0.298], "C   Peak device memory allocation (GB)")
    th_fwd = sorted(
        (int(n), r["peak_bytes"] / 1e9)
        for n, r in d["grid"][THETA].items()
        if r.get("peak_bytes")
    )
    dn_fwd = sorted(
        (int(n), r["peak_bytes"] / 1e9)
        for n, r in d["grid"]["Dense"].items()
        if r.get("peak_bytes")
    )
    p.lines(
        ax_mem,
        d["grid"],
        "step_peak_bytes",
        n_max,
        extra_series=[
            ("Θ-Net fwd", [x for x, _ in th_fwd], [y for _, y in th_fwd], BLUE, True),
        ],
    )
    ax_mem.plot(
        [x for x, _ in dn_fwd],
        [y for _, y in dn_fwd],
        color=MAGENTA,
        lw=1.9,
        ls=(0, (3, 2)),
        marker="o",
        ms=4.8,
        mec=p.bg,
        mew=1.1,
        zorder=5,
    )
    ax_mem.scatter([dn_fwd[-1][0]], [dn_fwd[-1][1]], marker="X", s=54, color=MAGENTA, edgecolors=p.bg, lw=0.9, zorder=7)
    p.texts.append(
        ax_mem.annotate(
            f"Dense fwd {dn_fwd[-1][1]:.2f} GB",
            dn_fwd[-1],
            xytext=(0, 7),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=7.8,
            fontweight="bold",
            color=MAGENTA,
            bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.4),
        )
    )
    for m_cap, n_cap, xy_off, ha_c, va_c in (
        ("KBC-Net", "1024", (-6, 7), "right", "bottom"),
        ("Omega2-Net", "4096", (-2, 8), "center", "bottom"),
        ("EGNN", "8192", (7, 2), "left", "center"),
    ):
        gb_c = d["grid"][m_cap][n_cap]["step_peak_bytes"] / 1e9
        p.texts.append(
            ax_mem.annotate(
                f"{NAMES[m_cap]} {gb_c:.2f} GB",
                (int(n_cap), gb_c),
                xytext=xy_off,
                textcoords="offset points",
                ha=ha_c,
                va=va_c,
                fontsize=7.6,
                color=COLORS[m_cap],
                bbox=dict(facecolor=p.bg, edgecolor="none", pad=0.4),
            )
        )

    # Panel D: Cross-backend parity in ppm
    parity_panel(p, d, [0.548, 0.132, 0.300, 0.298])
    p.save()


def render(d, folder):
    for method in (lineage, contacts, public, scaling):
        for theme in THEMES:
            method(d, theme, folder)
