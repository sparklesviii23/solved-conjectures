# (c) 2026 Vlad-Andrei Pomirleanu
"""Render four quantitative plates with shared scales, measured extents and vector text."""

import numpy as np
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
from panels import Figure, COLORS, NAMES, fmt, duration
from plans import LINEAGE, SIGMA, METHODS, PUBLIC, ABLATIONS, ORDERS
from outcomes import series, LABELS
from sigma.ribbon import decompose, genus_with_incidence
from evidence import require

FILE = "sigma_measurements.json"
SLUGS = ("sigma_scaling", "sigma_unified", "sigma_public", "sigma_geometry")
THEMES = ("dark", "light")
KEY = COLORS[SIGMA]


def general(d):
    return f"Apple M4 Pro    ·    {d['criteria']['precision']}    ·    MLX {d['execution']['mlx']}"


def scaling(d, theme, folder):
    end = max(ORDERS)
    r = d["grid"][SIGMA][str(end)]
    title = f"At {end:,} vertices, Σ-Net takes {duration(r['ms'])} per forward pass and {r['step_peak_bytes'] / 1.0e9:.2f} GB per optimizer step"
    sub = f"{general(d)}    ·    Graph A    ·    Seed 0    ·    {d['criteria']['checks_per_point']} timed repetitions per Σ-Net point after warmup"
    note = "Curves stop at the last measured point. The GMT-v1 and BMH archives contain forward passes only. Memory uses decimal GB."
    p = Figure(
        SLUGS[0],
        theme,
        folder,
        title,
        sub,
        [FILE, "lineage.json", "criteria.json"],
        note,
        size=(18.0, 12.5),
    )
    for k, (metric, head) in enumerate(
        (
            ("ms", "A    Forward time"),
            ("step_ms", "B    Full optimizer time"),
            ("peak_bytes", "C    Forward peak memory"),
            ("step_peak_bytes", "D    Full optimizer peak memory"),
        )
    ):
        ax = p.axis([0.077 + 0.477 * (k % 2), 0.565 - 0.421 * (k // 2), 0.309, 0.284], head)
        p.lines(ax, d["grid"], metric, end)
        p.title(
            ax.get_position().x0 + 0.155,
            ax.get_position().y0 - 0.035,
            "Vertices",
            9,
            color=p.muted,
            ha="center",
        )
    p.save()


def unified(d, theme, folder):
    ranks = d["rankings"]
    a = ranks["A"]["rmsd"][SIGMA]
    h = ranks["D"]["dist"][SIGMA]
    n = len(LINEAGE)
    title = (
        "Σ-Net has the lowest mean RMSD on A and the lowest distance error on D"
        if a["rank"] == h["rank"] == 1
        else f"Σ-Net ranks {a['rank']} of {n} on A RMSD and {h['rank']} of {n} on D distance error"
    )
    parts = d["splits"]["parts"]
    ca, cd = (parts[k]["test"]["count"] for k in ("A", "D"))
    b = d["criteria"]["budgets"]
    sub = f"{general(d)}    ·    A   {ca} graphs at {b['A']} s per seed    ·    D   {cd} graphs at {b['D']} s per seed    ·    Dots show individual seeds"
    note = "Three seeds per model, except for one seed each on D for GMT-v1 and BMH. Dashes mark the targets in A–C and the rank bound in D."
    p = Figure(
        SLUGS[1],
        theme,
        folder,
        title,
        sub,
        [FILE, "lineage.json", "design.json"],
        note,
        size=(19.0, 12.0),
    )
    gates = d["criteria"]["gates"]
    floor = d["groups"]["M4_D"][SIGMA]["0"]["floor"]
    items = (
        ("A", "rmsd", "A    Benchmark A   /   Orthogonal RMSD   ↓", gates["rmsd"]),
        ("A", "agreement", "B    Benchmark A   /   Local agreement   ↑", gates["agreement"]),
        ("D", "dist", "C    Falsifier D   /   Relative distance error   ↓", gates["distance"]),
        ("D", "sq", "D    Falsifier D   /   Relative squared-distance error   ↓", floor),
    )
    for k, (task, metric, head, threshold) in enumerate(items):
        group = d["groups"]["M4_" + task]
        rows = [(m, series(group, m, metric), m) for m in LINEAGE]
        ax = p.axis([0.067 + 0.482 * (k % 2), 0.562 - 0.421 * (k // 2), 0.424, 0.284], head)
        p.bars(ax, rows, nd=4 if metric == "dist" else 3, rule=threshold)
    p.save()


def proportion(x):
    if x is None:
        return "—"
    if x == 0:
        return "0%"
    if x < 0.0001:
        return "<0.01%"
    return fmt(x * 100, 2) + "%"


def contact_block(p, x, w, task, rows):
    p.title(x, 0.308, LABELS.get(task, task) + "   /   Contacts below 8 Å", 10.9, True)
    fields = (
        ("Model", 0.0),
        ("Hits", 0.346),
        ("Uniform", 0.54),
        ("Precision", 0.775),
        ("Recall", 0.999),
    )
    for key, dx in fields:
        p.title(x + dx * w, 0.273, key, 8.8, True, color=p.muted, ha="right" if dx else "left")
    for j, m in enumerate(METHODS):
        r = rows[m]
        texts = [
            NAMES[m],
            f"{r['hits']:,}",
            fmt(r["uniform_hits"], 2),
            proportion(r["precision"]),
            proportion(r["recall"]),
        ]
        top = 0.239 - j * 0.0333
        p.fig.add_artist(
            Line2D(
                [x, x + w],
                [top + 0.009, top + 0.009],
                color=p.grid,
                lw=0.7,
                transform=p.fig.transFigure,
            )
        )
        for (_, dx), value in zip(fields, texts, strict=True):
            p.title(
                x + dx * w,
                top,
                value,
                9.3,
                m == SIGMA,
                color=COLORS[m] if not dx else p.ink,
                ha="right" if dx else "left",
            )


def public(d, theme, folder):
    calls = d["contacts"]["R1"][SIGMA]
    u = d["contacts"]["R1_grouped"][SIGMA]
    title = f"Σ-Net recovers {calls['hits']:,} of {calls['pairs']:,} R1 contacts across seeds and {u['hits']:,} of {u['pairs']:,} after grouping"
    counts = [d["splits"]["parts"][t]["test"]["count"] for t in PUBLIC]
    sub = f"{general(d)}    ·    3 seeds at {d['criteria']['budgets']['R1']} s each    ·    R1   {counts[0]} entries    ·    R1-Scratch   {counts[1]} entries    ·    R2   {counts[2]:,} entries"
    note = "Counts pool entries and seeds. Uniform gives expected hits at the same call counts. The index gap is at least 12. On R2 this index rule is a diagnostic."
    p = Figure(
        SLUGS[2],
        theme,
        folder,
        title,
        sub,
        [FILE, "public.json", "scratch.json"],
        note,
        size=(18.0, 14.0),
    )
    for j, task in enumerate(PUBLIC):
        x = 0.067 + j * 0.319
        group = d["groups"]["M4_" + task]
        for k, (metric, head, nd) in enumerate(
            (
                ("rmsd", "SO(3) RMSD, Å", 2),
                ("bond", "Bond MAE, Å", 3),
                ("reflected", "Reflection frequency", 1),
            )
        ):
            tag = chr(65 + 3 * k + j)
            ax = p.axis(
                [x, 0.744 - 0.185 * k, 0.261, 0.115],
                f"{tag}    {LABELS.get(task, task)}   /   {head}",
            )
            values = [
                (m, [(100 if k == 2 else 1) * v for v in series(group, m, metric)], m)
                for m in METHODS
            ]
            p.bars(ax, values, nd=nd, percent=k == 2, labels=NAMES)
        contact_block(p, x, 0.261, task, d["contacts"][task])
    p.save()


def outline(p):
    # This six-ribbon diagram fixes the branch and both endpoint incidences.
    n = 60
    mate = np.full(n, -1, np.int32)
    edges = [(1, 58), (2, 57), (9, 22), (10, 21), (32, 47), (33, 46)]
    for i, j in edges:
        mate[i] = j
        mate[j] = i
    g = decompose(mate)
    links = [(5, 29), (14, 39)]
    require(g.genus == 0 and [genus_with_incidence(mate, *pair) for pair in links] == [0, 1])
    require(g.face[5] == g.face[29] and g.branch[g.face[5]] and g.arc[5] != g.arc[29])
    require(g.parent[g.face[14]] == g.parent[g.face[39]])
    p.title(0.063, 0.887, "A    One boundary split and one handle attachment", 11.3, True)
    ax = p.fig.add_axes([0.055, 0.660, 0.175, 0.208], facecolor=p.bg)
    ax.set_aspect("equal")
    ax.axis("off")
    t = np.pi * 0.5 - 2 * np.pi * np.arange(n) / n
    xy = np.stack((np.cos(t), np.sin(t)), axis=1)
    ax.set_xlim(-1.12, 1.12)
    ax.set_ylim(-1.1, 1.1)
    ax.add_patch(Polygon(xy, closed=True, facecolor=p.grid, edgecolor=p.muted, lw=1.1))
    for a, b in zip(edges[::2], edges[1::2]):
        ax.add_patch(
            Polygon(
                xy[[a[0], a[1], b[1], b[0]]],
                closed=True,
                facecolor=p.spine,
                edgecolor=p.muted,
                lw=1.0,
            )
        )
    dots = [COLORS["Omega-Net"] if g.face[k] == g.face[5] else p.muted for k in range(n)]
    ax.scatter(*xy.T, s=8, c=dots, zorder=3)
    for (a, b), c, style in zip(links, (KEY, COLORS["Pairmixer"]), ("-", "--"), strict=True):
        ax.plot(
            *xy[[a, b]].T, color=c, lw=2.4, ls=style, marker="o", mec=p.bg, ms=6, mew=1.2, zorder=5
        )
    for k, (label, detail, col) in enumerate(
        (
            ("Planar ribbon", "6 rungs   ·   7 boundary cycles", p.ink),
            ("Intra-face chord", "Two arcs on one face   ·   genus 0", KEY),
            ("Sibling-loop chord", "Two distinct faces   ·   genus 1", COLORS["Pairmixer"]),
        )
    ):
        p.title(0.247, 0.845 - 0.065 * k, label, 10.6, True, col)
        p.title(0.247, 0.823 - 0.065 * k, detail, 9.4, color=p.muted)


def geometry(d, theme, folder):
    phase = d["phase"]
    a = phase["enrichment"]
    s = phase["summary"]
    h = phase["local"]["metal"]["hinge"][0]
    title = f"The face rule gives {a['val']['core']['ratio']:.2f}× uniform hits on R1 validation. The synthetic hinge closes to {h['final']:.2f} Å."
    sub = f"{general(d)}    ·    R1   {a['train']['n']} training and {a['val']['n']} validation entries    ·    Fixed weights per seed    ·    {s['comparisons']} backend pairs across checkpoints and inputs"
    note = "A shows two separate additions to the same diagram. B uses zero fitted weights. C and D show seed dots. F gives the maximum across outputs, gradients and backend pairs."
    p = Figure(
        SLUGS[3],
        theme,
        folder,
        title,
        sub,
        ["enrichment.json", "qualification.json", FILE],
        note,
        size=(18.0, 14.6),
    )
    outline(p)
    ax = p.axis([0.553, 0.674, 0.412, 0.184], "B    R1 proposal hits relative to the uniform count")
    rows = []
    for label, key in (
        ("Core", "core"),
        ("Sibling", "sibling"),
        ("Groove", "groove"),
        ("Top 3", "disjoint"),
    ):
        for part, col, short in [("train", "BMH-Net", "Train"), ("val", SIGMA, "Val")]:
            rows.append((label + "\n" + short, [a[part][key]["ratio"]], col))
    p.bars(ax, rows, nd=2, rule=1, showdots=False, labels={})
    labels = ["Full", "Raw pairs", "No faces", "Sheet 0", "No screw"]
    for j, t in enumerate(("R1", "Scratch")):
        ax = p.axis(
            [0.068 + j * 0.485, 0.401, 0.412, 0.175],
            ("C" if j == 0 else "D")
            + "    "
            + LABELS.get(t, t)
            + " validation   /   Hits per seed",
        )
        rows = [
            (
                label,
                [s["pairs_table"]["hits"] for s in d["ablations"][t][mode]["seeds"].values()],
                SIGMA if mode == "full" else "BMH-Net",
            )
            for label, mode in zip(labels, ABLATIONS, strict=True)
        ]
        p.bars(ax, rows, nd=1, labels={})
    ax = p.axis([0.068, 0.132, 0.412, 0.174], "E    Synthetic hinge   /   Energy above the minimum")
    rows = [
        (f"Sheet {j}", [e - min(h["energy"])], SIGMA if j == h["index"] else "BMH-Net")
        for j, e in enumerate(h["energy"])
    ]
    p.bars(ax, rows, nd=2, showdots=False, labels={})
    ax = p.axis([0.553, 0.132, 0.412, 0.174], "F    Maximum relative error   /   Millionths")
    rows = []
    for r in d["parity_rows"]:
        tag = "I" if r["mode"] == "initial" else "F"
        split = "V" if r["split"] == "val" else "C"
        rows.append(
            (
                tag + "·" + split + "\n" + str(r["n"]),
                [1.0e6 * max(r["output"], r["gradient"])],
                "BMH-Net" if tag == "I" else SIGMA,
            )
        )
    p.bars(
        ax,
        rows,
        nd=1,
        showdots=False,
        rule=1.0e6 * d["criteria"]["gates"]["phase_relative"],
        labels={},
    )
    p.title(
        0.553,
        0.094,
        "I   Initial      F   Fitted      V   Validation      C   Challenge      Dashed line   Acceptance limit",
        8.7,
        color=p.muted,
    )
    p.save()


def render(d, folder):
    require(not d.get("preview"), "Publication requires final records")
    for make in (scaling, unified, public, geometry):
        for theme in THEMES:
            make(d, theme, folder)
