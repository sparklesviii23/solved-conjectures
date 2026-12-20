# (c) 2026 Vlad-Andrei Pomirleanu
"""Build the publication text from the verified summaries and criteria."""

from statistics import mean, stdev
from inputs import AUTHOR
from plans import SIGMA, PUBLIC, METHODS, LINEAGE, ORDERS, ABLATIONS
from outcomes import LABELS, VARIANTS, ENGINES
from evidence import require

TASK = lambda k: LABELS.get(k, k)
FOLDER = "results/sigma_code_lock/sha256_before_runs.txt"
VERIFY = ".cache/env/bin/python -B scripts/verify_sigma.py"


def f(x, n=4):
    return "—" if x is None else f"{x:,.{n}f}"


def pct(x):
    return "—" if x is None else ("<0.0001%" if 0 < x < 0.000001 else f(x * 100, 4) + "%")


def error(x):
    return f"{x:.4g}" if x else "0"


def avg(v, k, n=4, p=False):
    a = [q[k] * (100 if p else 1) for q in v.values()]
    return f(mean(a), n) + (" ± " + f(stdev(a), n) if len(a) > 1 else "") + ("%" if p else "")


def table(header, rows):
    fields = header.split("|")

    def line(values):
        require(len(values) == len(fields), "Report width")
        return "| " + " | ".join(str(s) for s in values) + " |"

    return "\n".join([line(fields), line(["---"] * len(fields))] + [line(row) for row in rows])


def front(d):
    r = d["rankings"]
    a = r["A"]["rmsd"][SIGMA]
    h = r["A"]["agreement"][SIGMA]
    b = r["D"]["dist"][SIGMA]
    v = d["verdicts"]
    end = max(ORDERS)
    s = d["grid"][SIGMA][str(end)]
    q = d["contacts"]["R1"][SIGMA]
    grouped = d["contacts"]["R1_grouped"][SIGMA]
    per = d["groups"]["M4_R1"][SIGMA]
    hits = [k["pairs_table"]["hits"] for k in per.values()]
    truth = {k["pairs_table"]["pairs"] for k in per.values()}
    require(len(truth) == 1)
    control = (
        "above"
        if grouped["hits"] > grouped["uniform_hits"]
        else ("equal to" if grouped["hits"] == grouped["uniform_hits"] else "below")
    )
    joint = (
        "Σ-Net has the lowest mean A RMSD and the lowest mean D distance error."
        if v["first_both"] == "PASS"
        else "The two best mean errors do not both belong to Σ-Net."
    )
    return [
        f"Σ-Net ranks **{a['rank']} of {len(LINEAGE)}** on A RMSD with {a['mean']:.5f}. Mean agreement is {h['mean']:.5f}. "
        f"It ranks **{b['rank']} of {len(LINEAGE)}** on D distance error with {b['mean']:.6f}. {joint}",
        f"The joint threshold result is **{v['joint']}**. The first-place result on both errors is **{v['first_both']}**. "
        "These conditions are separate. Ranks use unrounded means.",
        f"At {end:,} vertices the median forward pass takes {s['ms']:.2f} ms. "
        f"The optimizer step takes {s['step_ms'] / 1000:.3f} s and reaches {s['step_peak_bytes'] / 1.0e9:.3f} GB.",
        f"R1 has {next(iter(truth)):,} long-range reference pairs per seed. Σ-Net recovers {', '.join(map(str, hits))} "
        f"in seed order. The pooled result is {q['hits']:,} hits in {q['calls']:,} calls. After grouping, "
        f"{grouped['hits']:,} hits are {control} the uniform expectation of {grouped['uniform_hits']:.3f}. "
        "The count comparison is descriptive. Repeated inputs and seeds do not give independent trials.",
    ]


def gates(d):
    c = d["criteria"]
    g = c["gates"]
    v = d["verdicts"]
    a = d["rankings"]["A"]
    b = d["rankings"]["D"]["dist"][SIGMA]
    s = d["grid"][SIGMA][str(max(ORDERS))]
    p = d["phase"]
    r = d["contacts"]["R1_grouped"][SIGMA]
    tests = [
        (
            "parameters",
            "Public parameter counts",
            f"{min(x['params'] for m in d['groups']['M4_R1'].values() for x in m.values()):,} to {max(x['params'] for m in d['groups']['M4_R1'].values() for x in m.values()):,}",
            f"{c['params_range'][0]:,} to {c['params_range'][1]:,}",
        ),
        (
            "parity",
            "Cross-backend relative error",
            error(max(p["summary"]["max_output"], p["summary"]["max_gradient"])),
            f"< {g['phase_relative']:g}",
        ),
        (
            "capacity",
            "Capped dense-reference error",
            error(max(q["cap_error"] for q in p["local"].values())),
            f"< {g['capacity']:g}",
        ),
        (
            "partition",
            "Longest timed partition call",
            f"{max(q['maximum_ms'] for q in p['enrichment'].values()):.5f} ms",
            f"< {g['partition_ms']:g} ms",
        ),
        ("a_rmsd", "A RMSD", f(a["rmsd"][SIGMA]["mean"], 6), f"< {g['rmsd']:.2f}"),
        ("a_design", "A design goal", f(a["rmsd"][SIGMA]["mean"], 6), f"< {g['rmsd_design']:.2f}"),
        ("a_rank", "A RMSD rank", a["rmsd"][SIGMA]["rank"], "First"),
        (
            "a_agreement",
            "A agreement",
            f(a["agreement"][SIGMA]["mean"], 6),
            f"> {g['agreement']:.2f}",
        ),
        (
            "a_combined",
            "A joint condition",
            v["a_rank"] + " / " + v["a_rmsd"] + " / " + v["a_agreement"],
            "Agreement and either first RMSD or RMSD target",
        ),
        (
            "d_floor",
            "D1 squared-distance violations",
            sum(z["below_floor"] for z in d["groups"]["M4_D"][SIGMA].values()),
            "Zero",
        ),
        ("d_distance", "D2 distance error", f(b["mean"], 6), f"< {g['distance']:.3f}"),
        ("d_design", "D design goal", f(b["mean"], 6), f"< {g['distance_design']:.3f}"),
        ("d_rank", "D distance rank", b["rank"], "First"),
        (
            "joint",
            "Unified accuracy",
            v["a_combined"] + " / " + v["d_distance"],
            "A joint condition and D2",
        ),
        (
            "first_both",
            "Leading mean errors",
            v["a_rank"] + " / " + v["d_rank"],
            "First on A RMSD and D distance",
        ),
        ("forward", "Forward time", f(s["ms"], 2) + " ms", f"< {g['forward_ms']:,.0f} ms"),
        (
            "step",
            "Optimizer peak memory",
            f(s["step_peak_bytes"] / 1.0e9, 4) + " GB",
            f"< {g['step_bytes'] / 1.0e9:g} GB",
        ),
        ("r1_hit", "Grouped R1 recovery", r["hits"], "At least one hit"),
        (
            "r1_above",
            "Grouped R1 count comparison",
            r["hits"],
            "> " + f(r["uniform_hits"], 4) + " expected hits",
        ),
    ]
    require(set(v) == {t[0] for t in tests})
    return table(
        "Condition|Observed|Criterion|Result",
        [(label, meas, thr, v[k]) for k, label, meas, thr in tests],
    )


def qualification(d):
    p = d["phase"]
    s = p["summary"]
    rows = p["local"]
    out = [
        "## Numerical qualification",
        table(
            "Path|Inherited|Additional|Signed subnormals|Bit errors|Scramble cases|Changed bits|Capped error",
            [
                (
                    ENGINES[k],
                    v["tests"]["base"],
                    v["tests"]["sigma"],
                    f"{v['subnormals']['count']:,}",
                    v["subnormals"]["bit_errors"],
                    v["scramble_cases"],
                    v["changed_bits"],
                    error(v["cap_error"]),
                )
                for k, v in rows.items()
            ],
        ),
        f"The initial state and the state after {s['updates']} updates use the same network. "
        f"The test compares {s['tensors']} parameter gradients and all recorded outputs on task A. "
        f"Each case has {s['repeats']} repeats per path. There are {s['mismatches']} byte mismatches and {s['comparisons']} unordered backend comparisons. "
        "Each tensor uses its largest absolute difference divided by the largest absolute reference element. Both directions must pass. A zero reference requires exact equality. Integer arrays must agree.",
        f"Maximum relative output error is {error(s['max_output'])}. Maximum relative gradient error is {error(s['max_gradient'])}. "
        "Each cell below gives the worst pair of paths. These checks cover the stated finite cases.",
        table(
            "State|Set|Order|Output|Parameter gradient",
            [
                (r["mode"], r["split"], r["n"], error(r["output"]), error(r["gradient"]))
                for r in d["parity_rows"]
            ],
        ),
        "### Capacity and hinge certificates",
    ]
    it = p["capacity_interval"]
    raw = max(v["raw_max"] for v in rows.values())
    cap = max(v["cap_max"] for v in rows.values())
    out.append(
        f"The four-sweep raw row sum reaches {raw:.8f} at capacity 0.5. The interval for zero-based row {it['row']} "
        f"has lower numerator `{it['lower']}` and upper numerator `{it['upper']}` with denominator `{it['denominator']}`. "
        f"The lower endpoint exceeds 0.5198. The projected maximum is {cap:.8f}. "
        "The reference uses the same symmetric capacity projection. The integer recurrence is in `MATHEMATICS_SIGMA.md`."
    )
    out.append(
        table(
            "Path|Case|Selected sheet|Initial gap, Å|Final gap, Å|Largest internal change, Å",
            [
                (
                    ENGINES[k],
                    r["case"],
                    r["index"],
                    f(r["initial"]),
                    f(r["final"]),
                    error(r["distortion"]),
                )
                for k, q in rows.items()
                for r in q["hinge"]
            ],
        )
    )
    out.append(
        "The gap is the same tracked corner pair in all rows. The impossible constraint is internal to one rigid body. "
        "The energy minimum rejects it. A feasible synthetic rotation gives no guarantee of a true public contact."
    )
    return out


def enrichment(d):
    prior = d["phase"]["timing_history"]
    p = d["phase"]["enrichment"]
    s = d["folds"]
    out = [
        "### Zero-weight ribbon proposals on R1",
        "No fitted score enters this table. The uniform control samples the same number of eligible pairs for each record.",
        table(
            "Partition|Class|Hits|Calls|False positives|Precision|Recall|F1|Cases with hits|Uniform hits|Ratio",
            [
                (
                    k,
                    t,
                    v["hits"],
                    v["calls"],
                    v["fp"],
                    pct(v["precision"]),
                    pct(v["recall"]),
                    pct(v["f1"]),
                    v["cases"],
                    f(v["uniform"], 3),
                    f(v["ratio"], 3),
                )
                for k, piece in p.items()
                for t in ("core", "sibling", "groove", "union", "top20", "disjoint")
                for v in [piece[t]]
            ],
        ),
        table(
            "Partition|Entries|Inputs|True pairs|Eligible pairs|Median, ms|Slowest median, ms|Slowest call, ms|Maximum thread time, ms",
            [
                (
                    k,
                    v["n"],
                    v["distinct"],
                    v["positives"],
                    v["eligible"],
                    f(v["median_ms"], 5),
                    f(v["slowest_median_ms"], 5),
                    f(v["maximum_ms"], 5),
                    f(v["maximum_thread_ms"], 5),
                )
                for k, v in p.items()
            ],
        ),
        "Timing covers the partition, reverse pass and ladder extraction. Each input has 13 timed calls. This measurement excludes the other feature maps and the geometry solve.",
        f"The first elapsed-only run recorded {prior['above']} calls at or above the limit among {prior['calls']:,}. "
        f"The maximum was {prior['maximum_ms']:.6f} ms. This run failed the single-call target. "
        "The complete repeat above recorded both elapsed and thread time with cyclic garbage collection disabled. "
        "No observation was dropped from either run. The cause of the earlier spikes is unresolved. "
        "These records do not establish a worst-case latency guarantee.",
        table(
            "Partition|Matching|Rungs|Distance above 20 Å|Fraction|Distance below 8 Å",
            [
                (k, a, v["count"], v["distant"], pct(v["distant"] / v["count"]), v["near"])
                for k, piece in p.items()
                for a in ("raw", "cooperative")
                for v in [piece[a]]
            ],
        ),
        "The measured fractions apply to the stated cutoff and partition. The original aggregate noise estimate is not an assumption of this comparison.",
        "### Conditional training diagnostic",
        f"The {s['folds']} folds group identical inputs. The fit uses the other folds only. This check compares candidate lists before the geometry update. "
        "It is exploratory. The uniform comparison in this table is restricted to the live shortlist.",
        table(
            "Training partition|Calls|Original hits|Conditional hits|Original inputs with hits|Conditional inputs with hits|Uniform hits",
            [
                (
                    TASK(t),
                    v["summary"]["calls"],
                    v["summary"]["base"],
                    v["summary"]["conditional"],
                    v["inputs"]["base"],
                    v["inputs"]["conditional"],
                    f(v["summary"]["uniform"], 3),
                )
                for t, v in s["groups"].items()
            ],
        ),
    ]
    return out


def protocol(d):
    meta = d["splits"]
    c = d["criteria"]
    opt = c["optimizer"]
    ref = d["prior"]["by_task"]
    counts = meta["archives"]["Scratch"]["counts"]
    scratch = meta["archives"]["Scratch"]
    stats = scratch["proof"]
    edges = scratch["edges"]
    tests = counts["test"]
    out = [
        "## Evaluation protocol",
        f"The shared network has {c['params']:,} trainable scalars. The pair width is {2 * c['config']['width']}. "
        f"The node width is {c['config']['node']}. The two R1 tasks also fit {c['conditional']['count']} conditional prior coefficients. "
        "The first measured update includes this fit. The saved state includes the coefficients.",
        "Each task and seed starts with fresh weights. The common architecture has task-specific observation maps, losses and readouts. "
        "Each model uses its own fitted checkpoint. The results do not describe transfer of one set of fitted weights between tasks.",
        f"One local process runs at a time. The seeds are {', '.join(map(str, c['seeds']))}. The clock includes transfer of prepared arrays, loss, reverse propagation, clipped Adam and the moving average. "
        "Preprocessing, validation, checkpoint output and test evaluation are outside this clock. "
        "Each update ends with synchronization. The last update crosses the specified time.",
        f"The learning rate has a {opt['warmup_steps']}-step warmup and a cosine decay from {opt['peak_rate']} to a fraction {opt['final_fraction']} of the peak. "
        f"The norm limit is {opt['max_norm']:g}. The moving average coefficient has an upper limit of {opt['ema_ceiling']}. "
        "The earliest best validation checkpoint is retained. The selection criteria are agreement on A and both R1 tasks, ordinary distance error on D and pair MAE on R2.",
        table(
            "Task|Train|Validation|Test|Distinct test inputs|Test orders|Seconds per seed|Training pairs|Positive pairs|Prior log odds",
            [
                (
                    TASK(t),
                    v["train"]["count"],
                    v["val"]["count"],
                    v["test"]["count"],
                    v["test"]["distinct"],
                    str(v["test"]["min"]) + "–" + str(v["test"]["max"]),
                    c["budgets"][t],
                    f(ref[t]["pairs"], 0),
                    f(ref[t]["hits"], 0),
                    f(ref[t]["logit"], 5),
                )
                for t in ("A", "D", *PUBLIC)
                for v in [meta["parts"][t]]
            ],
        ),
        "R1 uses the archived RCSB PDB RNA coordinates as labels. Only the four categorical vertex features enter its predictors. "
        "R1-Scratch has the same observation rule. The three controls reconstruct the archived deterministic graph from these columns. "
        "R2 uses the local QM9 archive. R2 identifiers, scaffolds and exact SMILES have zero intersection across partitions.",
        "The public comparison uses new local runs for Dense, Pairmixer, Ω-Net v0.1.2 and Σ-Net. "
        "All four share the same data, time rule and coordinate scorer. The scoring implementation is in `core/src/omega/scoring.py` and `scripts/evaluation.py`.",
        "### Historical overlap of R1-Scratch",
        f"The archived survey contains {stats['query_entries']} records. It has {stats['complete']} complete records. "
        f"The historical split has {stats['historical_entries']} entries and {stats['historical_sequences']} distinct sequences. "
        f"Of {stats['union']} distinct sequences in the union, {stats['conflicts']} new sequences have an identity conflict. "
        f"The count of eligible new sequences is {stats['unblocked']}.",
        f"The R1-Scratch test partition contains {tests['entries']} entries and {tests['sequences']} distinct sequences. "
        f"Of these, **{tests['old_sequences']} sequences occur in historical R1**. The comparison measures a new assignment of the local pool. "
        "It cannot establish generalization to an independent external sample. Each assignment has its own training and selection pass.",
        "Length counts use distinct sequences in half-open bins with edges "
        + ", ".join(map(str, edges))
        + ". Each overlap cell gives sequences / entry identifiers.",
        table(
            "R1-Scratch|Entries|Sequences|Length counts|Old train|Old validation|Old test",
            [
                (
                    k,
                    r["entries"],
                    r["sequences"],
                    " / ".join(map(str, r["histogram"])),
                    *[
                        str(r["overlap_by_partition"][z]["sequences"])
                        + " / "
                        + str(r["overlap_by_partition"][z]["entries"])
                        for z in ("train", "val", "test")
                    ],
                )
                for k in ("train", "val", "test")
                for r in [counts[k]]
            ],
        ),
        "The global alignment score gives +2 for a match and −1 for a mismatch. Gap opening costs 8. Extension costs 1. "
        "Identity is the fraction of identical columns in the archived alignment convention. Each cross-partition fraction is at most 40%.",
        table(
            "Assignment|Partitions|Identical columns|All columns|Maximum identity",
            [
                (
                    TASK(t),
                    k.replace("_", " / "),
                    row["identical"],
                    row["aligned"],
                    pct(row["maximum"]),
                )
                for t in ("R1", "Scratch")
                for k in ("train_val", "train_test", "val_test")
                for row in [(counts if t == "Scratch" else meta["archives"]["R1"])[k]]
            ],
        ),
    ]
    return out


def benchmarks(d):
    ga = d["groups"]["M4_A"]
    gd = d["groups"]["M4_D"]
    rank = d["rankings"]
    a = rank["A"]
    b = rank["D"]
    out = [
        "## A and D on M4 Pro",
        "Entries give the seed mean and the sample standard deviation. A single value has one seed. "
        "The nine previous methods use the archived M4 Pro records. The baseline source is `xi-net/results/measurements.json`. "
        "Its SHA-256 digest is `"
        + d["source_sha256"]
        + "`. The GMT-v1 and BMH-Net results on D each have one seed. "
        "The archive does not support a new matched three-seed claim for these two rows.",
        "A uses the archived orthogonal alignment convention. It permits reflection. The public tasks use proper rotations. "
        "Agreement is the mean fraction of pair errors below 0.5, 1, 2 and 4 for target distances below 15. The diagonal is excluded.",
        table(
            "A model|Seeds|RMSD rank|RMSD|Agreement rank|Agreement|Overlap|Step ms|Updates",
            [
                (
                    TASK(m),
                    len(ga[m]),
                    a["rmsd"][m]["rank"],
                    avg(ga[m], "rmsd", 5),
                    a["agreement"][m]["rank"],
                    avg(ga[m], "agreement", 5),
                    avg(ga[m], "overlap", 3, True),
                    avg(ga[m], "step_mean_ms", 2),
                    avg(ga[m], "steps", 0),
                )
                for m in LINEAGE
            ],
        ),
        table(
            "D model|Seeds|Distance rank|Relative distance|Relative squared distance|Step ms|Updates",
            [
                (
                    TASK(m),
                    len(gd[m]),
                    b["dist"][m]["rank"],
                    avg(gd[m], "dist", 6),
                    avg(gd[m], "sq", 6),
                    avg(gd[m], "step_mean_ms", 2),
                    avg(gd[m], "steps", 0),
                )
                for m in LINEAGE
            ],
        ),
        "D uses ten-dimensional labels. The target squared-distance matrices have numerical rank "
        f"{gd[SIGMA]['0']['rank']}. A three-dimensional realization has squared-distance rank at most five. "
        "The normalized singular-value tail gives a lower bound on squared-distance error only. "
        "The mean bound is "
        + f(gd[SIGMA]["0"]["floor"], 8)
        + ". The smallest Σ-Net margin is "
        + f(min(q["minimum_margin"] for q in gd[SIGMA].values()), 8)
        + ". "
        "The D2 test uses ordinary distance error.",
        table(
            "Σ-Net|Seed|Seconds|Updates|Selected update|Mean ms|Median ms|95th percentile ms|Validation|Test RMSD or distance|Agreement or squared error",
            [
                (
                    t,
                    s,
                    f(v["seconds"], 3),
                    v["steps"],
                    v["selection_step"],
                    f(v["step_mean_ms"], 3),
                    f(v["step_p50_ms"], 3),
                    f(v["step_p95_ms"], 3),
                    f(v["selection_value"], 6),
                    f(v["rmsd" if t == "A" else "dist"], 6),
                    f(v["agreement" if t == "A" else "sq"], 6),
                )
                for t, g in [("A", ga), ("D", gd)]
                for s, v in g[SIGMA].items()
            ],
        ),
    ]
    return out


def pairtable(data):
    return table(
        "Model|Seed|True|Hits|Calls|FP|Precision|Recall|F1|Cases with hits / cases|Uniform hits|Uniform precision|Uniform recall|Uniform F1|Uniform cases",
        [
            (
                m,
                s,
                r["pairs"],
                r["hits"],
                r["calls"],
                r["fp"],
                pct(r["precision"]),
                pct(r["recall"]),
                pct(r["f1"]),
                f"{r['with_hits']} / {r['cases']}",
                f(r["uniform_hits"], 3),
                pct(r["uniform_precision"]),
                pct(r["uniform_recall"]),
                pct(r["uniform_f1"]),
                f(r["uniform_any"], 3),
            )
            for m, s, r in data
        ],
    )


def publics(d):
    out = [
        "## Symmetric public evaluations",
        "RMSD uses translation and the best proper rotation. MAE uses each unordered pair once. Bond MAE uses consecutive indices on the two R1 tasks and the given edge set on R2. Units are Å. "
        "Clashes use nonconsecutive pairs below 3 Å on the two R1 tasks and nonbonded pairs below 1 Å on R2. "
        "Reflection frequency counts a negative determinant in the unconstrained orthogonal fit. This convention can be unstable for rank-deficient coordinates.",
        "The contact rule requires a distance below 8 Å and an absolute index gap of at least 12. The R2 ordering is an index diagnostic. "
        "A high R2 contact fraction can follow from the distance cutoff alone. It does not show recovery of a long-range sequence interaction.",
        "The uniform control draws the same number of calls without replacement from each eligible set. "
        "For E eligible pairs, T true pairs and C calls, the expected hit count is CT/E. "
        "The probability of any hit is one minus the ratio of the number of C-subsets of E−T to the number of C-subsets of E. "
        "Sum the expectations before calculation of the pooled rates. Undefined rates have a dash.",
        "Each pooled table sums counts over seeds. The grouped evaluation counts the prediction once per distinct input per seed. "
        "It uses the union of the corresponding reference contact sets. This changes the denominator. The grouped rate is a separate diagnostic.",
    ]
    for task in PUBLIC:
        g = d["groups"]["M4_" + task]
        out.extend(
            [
                "### " + TASK(task),
                table(
                    "Method|Parameters|SO(3) RMSD|Agreement|Pair MAE|Bond MAE|Clash|Reflection|Step ms|Updates",
                    [
                        (
                            TASK(m),
                            g[m]["0"]["params"],
                            avg(g[m], "rmsd"),
                            avg(g[m], "agreement"),
                            avg(g[m], "mae"),
                            avg(g[m], "bond"),
                            avg(g[m], "overlap", 4, True),
                            avg(g[m], "reflected", 2, True),
                            avg(g[m], "step_mean_ms", 3),
                            avg(g[m], "steps", 0),
                        )
                        for m in METHODS
                    ],
                ),
                table(
                    "Method|Seed|SO(3) RMSD|Agreement|Pair MAE|Bond MAE|Clash|Reflection|Elapsed s|Step ms|Updates|Selected step",
                    [
                        (
                            TASK(m),
                            seed,
                            f(v["rmsd"]),
                            f(v["agreement"]),
                            f(v["mae"]),
                            f(v["bond"]),
                            pct(v["overlap"]),
                            pct(v["reflected"]),
                            f(v["seconds"], 3),
                            f(v["step_mean_ms"], 3),
                            v["steps"],
                            v["selection_step"],
                        )
                        for m in METHODS
                        for seed, v in g[m].items()
                    ],
                ),
            ]
        )
        for grouped in [False, True] if task != "R2" else [False]:
            name = task + ("_grouped" if grouped else "")
            title = "Distinct inputs" if grouped else "Individual entries"
            key = "distinct_table" if grouped else "pairs_table"
            count = d["splits"]["parts"][task]["test"]["distinct" if grouped else "count"]
            out.append(f"#### {TASK(task)} contacts | {title} | {count} per seed")
            entries = []
            for m in METHODS:
                entries.extend((TASK(m), seed, v[key]) for seed, v in g[m].items())
                entries.append((TASK(m), "All", d["contacts"][name][m]))
            out.append(pairtable(entries))
    return out


def ablations(d):
    out = [
        "## Fixed-checkpoint validation ablations",
        "The raw comparison replaces the cooperative assignment with single-edge matching. "
        "The proposal removal disables the face and handle slots. Sheet zero disables the asymmetric cavity and contact drive. "
        "The orientation removal suppresses the screw asymmetry, template fit and chiral torque. All variants retain the same selected weights and prior coefficients. "
        "The results measure sensitivity without retraining. The variants are coupled changes where stated.",
    ]
    for name in ("R1", "Scratch"):
        data = d["ablations"][name]
        rows = []
        pairs = []
        for mode in ABLATIONS:
            vals = data[mode]["seeds"]
            pairs.append((VARIANTS[mode], "All", data[mode]["pooled"]))
            rows.append(
                (
                    VARIANTS[mode],
                    avg(vals, "rmsd"),
                    avg(vals, "agreement"),
                    avg(vals, "mae"),
                    avg(vals, "bond"),
                    avg(vals, "overlap", 4, True),
                    avg(vals, "reflected", 2, True),
                    " / ".join(map(str, data[mode]["sheets"])),
                    sum(q["activated"] for q in vals.values()),
                )
            )
        out.extend(
            [
                "### " + TASK(name) + " validation",
                table(
                    "Variant|SO(3) RMSD|Agreement|Pair MAE|Bond MAE|Clash|Reflection|Sheets 0 / 1 / 2 / 3|Active constraints",
                    rows,
                ),
                pairtable(pairs),
            ]
        )
        full = data["full"]["pooled"]
        best = max(ABLATIONS, key=lambda m: data[m]["pooled"]["f1"] or 0)
        out.append(
            f"The full model has {full['hits']:,} hits against {full['uniform_hits']:.3f} expected. "
            f"The largest pooled validation F1 is {pct(data[best]['pooled']['f1'])} for the variant **{VARIANTS[best]}**. "
            "This comparison does not select a new test checkpoint."
        )
    return out


def speed(d):
    c = d["criteria"]
    grid = d["grid"]
    fields = ["prep_ms", "ms", "peak_bytes", "step_ms", "step_peak_bytes"]
    out = [
        "## M4 Pro scaling",
        f"The graph series uses seed 0. The Σ-Net series uses {c['warmup']} warmup and {c['checks_per_point']} timed runs per operation. "
        "Times are synchronized medians. Preprocessing is separate. The step computes the coordinate mean square, the full reverse pass, gradient clipping, both Adam moments, the parameter update and the moving average. "
        "This scalar objective avoids a square target tensor at large order. The scaling result applies to graph A. It gives no large-order guarantee for the four-sheet solver.",
        "Peaks are MLX active memory in decimal GB. The active-plus-cache guard and the process resident guard use the same limit. "
        "The scale series uses a smaller cache. The older measurements retain their original protocols. "
        "A preflight limit can apply to the step when a forward value exists. A dash means no recorded measurement.",
        table(
            "Σ-Net order|Slots|Preprocess ms|Forward ms|Forward GB|Step ms|Step GB",
            [
                (
                    f(n, 0),
                    r["slots"],
                    *[f(r[k] / (1.0e9 if k.endswith("bytes") else 1.0), 3) for k in fields],
                )
                for n in ORDERS
                for r in [grid[SIGMA][str(n)]]
            ],
        ),
        f"The slopes below are ordinary least-squares slopes of log response against log order from {c['slope_min']:,}. "
        "At least three positive measured points are required. Parentheses give the point count. These fits are empirical.",
        table(
            "Model|Preprocess|Forward|Forward memory|Step|Step memory",
            [
                (
                    TASK(m),
                    *[
                        f(z[k]["slope"], 3) + " (" + str(z[k]["n"]) + ")" if k in z else "—"
                        for k in fields
                    ],
                )
                for m in LINEAGE
                for z in [d["slopes"][m]]
            ],
        ),
    ]
    for k, title in zip(
        fields[1:],
        (
            "Forward time in ms",
            "Forward peak in GB",
            "Optimizer step in ms",
            "Optimizer peak in GB",
        ),
        strict=True,
    ):
        out.extend(
            [
                "### " + title,
                table(
                    "Model|" + "|".join(f(n, 0) for n in ORDERS),
                    [
                        (
                            TASK(m),
                            *[
                                f(v[k] / (1.0e9 if k.endswith("bytes") else 1.0), 3)
                                if v.get(k)
                                else "—"
                                for n in ORDERS
                                for v in [grid[m][str(n)]]
                            ],
                        )
                        for m in LINEAGE
                    ],
                ),
            ]
        )
    out.append(
        "Only measured points enter the figures. The source record retains the status and the stage at which a limit was applied."
    )
    return out


def local(d):
    t = d["execution"]
    p = d["protected"]
    c = d["criteria"]
    r = d["restore"]
    inv = d["lock"]
    return [
        "## Verification and provenance",
        f"{t['trials']} timed fits and {t['scaling']} scaling processes completed on the local Apple M4 Pro. "
        f"The summed training clocks are {t['training_seconds']:,.3f} s. The sum of instrumented process intervals is {t['process_seconds']:,.3f} s. "
        f"The MLX version is {t['mlx']}. The highest resident measurement is {t['peak_rss'] / 1.0e9:.3f} GB.",
        f"The memory limit is {c['active_bytes'] / 1.0e9:.1f} GB. The standard cache cap is {c['cache_bytes'] / 1.0e9:g} GB. "
        f"The scale cache cap is {c['scale_cache_bytes'] / 1.0e9:g} GB. The local execution guard blocks network calls and external compute imports. "
        f"The worker records contain {t['blocked']} blocked events. The recorded external charge is **USD {t['charge_usd']:.2f}**. "
        "This audit uses local execution records. No remote account query was made.",
        f"The code lock has {inv['count']} entries. Its SHA-256 digest is `{inv['sha256']}`. The file is `{FOLDER}`. "
        f"The protected counts before and after the runs are {' + '.join(str(k) for k in p['counts'])}. "
        "The previous Ξ-Net release inventory also passed. Overlapping inventories are checked separately.",
        f"The independent restore loaded {r['checkpoints']} selected checkpoints. It recomputed {r['predictions']:,} predictions including validation ablations. "
        f"The count of changed coordinate arrays is {r['changed']}. "
        f"The verifier rejected {len(d['negative'])} deliberate corruptions. The final scan and inventory are in `results/verification.json`.",
        "### Files",
        "The numerical inputs are `results/sigma_measurements.json`, `results/qualification.json`, `results/enrichment.json` and `results/locked/progress.json`. "
        "The individual coordinates, selected parameters and training traces are in `results/locked/`. Development pilots are excluded from the locked statistics.",
        table(
            "Figure|Light|Dark|Vector",
            [
                (
                    title,
                    f"[PNG](figures/sigma_{k}_light.png)",
                    f"[PNG](figures/sigma_{k}_dark.png)",
                    f"[PDF](figures/sigma_{k}_light.pdf)",
                )
                for title, k in [
                    ("Local scaling", "scaling"),
                    ("A and D", "unified"),
                    ("Public comparison", "public"),
                    ("Geometry and parity", "geometry"),
                ]
            ],
        ),
        f"Replay the local verification from the project root with `{VERIFY}`. Add `--replay` to restore and rerun all selected checkpoints in serial order.",
    ]


def results(d):
    return (
        "\n\n".join(
            [
                "# Σ-Net | M4 Pro numerical evaluation",
                AUTHOR,
                *front(d),
                "## Decision table",
                gates(d),
                "The two grouped R1 checks are descriptive diagnostics. The numerical and resource conditions use strict inequalities where shown.",
                *qualification(d),
                *enrichment(d),
                *protocol(d),
                *benchmarks(d),
                *publics(d),
                *ablations(d),
                *speed(d),
                *local(d),
            ]
        )
        + "\n"
    )


def handoff(d):
    g = d["contacts"]["R1_grouped"][SIGMA]
    failure = (
        "The grouped hit count does not exceed the matched uniform expectation."
        if g["hits"] <= g["uniform_hits"]
        else "The grouped hit count exceeds the uniform expectation. This observation alone does not establish significance."
    )
    return (
        "\n\n".join(
            [
                "# Σ-Net | Handoff",
                AUTHOR,
                "## Goal",
                "Evaluate one local architecture for A and D. Quantify contact recovery, rigid geometry, numerical agreement and full-step scaling.",
                "## Assumptions",
                "Use the locked local archives, registered scoring conventions and the original split assignment. The new R1-Scratch assignment overlaps historical R1. "
                "The high-order memory result applies to graph A. Each seed has its own fit.",
                "## Result",
                *front(d),
                "## Failed attempt",
                "A stronger local spring corrector failed the strict fitted-gradient check during development. The retained two-step corrector passed. "
                "The uncapped four-sweep transport also exceeded its capacity. The symmetric projection satisfies the bound. "
                + failure,
                "## Evidence",
                "See `RESULTS_SIGMA.md`, `MATHEMATICS_SIGMA.md`, `research.md`, `results/sigma_measurements.json`, `results/replay.json` and `results/verification.json`. "
                "The code inventory is `" + FOLDER + "`. The final inventory is `RELEASE.sha256`.",
                "## Replay",
                f"Run `{VERIFY}` from the project root. Add `--replay` for an independent prediction pass. Neither command fits the models again.",
                "## Next test",
                "Freeze a new set of input groups before the next study. Separate shortlist coverage, disjoint selection, rigid reachability and final contact precision. "
                "Report uncertainty over distinct inputs. Keep the current evaluation sealed.",
            ]
        )
        + "\n"
    )
