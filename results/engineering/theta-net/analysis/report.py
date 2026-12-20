# (c) 2026 Vlad-Andrei Pomirleanu
"""Build the written release from the enrolled measurements."""

from statistics import mean
from register import LINEAGE, THETA, METHODS, PUBLIC, ORDERS, ABLATIONS
from inputs import AUTHOR, SETS
from outcomes import LABELS, VARIANTS, ENGINES
from funnel import STAGES
from evidence import require

VERIFY = ".cache/env/bin/python -B verify_release.py --replay"
FILES = "results/theta_measurements.json"
LOCK = "results/theta_code_lock/sha256_before_runs.txt"
NAME = lambda k: LABELS.get(k, k)
CHAINS = ("R1", "Scratch")
SCORES = ("rmsd", "agreement", "mae", "bond", "overlap", "reflected")


def table(head, rows):
    def row(values):
        items = [str(x) for x in values]
        require(len(items) == len(head), "Table width")
        return "| " + " | ".join(items) + " |"

    return "\n".join([row(head), row(["---"] * len(head)), *(row(r) for r in rows)])


def f(x, n=5):
    if x is None:
        return "—"
    if type(x) is int:
        return f"{x:,}"
    if x != 0 and abs(x) < 10 ** (-n):
        return f"{x:.4g}"
    return f"{x:,.{n}f}"


def significant(x):
    return f(x) if type(x) is int else f"{x:.10g}"


def pct(x):
    return "—" if x is None else f"{100 * x:.2f}%"


def bounds(ci):
    a, b, n = ci
    return f"[{f(a)}, {f(b)}] ({n:,})"


def estimate(d, t, m, k, digits=5):
    s = d["rankings"][t][k][m]
    return f(s["mean"], digits) + (
        " ± " + f(s["sd"], digits) if s["sd"] is not None else " (single)"
    )


def main_points(d):
    ranks = d["rankings"]
    count = d["counts"]
    g = d["criteria"]
    execs = d["execution"]
    last = d["grid"][THETA][str(max(ORDERS))]
    v = d["verdicts"]
    text = [
        f"# Θ-Net on {g['device']}",
        AUTHOR,
        "## Main results",
        f"The decision table has **{count['PASS']} PASS** and **{count['FAIL']} FAIL**. "
        "It includes dependent decisions and earlier targets. These decisions are not independent experiments.",
        f"A has mean RMSD {estimate(d, 'A', THETA, 'rmsd', 6)} and agreement {estimate(d, 'A', THETA, 'agreement', 6)}. "
        f"The RMSD rank is {ranks['A']['rmsd'][THETA]['rank']} of {len(LINEAGE)}. "
        f"D has mean relative distance error {estimate(d, 'D', THETA, 'dist', 7)}. "
        f"The distance rank is {ranks['D']['dist'][THETA]['rank']} of {len(LINEAGE)}. "
        f"The unified accuracy decision is {v['joint']['verdict']}. The joint first-rank decision is {v['first']['verdict']}.",
    ]
    for task in CHAINS:
        r = d["contacts"][task + "_grouped"][THETA]
        actual = d["contacts"][task][THETA]
        text.append(
            f"{NAME(task)} has {r['hits']} grouped hits in {r['calls']:,} calls. "
            f"The uniform expectation is {f(r['uniform_hits'], 3)}. The grouped F1 is {f(r['f1'])}. "
            f"The entry calculation gives {actual['hits']} hits in {actual['calls']:,} calls against {f(actual['uniform_hits'], 3)} expected. "
            f"The mean reflection fraction is {pct(ranks[task]['reflected'][THETA]['mean'])}."
        )
    text.extend(
        [
            f"R2 has mean proper RMSD {estimate(d, 'R2', THETA, 'rmsd')} Å and bond MAE {estimate(d, 'R2', THETA, 'bond', 6)} Å.",
            f"At N = {max(ORDERS):,}, the median forward time is {f(last['ms'], 3)} ms. The median full update takes {f(last['step_ms'], 3)} ms. "
            f"Peak step allocation is {f(last['step_peak_bytes'] / 1.0e9, 4)} GB. The combined process limit uses a separate monitor.",
            f"The local schedule completed {execs['processes']} isolated processes. Remote cost was USD {execs['charge_usd']:.2f}. "
            f"The loader required the enrolled source table before any held-out record could be decoded. "
            f"The SHA-256 digest of that table is `{d['lock']['sha256']}`.",
            "The tables use unrounded inputs for ranks and comparisons. A dash marks an undefined rate or an absent measurement. "
            "The term ± gives the sample standard deviation over seeds. Contact counts pool the indicated seeds.",
            "## Registered decisions",
            table(
                ["Key", "Quantity", "Observed", "Test", "Limit", "Decision"],
                [
                    (
                        key,
                        z["condition"],
                        significant(z["observed"]),
                        z["operator"],
                        significant(z["limit"]),
                        z["verdict"],
                    )
                    for key, z in v.items()
                ],
            ),
            "For a joint decision, the observation is the number of satisfied conditions. "
            + " ".join(
                f"`{key}` requires " + ", ".join("`" + q + "`" for q in z["depends"]) + "."
                for key, z in v.items()
                if "depends" in z
            ),
            "The earlier thresholds remain visible. A threshold decision is separate from the rank against actual unrounded historical means.",
        ]
    )
    if count["FAIL"]:
        text.insert(
            4,
            "**Failed checks** include "
            + ", ".join("`" + k + "`" for k, r in v.items() if r["verdict"] == "FAIL")
            + ".",
        )
    return text


def parity(d):
    phase = d["phase"]
    summary = phase["summary"]
    l = phase["local"]
    interval = phase["capacity_interval"]
    raw = interval["lower"] / interval["denominator"]
    maximum = max(r[1] for r in interval["capped_rows"]) / interval["capped_denominator"]
    return [
        "## Phase 1 numerical certificates",
        table(
            [
                "Backend",
                "Ω",
                "Σ",
                "Θ",
                "Subnormal words",
                "Bit errors",
                "Perturbation cases",
                "Changed bits",
            ],
            [
                (
                    ENGINES[k],
                    r["tests"]["base"],
                    r["tests"]["sigma"],
                    r["tests"]["theta"],
                    f(r["subnormals"]["count"]),
                    r["subnormals"]["bit_errors"],
                    r["scramble_cases"],
                    r["changed_bits"],
                )
                for k, r in l.items()
            ],
        ),
        table(
            [
                "Backend",
                "Partition (ms)",
                "Modes (ms)",
                "Raw maximum",
                "Capped maximum",
                "Dense error",
                "Patch maximum (Å)",
                "Disjoint / patch",
            ],
            [
                (
                    ENGINES[k],
                    f(r["timing"]["partition"]["worst_median_ms"], 4),
                    f(r["timing"]["modes"]["worst_median_ms"], 4),
                    f(r["raw_max"], 7),
                    f(r["cap_max"], 7),
                    f(r["cap_error"], 9),
                    f(max(r["patch"]["distances"]), 4),
                    f"{r['patch']['disjoint']} / {r['patch']['plaques']}",
                )
                for k, r in l.items()
            ],
        ),
        "The latency statistic is the largest per-input median over the training and validation sequence registers. "
        "The partition timer excludes collection overhead. The mode timer starts with the marginal and transport tables available.",
        f"The uncapped four-step counterexample has raw row {interval['row']} mass {raw:.6f}. "
        f"The maximum after double-sided projection is {maximum:.6f}. The acceptance check uses the matching capped dense reference. "
        "The two integer enclosures and the complete row table are in `results/qualification.json`. "
        "The derivation is in [the mathematical specification](MATHEMATICS_THETA.md).",
        f"The suite recorded {summary['tests']} passes. For each state, each of {summary['tensors']} parameter tensors has an independent denominator. "
        f"The fitted state used {summary['updates']} updates. "
        + ", ".join(f"{k} used {n}" for k, n in phase["steps"].items())
        + ". "
        f"{summary['comparisons']} pairs give {summary['directional']} directional comparisons. "
        f"The maximum errors are {summary['max_output']:.9g} for outputs and {summary['max_gradient']:.9g} for gradients. "
        f"{summary['repeats']} evaluations on each path gave {summary['mismatches']} byte mismatches.",
        "The two smaller-order groups use separate A validation observations. At order 600, two deterministic graph probes use analytic coordinates. "
        "These probes exercise sparse derivatives. They supply no accuracy measurement.",
        table(
            ["State", "Case", "Worst output", "Worst gradient"],
            [
                (r["mode"], r["case"], f(r["output"], 10), f(r["gradient"], 10))
                for r in d["parity_rows"]
            ],
        ),
    ]


def protocol(d):
    c = d["criteria"]
    parts = d["splits"]["parts"]
    source = d["source_sha256"]
    cp = d["groups"]
    counts = c["calibration_scalars"]
    return [
        "## Protocol and provenance",
        "Training and validation used separate loader views. Each digest fixes the archive layout. "
        "Only the eligible frames were decoded during development. The source table also covers the deployment criteria, mathematical notes and qualification evidence. "
        "The comparison imports the historical states through two release tables. No historical timing was imputed.",
        table(
            ["Release", "SHA-256 of release table"], [(k, "`" + r + "`") for k, r in source.items()]
        ),
        "The A and D lineage uses `xi-net/results/measurements.json`. The next generation and the four public controls use `sigma-net/results/locked/`. "
        "All local comparator scores on the public tasks were recomputed from registered coordinate arrays. "
        "A historical rank uses the available seeds. The table identifies single-seed comparisons.",
        table(
            ["Task", "Partition", "Entries", "Input digests", "Minimum N", "Maximum N"],
            [
                (NAME(k), split, v["count"], v["distinct"], v["min"], v["max"])
                for k in SETS
                for split, v in parts[k].items()
            ],
        ),
        "R1 uses the archived PDB RNA observations. R1-Scratch uses the registered stratified split. "
        "The sequence models read the four observed symbols. No alignment of related sequences enters a prediction. "
        "R2 uses the registered QM9 connectivity and attributes. Score reporting uses proper rotation on the public tasks. "
        "A uses the historical unrestricted alignment.",
        "R1 pairwise split checks use the registered global-alignment convention. "
        "The R2 splits have no common identifier, scaffold or canonical string. The Scratch audit checks exclusions and the original sequence groups.",
        table(
            ["R1 split pair", "Maximum identity", "Identical", "Aligned"],
            [
                (k, pct(v["maximum"]), v["identical"], v["aligned"])
                for k, v in d["splits"]["archives"]["R1"].items()
            ],
        ),
        f"The trainable model has {c['params']:,} scalars. A conservative count of {c['total']:,} includes all registered numeric controls. "
        + "The additional count includes "
        + ", ".join(f"{n} {k.replace('_', ' ')}" for k, n in counts.items())
        + ". "
        "The control count also includes fixed dimensions. It overstates the number of fitted degrees of freedom.",
        "The local clock includes conversion, the loss, reverse propagation, gradient clipping, Adam, the moving average and synchronization. "
        "It excludes preparation, validation and reporting. The clock stops at the first whole update that reaches the budget. "
        "The first best moving average determines the checkpoint. Agreement is maximized on A and the two sequence tasks. D minimizes distance error. R2 minimizes pair MAE.",
        table(
            [
                "Task",
                "Seed",
                "Budget (s)",
                "Measured (s)",
                "Updates",
                "Selected",
                "Validation score",
                "Validation RMSD",
                "Mean step (ms)",
            ],
            [
                (
                    NAME(t),
                    i,
                    c["budgets"][t],
                    f(r["seconds"], 3),
                    f(r["steps"]),
                    f(r["selection_step"]),
                    f(r["selection_value"], 6),
                    f(r["validation_rmsd"]),
                    f(r["step_mean_ms"], 3),
                )
                for t in SETS
                for i, r in cp["M4_" + t][THETA].items()
            ],
        ),
        "### A validation trace",
        "The selection uses the largest unrounded agreement. The RMSD column is diagnostic. Each row uses the moving average at the indicated update.",
        table(
            ["Seed", "Elapsed (s)", "Update", "Agreement", "RMSD", "Selected"],
            [
                (
                    i,
                    f(z["train_ns"] / 1.0e9, 3),
                    f(z["step"]),
                    f(z["metric"], 7),
                    f(z["validation_rmsd"], 6),
                    "Yes" if z["step"] == r["selection_step"] else "—",
                )
                for i, r in cp["M4_A"][THETA].items()
                for z in r["verification_trace"]
            ],
        ),
    ]


def benchmarks(d):
    ranks = d["rankings"]
    groups = d["groups"]
    return [
        "## Joint accuracy on A and D",
        table(
            [
                "Method",
                "A seeds",
                "A RMSD",
                "Rank",
                "Agreement",
                "D seeds",
                "D distance",
                "Rank",
                "D squared",
            ],
            [
                (
                    NAME(m),
                    len(groups["M4_A"][m]),
                    estimate(d, "A", m, "rmsd", 6),
                    ranks["A"]["rmsd"][m]["rank"],
                    estimate(d, "A", m, "agreement"),
                    len(groups["M4_D"][m]),
                    estimate(d, "D", m, "dist", 7),
                    ranks["D"]["dist"][m]["rank"],
                    estimate(d, "D", m, "sq", 6),
                )
                for m in LINEAGE
            ],
        ),
        "D uses the rank constraint on squared distances from three-dimensional points. The violation count applies to individual targets before averaging. "
        "The floor does not certify the error on unsquared distances.",
        table(
            [
                "Seed",
                "A RMSD",
                "A agreement",
                "D distance",
                "D squared",
                "Target rank",
                "Mean floor",
                "Minimum margin",
                "Violations",
            ],
            [
                (
                    k,
                    f(groups["M4_A"][THETA][k]["rmsd"], 7),
                    f(groups["M4_A"][THETA][k]["agreement"], 7),
                    f(r["dist"], 8),
                    f(r["sq"], 7),
                    r["rank"],
                    f(r["floor"], 7),
                    f(r["minimum_margin"], 7),
                    r["below_floor"],
                )
                for k, r in groups["M4_D"][THETA].items()
            ],
        ),
        "[Accuracy and cost figure](figures/fig1_lineage_pareto_light.pdf)",
    ]


def public_geometry(d):
    out = [
        "## Public geometry",
        "The overlap fraction uses nonadjacent pairs below 3 Å on the sequence tasks. R2 uses nonbonded pairs below 1 Å. "
        "The reflection fraction counts negative determinants in the unrestricted alignment. Each RMSD column uses proper rotation.",
    ]
    for t in PUBLIC:
        out.extend(
            [
                "### " + NAME(t),
                table(
                    [
                        "Method",
                        "RMSD (Å)",
                        "Rank",
                        "Agreement",
                        "Rank",
                        "Pair MAE (Å)",
                        "Bond MAE (Å)",
                        "Overlap",
                        "Reflections",
                    ],
                    [
                        (
                            NAME(m),
                            estimate(d, t, m, "rmsd", 4),
                            d["rankings"][t]["rmsd"][m]["rank"],
                            estimate(d, t, m, "agreement", 4),
                            d["rankings"][t]["agreement"][m]["rank"],
                            estimate(d, t, m, "mae", 4),
                            estimate(d, t, m, "bond", 5),
                            pct(d["rankings"][t]["overlap"][m]["mean"]),
                            pct(d["rankings"][t]["reflected"][m]["mean"]),
                        )
                        for m in METHODS
                    ],
                ),
                table(
                    [
                        "Θ seed",
                        "RMSD",
                        "Agreement",
                        "Pair MAE",
                        "Bond MAE",
                        "Overlap",
                        "Reflections",
                    ],
                    [
                        (k, *(f(r[q]) for q in SCORES))
                        for k, r in d["groups"]["M4_" + t][THETA].items()
                    ],
                ),
            ]
        )
    out.append("[Public geometry figure](figures/fig3_public_geometry_light.pdf)")
    return out


def contact_rows(rows):
    return table(
        [
            "Scope",
            "Calls",
            "True pairs",
            "Hits",
            "False calls",
            "Uniform hits",
            "Precision",
            "Recall",
            "F1",
            "Uniform F1",
        ],
        [
            (
                label,
                f(m["calls"]),
                f(m["pairs"]),
                f(m["hits"]),
                f(m["fp"]),
                f(m["uniform_hits"], 4),
                pct(m["precision"]),
                pct(m["recall"]),
                f(m["f1"], 6),
                f(m["uniform_f1"], 6),
            )
            for label, m in rows
        ],
    )


def contact_detail(d):
    c = d["criteria"]
    b = c["bootstrap"]
    out = [
        "## Contact audit",
        f"Use the strict distance cutoff of {c['contacts']['threshold']:.1f} Å and contour separation of at least {c['contacts']['min_separation']}. "
        "The entry calculation retains all realizations. The digest calculation counts each observable sequence once per seed and takes the union of its true pairs. "
        "Each uniform control samples without replacement at the observed call count for that input. "
        "The last stage includes all contacts in the final coordinates. Some arise outside the recruited support. "
        "The number of imposed edges before relaxation is a separate diagnostic.",
        f"The paired cluster bootstrap uses {b['repeats']:,} resamples and seed {b['seed']}. "
        f"Each interval contains the central {100 * (1 - 2 * b['tail']):g}% of finite resamples. Parentheses give the usable count. "
        "One draw includes all coordinate realizations and seeds for each sampled digest. Tail probabilities use the exact finite-population law per seed. "
        "Repeated seeds do not increase the number of distinct inputs.",
    ]
    for t in CHAINS:
        group = d["groups"]["M4_" + t][THETA]
        uncertainty = d["uncertainty"][t]
        stages = d["funnels"][t]["group"]
        final = stages["final"]
        reached = stages["reached"]
        excess = uncertainty["methods"][THETA]["intervals"]["excess"]
        if excess[0] is None or excess[1] is None:
            interpretation = "The resamples do not define an interval for excess hits."
        elif excess[0] > 0:
            interpretation = "The interval for excess hits lies above zero."
        elif excess[1] < 0:
            interpretation = "The interval for excess hits lies below zero."
        else:
            interpretation = "The interval for excess hits includes zero."
        out.extend(
            [
                "### " + NAME(t) + f" on {uncertainty['inputs']} distinct inputs",
                contact_rows(
                    [
                        (NAME(m) + " · " + kind, d["contacts"][t + suffix][m])
                        for m in METHODS
                        for kind, suffix in (("entry", ""), ("digest", "_grouped"))
                    ]
                ),
                contact_rows(
                    [
                        (f"Seed {k} · {kind}", v[key])
                        for k, v in group.items()
                        for kind, key in (("entry", "pairs_table"), ("digest", "distinct_table"))
                    ]
                ),
                "#### Five stages",
                contact_rows(
                    [
                        (kind + " · " + label, d["funnels"][t][level][stage])
                        for level, kind in (("entry", "Entry"), ("group", "Digest"))
                        for label, stage in (
                            ("1 Proposals", "proposals"),
                            ("2 Live slots", "live"),
                            ("3 Recruited", "plaques"),
                            ("Imposed", "imposed"),
                            ("4 Imposed and reached", "reached"),
                            ("5 Final", "final"),
                            ("Final calls within recruited patches", "via_plaques"),
                            ("Weld proposals", "coaxial"),
                        )
                    ]
                ),
                f"Of {final['hits']} grouped hits, {reached['hits']} were on imposed edges. "
                f"The remaining {final['hits'] - reached['hits']} hits were outside that set. "
                f"Of {stages['imposed']['calls']:,} imposed edges, {reached['calls']:,} reached the distance threshold. "
                "These intersections describe the final coordinates. They cannot establish a causal effect of a patch.",
                "#### Input uncertainty",
                f"{interpretation} The point comparison and the uncertainty calculation answer separate questions. "
                "The uniform control fixes each call count. It does not preserve geometric dependencies.",
                table(
                    [
                        "Method",
                        "Proper RMSD",
                        "Reflections",
                        "Grouped hits",
                        "Hits less uniform",
                        "Grouped F1",
                    ],
                    [
                        (
                            NAME(m),
                            *(
                                bounds(v["intervals"][k])
                                for k in ("rmsd", "reflected", "hits", "excess", "f1")
                            ),
                        )
                        for m, v in uncertainty["methods"].items()
                    ],
                ),
                table(
                    ["Method", "Precision", "Recall", "Right tail by seed"],
                    [
                        (
                            NAME(m),
                            bounds(v["intervals"]["precision"]),
                            bounds(v["intervals"]["recall"]),
                            " / ".join(f(q, 6) for q in v["grouped_tail"]),
                        )
                        for m, v in uncertainty["methods"].items()
                    ],
                ),
                "The following paired differences subtract Σ-Net from Θ-Net.",
                table(
                    ["Quantity", "Interval"],
                    [(k, bounds(v)) for k, v in uncertainty["paired"].items()],
                ),
                "#### Fixed-state validation controls",
                "Every variant uses the same selected weights within a seed. These are validation comparisons. The table pools grouped counts across seeds. "
                "The figure gives the mean of defined seed rates. The two estimators can differ.",
                table(
                    [
                        "Variant",
                        "Hits",
                        "Calls",
                        "Uniform hits",
                        "Precision",
                        "Recall",
                        "F1",
                        "Proper RMSD",
                        "Sheets 0 / 1 / 2 / 3",
                    ],
                    [
                        (
                            VARIANTS[k],
                            m["hits"],
                            f(m["calls"]),
                            f(m["uniform_hits"], 4),
                            pct(m["precision"]),
                            pct(m["recall"]),
                            f(m["f1"], 6),
                            f(mean(a["rmsd"] for a in v["seeds"].values()), 4),
                            " / ".join(map(str, v["sheets"])),
                        )
                        for k in ABLATIONS
                        for v in [d["ablations"][t][k]]
                        for m in [v["grouped"]]
                    ],
                ),
            ]
        )
    out.append("[Contact figure](figures/fig2_teichmuller_contacts_light.pdf)")
    return out


def speed(d):
    g = d["grid"]
    nmax = max(ORDERS)
    c = d["criteria"]
    start = c["slope_min"]

    def point(r, k, div=1.0):
        return f(r[k] / div, 3) if r.get(k) else "—"

    def slope(m, k):
        r = d["slopes"][m].get(k)
        return f"{r['slope']:.4f} ({r['n']})" if r else "—"

    out = [
        "## Scaling and resource use",
        f"The eager FP32 sweep uses {c['warmup']} warmup and {c['checks_per_point']} timed samples at each order. "
        "Each phase synchronizes before and after the operation. Forward time excludes preparation. "
        "The full update includes a supervised analytic-helix loss, derivatives, clipping, both Adam moments and the moving average. "
        "The earlier Σ-Net scaling step used a coordinate-energy objective. This difference limits optimizer comparisons. "
        "Device peaks use decimal GB. The watchdog sums resident memory, active allocation and cached allocation.",
        table(
            [
                "Order",
                "Preparation (ms)",
                "Forward (ms)",
                "Peak (GB)",
                "Step (ms)",
                "Step peak (GB)",
            ],
            [
                (
                    f(n),
                    point(r, "prep_ms"),
                    point(r, "ms"),
                    point(r, "peak_bytes", 1.0e9),
                    point(r, "step_ms"),
                    point(r, "step_peak_bytes", 1.0e9),
                )
                for n in ORDERS
                for r in [g[THETA][str(n)]]
            ],
        ),
        f"Fit slopes on the log scale from N = {start:,} through {nmax:,}. Parentheses give the number of measured points. "
        "A fit requires at least three observations. Missing series receive no extrapolation.",
        table(
            ["Method", "Preparation", "Forward", "Forward peak", "Step", "Step peak"],
            [
                (
                    NAME(m),
                    *(
                        slope(m, k)
                        for k in ("prep_ms", "ms", "peak_bytes", "step_ms", "step_peak_bytes")
                    ),
                )
                for m in LINEAGE
            ],
        ),
        "### Median forward time in milliseconds",
        table(
            ["Method", *(f(n) for n in ORDERS)],
            [(NAME(m), *(point(g[m].get(str(n), {}), "ms") for n in ORDERS)) for m in LINEAGE],
        ),
        "### Peak forward allocation in GB",
        table(
            ["Method", *(f(n) for n in ORDERS)],
            [
                (NAME(m), *(point(g[m].get(str(n), {}), "peak_bytes", 1.0e9) for n in ORDERS))
                for m in LINEAGE
            ],
        ),
        "[Scaling and parity figure](figures/fig4_scaling_parity_light.pdf)",
    ]
    for k, label in (
        ("step_ms", "Update time (ms)"),
        ("step_peak_bytes", "Peak update allocation (GB)"),
    ):
        out.extend(
            [
                "### " + label,
                table(
                    ["Method", *(f(n) for n in ORDERS)],
                    [
                        (
                            NAME(m),
                            *(
                                point(
                                    g[m].get(str(n), {}), k, 1.0e9 if k.endswith("bytes") else 1.0
                                )
                                for n in ORDERS
                            ),
                        )
                        for m in LINEAGE
                    ],
                ),
            ]
        )
    return out


def checks(d):
    e = d["execution"]
    c = d["criteria"]
    r = d["restore"]
    p = d["protected"]["counts"]
    return [
        "## Verification and limits",
        f"All {sum(p):,} historical inventory entries matched. The count includes overlaps between tables. "
        f"The six counts are {', '.join(map(str, p))}. The check also covers the source pins and separate Scratch archive. "
        f"The Θ-Net enrollment contains {d['lock']['count']:,} files.",
        f"Byte replay covered {r['checkpoints']} saved states and {r['predictions']:,} predictions, including the validation controls. "
        f"The changed prediction count was {r['changed']}. The verifier rejected {len(d['negative'])} in-memory corruptions. "
        "All five byte-preserved input manifests belong to each complete release scan.",
        f"The device process count was limited to {c['parallelism']}. The training cache cap was {c['cache_bytes'] / 1.0e9:g} GB. "
        f"The scaling cache cap was {c['scale_cache_bytes'] / 1.0e6:g} MB. The largest combined reading was {e['combined_peak'] / 1.0e9:.5f} GB. "
        f"The combined limit was {c['active_bytes'] / 1.0e9:g} GB. The number of blocked network attempts was {e['blocked']}. "
        f"Training consumed {e['training_seconds']:.2f} measured seconds. The sum of worker intervals was {e['process_seconds']:.2f} s.",
        "R1-Scratch reuses a stratified registered pool. It is an independent fit within its own partition. It does not establish transfer to a new source population. "
        "Small numbers of distinct observations and repeated inputs limit inference. The selection rule uses validation agreement on both sequence tasks. "
        "The validation controls describe one selected state per seed. They do not estimate the effect of retraining a reduced model.",
        f"The machine-readable release is [the aggregate]({FILES}). The enrolled inputs are in [the source table]({LOCK}). "
        "The [research record](research.md) includes unsuccessful numerical trials. "
        "Run the following command at the workspace root.",
        "```sh\n" + VERIFY + "\n```",
    ]


def calibration_notes(d):
    from chronology import calibration

    return calibration(d, table, f, pct)


def results(d):
    parts = [
        main_points,
        protocol,
        calibration_notes,
        parity,
        benchmarks,
        public_geometry,
        contact_detail,
        speed,
        checks,
    ]
    return "\n\n".join(z for part in parts for z in part(d)) + "\n"


def next_test(d):
    failed = {k for k, row in d["verdicts"].items() if row["verdict"] == "FAIL"}
    tests = []
    if any(k.lower().startswith(("scratch", "r1_")) for k in failed):
        tests.append(
            "Use new independent sequence groups. Register the orientation and sheet controls before fitting. Measure true contacts at recruitment and after relaxation separately."
        )
    if any(k.startswith("a_") for k in failed):
        tests.append(
            "Compare the spectral blend and a zero-blend control on independent training folds. Keep the agreement criterion and record the RMSD at each checkpoint."
        )
    if any(k.startswith("d_") for k in failed):
        tests.append(
            "Compare the four D frames and the covariance shrinkage on a new training split. Keep the rank bound and the original score before any new test."
        )
    if any(k.startswith("R2_") for k in failed):
        tests.append(
            "Measure the angular and signed-volume residuals on a separate R2 training fold. Record bond error and proper RMSD together."
        )
    if failed & {
        "step",
        "peak",
        "peak_early",
        "slope_ms",
        "slope_step_ms",
        "forward_ms",
        "forward_goal",
        "forward_early",
    }:
        tests.append(
            "Repeat the fixed-order sweep on an independent local run. Separate allocation, dispatch and arithmetic time."
        )
    if not tests:
        tests.append(
            "Replicate the grouped contact comparison on additional independent inputs. Use fixed thresholds and a larger number of observation groups."
        )
    return " ".join(tests)


def handoff(d):
    e = d["execution"]
    s = d["phase"]["summary"]
    r = d["restore"]
    headline = main_points(d)
    failed = [v["condition"] for v in d["verdicts"].values() if v["verdict"] == "FAIL"]
    lines = [
        "# Θ-Net handoff",
        AUTHOR,
        "## Goal",
        "Measure the spectral initialization, proper orientation, short-contact recovery and scaling under one frozen local protocol.",
        "## Assumptions",
        "The source archives and host signatures remain fixed. A uses unrestricted alignment. R1, R1-Scratch and R2 require proper rotations. "
        "D compares unsquared errors and checks squared-distance bounds separately. The independent sampling unit for the sequence bootstrap is one observed input.",
        "## Result",
        *headline[3 : headline.index("## Registered decisions") - 2],
        f"The qualification passed {s['tests']} tests. The largest output and gradient errors were {s['max_output']:.9g} and {s['max_gradient']:.9g}. "
        f"{e['processes']} isolated processes completed. The replay changed {r['changed']} of {r['predictions']} predictions. "
        f"The local schedule charged USD {e['charge_usd']:.2f}.",
        "## Failed attempts and unresolved tests",
        "The raw four-update transport exceeded capacity. The symmetric projection restored the bound. "
        "An uncorrected thin QR exceeded its projection tolerance on MLX CPU. A polar correction removed the leading defect. "
        "A common rounding exponent across four sheets changed a background coordinate. Separate exponents removed the dependence. "
        "Subtraction of two mean costs lost precision in the orientation vote. Factoring each difference before the reduction restored parity.",
        ("The failed registered conditions were " + ", ".join(failed) + ".")
        if failed
        else "All registered decision rows passed.",
        "## Evidence",
        f"The [results](RESULTS_THETA.md), [derivations](MATHEMATICS_THETA.md), [development log](research.md), [measurements]({FILES}) and [inventory](RELEASE.sha256) give the complete record.",
        "The source digest is `"
        + d["lock"]["sha256"]
        + "`. The release preserves the locked schedule. Do not select a new checkpoint with these test observations.",
        "## Replay",
        "```sh\n" + VERIFY + "\n```",
        "## Next test",
        next_test(d),
    ]
    for task in CHAINS:
        rows = d["funnels"][task]["group"]
        lines.extend(
            ["## " + NAME(task) + " grouped stages", contact_rows([(k, rows[k]) for k in STAGES])]
        )
    return "\n\n".join(lines) + "\n"


def research(d):
    from chronology import diagnostic

    lines = diagnostic(d, table, f, pct)
    lines.extend(
        [
            "## Enrollment and final interpretation",
            "The full training archives supplied the prevalence intercepts. The same six operators acted in the matched configurations. "
            "The tests separated mathematical identities, finite-precision checks and empirical forecasts. "
            "The complete historical comparison uses the original budgets and the immutable snapshots.",
            f"The enrollment digest is `{d['lock']['sha256']}`. "
            f"The held-out schedule completed {d['execution']['processes']} jobs with USD {d['execution']['charge_usd']:.2f} remote spend. "
            f"All {d['restore']['predictions']:,} restored predictions matched. "
            "See [the main results](RESULTS_THETA.md) for all thresholds, per-seed scores, confidence intervals, source paths and exceptions.",
            "## Remaining uncertainty",
            next_test(d),
            "A surrogate sign decision does not prove global recovery. Training-set optimization and finite validation reuse can induce a selection effect. "
            "New validation data and additional groups are necessary to test stability across different input lengths.",
            "## Replay",
            "```sh\n" + VERIFY + "\n```",
        ]
    )
    return "\n\n".join(lines) + "\n"
