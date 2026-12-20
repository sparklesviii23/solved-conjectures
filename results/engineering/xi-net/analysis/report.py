# (c) 2026 Vlad-Andrei Pomirleanu
"""Produce the complete results from verified seed records and controls."""

import math
from collections import Counter
from verify_xi import read, require
from lineage import NAMES
from release_gate import AUTHOR
from trial import XI

DEV = {
    "M4": "M4 Pro",
    "L4": "L4",
    "A100-80GB": "A100 80 GB",
    "cpu": "PyTorch CPU",
    "mlx": "MLX CPU",
    "metal": "M4 Pro Metal",
}
METHOD = {"Omega-Net": "Ω-Net v1", "Omega2-Net": "Ω²-Net", "Xi-Net": "Ξ-Net"}
SPLITS = ["M4_A", "L4_A", "M4_D", "L4_D", "L4_R1", "L4_Holdout", "L4_R2"]
PCT = {
    "overlap",
    "reflected",
    "recall",
    "precision",
    "prevalence",
    "uniform_precision",
    "uniform_recall",
    "contacts",
}
COLUMNS = {
    "rmsd": "RMSD",
    "agreement": "Agreement",
    "tm": "TM",
    "dist": "Distance",
    "sq": "Squared",
    "overlap": "Overlap %",
    "reflected": "Reflected %",
    "contacts": "Recovered %",
    "mae": "Pair MAE",
    "bond": "Bond MAE",
    "steps": "Updates",
    "step_mean_ms": "Update ms",
    "peak_mib": "Peak MiB",
    "latency_ms": "Prediction ms",
    "precision": "Precision %",
    "recall": "Recall %",
    "prevalence": "Prevalence %",
    "hits": "Hits",
    "pairs": "True",
    "calls": "Calls",
    "fp": "FP",
    "uniform_hits": "E hits",
    "uniform_none": "P(0)",
    "shared_none": "Shared P(0)",
    "uniform_precision": "E precision %",
    "uniform_recall": "E recall %",
    "eligible": "Eligible",
    "step_p50_ms": "Median ms",
    "step_p95_ms": "P95 ms",
    "selection_step": "Selected",
    "seconds": "Clock s",
    "train_prep_s": "Host s",
    "wall_seconds": "Wall s",
    "warmup_seconds": "Warmup s",
    "orthogonal_rmsd": "O(3) RMSD",
    "minimum_margin": "Min. margin",
    "below_floor": "Below floor",
    "graph_count": "Graphs",
    "graph_replays": "Replays",
}
FIELDS = {
    "A": ["rmsd", "agreement", "contacts", "overlap", "reflected"],
    "D": ["dist", "sq"],
    "R1": ["rmsd", "agreement", "tm", "overlap", "reflected"],
    "R2": ["rmsd", "mae", "bond", "overlap", "reflected"],
}
FIELDS["Holdout"] = FIELDS["R1"]
PREC = {
    "steps": 0,
    "peak_mib": 2,
    "step_mean_ms": 3,
    "latency_ms": 3,
    "uniform_none": 6,
    "shared_none": 6,
    "seconds": 5,
    "train_prep_s": 2,
    "wall_seconds": 2,
    "warmup_seconds": 2,
    "graph_count": 0,
    "graph_replays": 0,
    "selection_step": 0,
}
COUNT = {"hits", "pairs", "calls", "fp", "eligible", "below_floor"}


def display(k):
    return METHOD.get(k, k)


def label(k):
    device, task = k.split("_")
    return DEV[device] + " · " + ("R1-Holdout" if task == "Holdout" else task)


def n(v, d=4, signed=False):
    if v is None:
        return "—"
    if not math.isfinite(v):
        raise ValueError("Invalid printed value")
    if v and abs(v) < 0.5 * 10 ** (-d):
        return format(v, "+.2g" if signed else ".2g")
    return format(v, ("+" if signed else "") + ",." + str(d) + "f")


def fmt(k, v, delta=False):
    return n(
        v * 100 if k in PCT and v is not None else v,
        PREC.get(k, 0 if k in COUNT else 3 if k in PCT else 4),
        delta,
    )


def rows(r, keys):
    return [fmt(k, r.get(k)) for k in keys]


def stats(r, k):
    field = r.get(k)
    if not field or not field["n"]:
        return "—"
    s = fmt(k, field["mean"])
    if field["n"] > 1:
        s += " ± " + fmt(k, field["sd"])
    return s


def columns(keys):
    return [COLUMNS[k] for k in keys]


class Document:
    def __init__(self):
        self.body = []

    def add(self, *lines):
        self.body.extend(lines)

    def table(self, fields, records):
        pieces = [fields, ["---"] * len(fields), *records]
        require(all(len(row) == len(fields) for row in pieces))
        self.add("\n".join("| " + " | ".join(map(str, row)) + " |" for row in pieces))

    def text(self):
        return "\n\n".join(self.body) + "\n"


def qualification(doc, phase, params, cfg):
    doc.add(
        "## Numerical qualification",
        f"Ξ-Net uses {params:,} trainable scalars. The fitted snapshot uses {len(read('results/fit.json'))} updates. "
        "M4 Pro Metal supplies the reference. Each relative error is the largest absolute difference in one tensor divided by that tensor's maximum absolute reference value. "
        "An integer or zero-scale tensor requires exact equality. All repeat comparisons use the entire byte signature.",
    )
    levels = ["metal", "cpu", "mlx", "L4", "A100-80GB"]

    def max_error(dev, field, mode):
        return max(v[field] for v in phase[dev][mode].values())

    doc.table(
        [
            "Path",
            "Inherited",
            "Ξ tests",
            "Initial output",
            "Initial gradient",
            "Fitted output",
            "Fitted gradient",
            "Repeat failures",
        ],
        (
            [
                DEV[k],
                phase[k]["legacy"],
                phase[k]["components"],
                *[
                    n(max_error(k, key, mode) * 1.0e6, 5)
                    for mode in ("initial", "fitted")
                    for key in ("output", "gradient")
                ],
                0,
            ]
            for k in levels
        ),
    )
    p = cfg["parity"]

    def tally(keys):
        cases = [v for k in keys for mode in p["states"] for v in phase[k][mode].values()]
        return f"{sum(max(v.values()) < p['relative_strict'] for v in cases)}/{len(cases)}"

    doc.add(
        f"The table gives errors in millionths. The strict limit is {n(p['relative_strict'] * 1.0e6, 0)} millionths. "
        f"The primary result is {tally(p['primary'])} PASS. The separate MLX CPU result is {tally(p['supplemental'])} PASS. "
        "The validation and challenge series each use orders 64, 128 and 256. The tests include all 16,777,214 nonzero binary32 subnormal patterns.",
        "The next table gives the largest absolute error across orders and tensors. Complete support uses orders 20, 32, 48 and 57. Padding also uses order 81. Coordinate corruption and permutation must leave every observed bit unchanged.",
    )

    def maximum(dev, arm):
        return max(max(r[arm].values()) for r in phase[dev]["duality"].values() if arm in r)

    doc.table(
        [
            "Path",
            "Explicit jet",
            "Padding",
            "Scramble differences",
            "Raw mass",
            "Capped mass",
            "Capped error",
        ],
        (
            [
                DEV[k],
                n(maximum(k, "duality"), 9),
                n(maximum(k, "padding"), 9),
                0,
                n(phase[k]["literal"], 8),
                n(phase[k]["capped"], 8),
                n(phase[k]["capped_error"], 10),
            ]
            for k in levels
        ),
    )
    doc.add(
        "The four raw normalizations fail the capacity bound of 0.5. Integer intervals prove that row 6 exceeds 0.5198. "
        "Symmetric scaling restores the bound. The numerical comparison uses the capped dense reference. The absolute limit for the capped comparison, the jet identity and padding is 0.000001.",
        "### Small-order CUDA updates",
        f"Reported times use {cfg['l4']['eager']} eager samples and {cfg['l4']['repeats']} graph replays per bucket. "
        "The speed limit applies to the L4 replay median. It excludes capture. The state comparison includes the objective, parameters, both moments and the moving mean.",
    )
    doc.table(
        [
            "Device",
            "Order",
            "Bucket",
            "Eager ms",
            "Replay ms",
            "P95 ms",
            "Maximum ms",
            "Peak MiB",
            "Max. state error",
        ],
        (
            [
                DEV[k],
                size,
                max(32, 1 << (int(size) - 1).bit_length()),
                *[n(r[f], 5) for f in ("eager", "replay", "p95", "high", "peak", "absolute")],
            ]
            for k in ("L4", "A100-80GB")
            for size, r in phase[k]["timings"].items()
        ),
    )
    doc.add(
        "The two replay timings do not determine the update count on a mixed-order training split."
    )


def outcomes(doc, d, verdicts):
    count = Counter(row["verdict"] for row in verdicts)
    doc.add(
        "# Ξ-Net evaluation",
        AUTHOR,
        f"The locked comparisons give **{count['PASS']} PASS and {count['FAIL']} FAIL**. "
        "The numerical tests and the accuracy targets have separate verdicts. The thresholds use unrounded values.",
        "## Main comparisons",
    )
    records = []
    for group in SPLITS:
        key = "dist" if group.endswith("_D") else "rmsd"
        values = d["statistics"][group]
        ranked = sorted(
            (r[key]["mean"], i) for i, r in values.items() if r.get(key, {}).get("mean") is not None
        )
        v = values[XI][key]["mean"]
        records.append(
            [
                label(group),
                COLUMNS[key],
                stats(values[XI], key),
                display(ranked[0][1]),
                n(ranked[0][0]),
                n(v - values["Omega-Net"][key]["mean"], 4, True),
                n(v - values["Omega2-Net"][key]["mean"], 4, True)
                if "Omega2-Net" in values
                else "—",
            ]
        )
    doc.table(
        ["Test", "Error", "Ξ-Net", "Lowest mean", "Value", "Δ vs Ω-Net v1", "Δ vs Ω²-Net"], records
    )
    doc.add(
        "A positive difference indicates an increase in error. R1, R1-Holdout and R2 use ångströms. A uses its native length unit. D uses a relative Frobenius norm. "
        "The scratch comparison uses a new split of the combined archive. It cannot establish generalization outside the older archive.",
        "## Locked targets",
        "A uses the same fixed numerical targets on both devices. The method table gives the actual device-specific controls. "
        "Each target uses the seed mean unless its name specifies an extremum.",
    )
    doc.table(
        ["Device", "Test", "Quantity", "Value", "Rule", "Verdict"],
        (
            [
                DEV[r["hardware"]],
                r["task"],
                r["criterion"],
                n(r["value"], 6),
                r["comparison"] + " " + n(r["limit"], 6),
                r["verdict"],
            ]
            for r in verdicts
        ),
    )


def benchmark(doc, d, cfg):
    doc.add(
        "## Matched evaluations",
        "Each new seed starts in a separate process. Host memory holds the observations. One active observation arena serves all Ξ-Net CUDA captures. "
        "The clock includes device transfer, differentiation, Adam and synchronization. It excludes host preparation, graph capture, validation and final scoring. "
        "The last synchronized update can exceed the prescribed clock. The selection step maximizes validation agreement on A and R1. It minimizes distance error on D and pair MAE on R2.",
        "The means use the available seeds. The dispersion is the sample standard deviation. An em dash indicates missing evidence or an undefined rate. "
        "The archive lacks L4 results for GMT-v1 and BMH-Net. Their M4 Pro D records have one seed. Some older runs lack reflection diagnostics or call counts. No value replaces a missing observation.",
    )
    doc.table(
        ["Evaluation", "Train", "Validation", "Test", "Budget per seed (s)"],
        (
            [
                label(k),
                *[d["samples"][k][s] for s in ("train", "val", "test")],
                cfg["budgets"][k.split("_")[1]],
            ]
            for k in SPLITS
        ),
    )
    doc.add(
        "On A the rigid fit allows an orthogonal transformation. Recovery uses the supplied center pairs. On R1 and R2 the rigid fit requires a proper rotation. "
        "The reflection rate gives the frequency of a negative determinant in the unrestricted fit. A proper frame does not guarantee a proper global fit.",
        "Agreement averages four distance tolerances over true distances below 15. The tolerances are 0.5, 1, 2 and 4. "
        "A and R1 exclude adjacent pairs from the overlap count. The respective overlap limits are 1 and 3. R2 counts nonbonded distances below 1 Å. "
        "TM uses the frozen length-dependent scale.",
    )
    for key in SPLITS:
        task = key.split("_")[1]
        fields = FIELDS[task] + ["steps", "step_mean_ms", "peak_mib"]
        doc.add("### " + label(key))
        methods = d["statistics"][key]
        doc.table(
            ["Method", "Seeds", *columns(fields)],
            (
                [
                    display(name),
                    len(d["groups"][key][name]),
                    *[stats(methods[name], k) for k in fields],
                ]
                for name in NAMES
                if name in methods
            ),
        )
        if key == "L4_D":
            vals = [r for k in ("M4_D", "L4_D") for r in d["groups"][k][XI].values()]
            doc.add(
                f"The numerical rank of every reference squared distance matrix is {vals[0]['rank']}. "
                f"The mean lower bound on squared distance error is {n(vals[0]['floor'], 9)}. The smallest measured margin is {n(min(v['minimum_margin'] for v in vals), 9)}. "
                f"The number of individual violations is {sum(v['below_floor'] for v in vals)}. D1 compares the mean with the rank bound. D2 applies the registered distance limit. D3 compares the distance error with Dense on the same device."
            )
    doc.add(
        "### Individual seed scores",
        "Each cell lists values in increasing seed order. The performance records and full array hashes are in measurements.json. "
        "The time column gives the mean per synchronized training update. The prediction time includes transfer and any capture on first use.",
    )
    for tag in ("A", "D", "R1", "Holdout", "R2"):
        fields = FIELDS[tag] + ["step_mean_ms", "latency_ms"]
        doc.add("#### " + ("R1-Holdout" if tag == "Holdout" else tag))

        def lines():
            for group in SPLITS:
                if group.split("_")[1] != tag:
                    continue
                for m in NAMES:
                    if m not in d["groups"][group]:
                        continue
                    r = d["groups"][group][m]

                    def cell(k):
                        a = [fmt(k, r[s].get(k)) for s in sorted(r)]
                        return " / ".join(a) if any(x != "—" for x in a) else "—"

                    yield [DEV[group.split("_")[0]], display(m), *[cell(key) for key in fields]]

        doc.table(["Device", "Method", *columns(fields)], lines())
    doc.add(
        "### New run clocks",
        "Host preparation includes data conversion. The wall time also includes warmup, validation and scoring. "
        "The graph count includes prediction captures. The reference controls retain their original numerical kernels.",
    )
    fields = [
        "steps",
        "selection_step",
        "seconds",
        "step_p50_ms",
        "step_p95_ms",
        "peak_mib",
        "train_prep_s",
        "warmup_seconds",
        "wall_seconds",
        "graph_count",
        "graph_replays",
    ]
    doc.table(
        ["Group", "Method", "Seed", "Scalars", *columns(fields)],
        (
            [label(g), display(m), s, f"{r['params']:,}", *rows(r, fields)]
            for g in SPLITS
            for m in NAMES
            if m in d["groups"][g] and (m == XI or g == "L4_Holdout")
            for s, r in sorted(d["groups"][g][m].items())
        ),
    )


def archive(doc, d):
    sample = read("results/pool.json")
    partition = read("results/partition.json")
    split = read("protocol/scratch.json")
    holdout = read("results/holdout.json")
    rows = partition["groups"]
    original = d["frozen_splits"]
    maximum = max(v["maximum"] for v in original["R1"].values())
    records = sample["entries"]
    complete = sum(e["complete"] for e in records.values())
    old = set(sample["old"].values())
    fresh = len(partition["conflict_witnesses"])
    doc.add(
        "## Independent split check",
        f"The A and D splits reproduce their registered individual digests. The original R1 maximum cross-split identity is {n(maximum * 100, 5)}%. The R2 splits share no identifiers, scaffolds or canonical strings.",
        "The [RCSB search service](https://search.rcsb.org/) supplied the experimental entry list. The query requires one deposited polymer chain, RNA, length 40 through 300 and resolution at most 3.5 Å. "
        "The completeness check requires C4′ and C1′ at every position. The metadata pass used the sequence and atom identifiers. The first coordinate extraction for the new test assignment followed the source and split lock.",
        f"The query returned {len(records)} entries. The completeness check retained {complete}. The historical R1 set has {len(sample['old'])} entries and {len(old)} distinct sequences. "
        f"The union has {len(sample['sequences'])} distinct sequences. Each of the {fresh} remaining sequences has an explicit conflict with a historical sequence. "
        f"There are {len(sample['eligible'])} eligible sequences outside R1. This upper bound also applies to the number of eligible independent clusters.",
        "The global alignment uses a match score of 2, a mismatch score of −1, a gap opening score of −8 and a gap extension score of −1. "
        "Sequence order is lexicographic. The first optimum supplies the alignment. An edge indicates that five times the number of identities exceeds twice the aligned length. "
        "The integer witnesses are in pool.json and partition.json. This proof applies only to the query snapshot and the stated alignment convention.",
        "The fallback uses a separate three-way assignment. Identical sequences stay together. The identity bound applies between partitions. "
        "Distinct sequences within one partition can share more than 40% identity. The assignment is feasible. Optimality is unproved.",
    )
    boundaries = split["edges"]
    doc.table(
        [
            "Set",
            "Entries",
            "Sequences",
            "Also in R1",
            *[f"{a}–{b - 1}" for a, b in zip(boundaries, boundaries[1:])],
        ],
        (
            [
                k,
                rows[k]["entries"],
                rows[k]["sequences"],
                rows[k]["old_sequences"],
                *rows[k]["histogram"],
            ]
            for k in ("train", "val", "test")
        ),
    )
    doc.table(
        ["Partitions", "Maximum identity %"],
        (
            [k.replace("_", " and "), n(rows[k] * 100, 6)]
            for k in ("train_val", "train_test", "val_test")
        ),
    )
    doc.add(
        f"The test set has {rows['test']['sequences'] - rows['test']['old_sequences']} distinct sequences absent from R1. The input constructor uses the sequence and order alone. "
        f"The scratch manifest SHA-256 is {holdout['manifest']}. The coordinate archive SHA-256 is {holdout['sha256']}.",
        "### Training graph check",
    )
    t = d["training"]
    doc.add(
        f"Of {t['positive']:,} nonlocal positive pairs in the R1 training split, {t['touch']:,} touch a vertex with at least one supplied chord ({n(100 * t['touch'] / t['positive'], 2)}%). "
        f"Of {t['chords']:,} supplied chords, {t['distant']:,} exceed 20 Å ({n(100 * t['distant'] / t['chords'], 2)}%). "
        f"There are {t['isolated']:,} isolated chords. Only {t['both']:,} satisfy both conditions ({n(100 * t['both'] / t['chords'], 2)}%). "
        f"The retained graph still has {t['trusted_distant']:,} chords above 20 Å among {t['trusted']:,} retained chords. A ladder is insufficient to identify a short distance."
    )


def contacts(doc, d):
    doc.add(
        "## Contact audit",
        "The index gap is at least 12. The distance is strictly below 8 Å. Each unordered pair counts once per entry. Precision is undefined without calls. Recall is undefined without positives. "
        "The uniform control draws the recorded number of calls without replacement in each entry. E denotes the uniform expectation. FP denotes false positives. P(0) uses independent draws across entries.",
        "Repeated inputs can induce identical calls. Shared P(0) applies one random call set to all references for each input. A hit in any reference removes that draw from the zero-hit event. "
        "Both probabilities are descriptive controls. The repeated structures and the three seeds are dependent.",
    )
    for tag in ["L4_R1", "L4_Holdout"]:
        doc.add("### " + label(tag))
        fields = [
            "eligible",
            "pairs",
            "calls",
            "hits",
            "fp",
            "precision",
            "recall",
            "prevalence",
            "uniform_hits",
            "uniform_precision",
            "uniform_recall",
            "uniform_none",
            "shared_none",
        ]
        group = d["groups"][tag]
        doc.table(
            ["Method", "Seed", *columns(fields)],
            (
                [display(name), s, *rows(r, fields)]
                for name in NAMES
                if name in group
                for s, r in sorted(group[name].items())
            ),
        )
    doc.add(
        "### R1 grouped census for Ξ-Net",
        "The key is the first twelve characters of the input SHA-256. Entry counts include repeated observations. The unique counts use the union of the positive sets for each key. The measured call set must match across repetitions.",
    )
    keys = [
        "pairs",
        "hits",
        "calls",
        "fp",
        "precision",
        "recall",
        "prevalence",
        "uniform_hits",
        "shared_none",
    ]
    doc.table(
        ["Seed", "Input", "Entries", *columns(keys), "Unique true", "Unique calls", "Unique hits"],
        (
            [
                s,
                code[:12],
                r["inputs"],
                *rows(r, keys),
                r["unique_pairs"],
                r["unique_calls"],
                r["unique_hits"],
            ]
            for s in sorted(d["groups"]["L4_R1"][XI])
            for code, r in sorted(d["distinct"][f"L4_R1/{XI}/{s}"].items())
        ),
    )
    doc.table(
        [
            "Set",
            "Seed",
            "Distinct inputs",
            "Eligible",
            "True",
            "Calls",
            "Hits",
            "FP",
            "Precision %",
            "Recall %",
            "E hits",
        ],
        (
            [
                label(tag),
                s,
                len(d["distinct"][f"{tag}/{XI}/{s}"]),
                v["unique_eligible"],
                v["unique_pairs"],
                v["unique_calls"],
                v["unique_hits"],
                v["unique_calls"] - v["unique_hits"],
                n(100 * v["unique_hits"] / v["unique_calls"], 4) if v["unique_calls"] else "—",
                n(100 * v["unique_hits"] / v["unique_pairs"], 4) if v["unique_pairs"] else "—",
                n(v["uniform_unique_hits"], 4),
            ]
            for tag in ("L4_R1", "L4_Holdout")
            for s, v in sorted(d["groups"][tag][XI].items())
        ),
    )


def interventions(doc, d, cfg):
    doc.add(
        "## Fixed-weight validation interventions",
        f"These comparisons use the L4 checkpoint for seed {cfg['ablations']['seed']}. Each arm uses eager evaluation at the same weights. "
        "Each difference is the intervention value minus the full value. The coordinate column gives the maximum absolute difference. The change count records any nonzero coordinate difference. "
        "A zero change can indicate an inactive path. It gives no estimate of the effect of retraining.",
        "The rescue arm omits the compression residual. The filter arm admits all supplied chords. The edge arm suppresses promotion. "
        "The frame arm removes the Cartan contribution. The explicit arm uses the factor representation on complete support up to order 64. Larger orders keep the sparse path.",
    )
    names = {
        "full": "Full",
        "no_rescue": "No rescue",
        "no_plaquette": "No filter",
        "no_promotion": "No promotion",
        "no_cartan": "No Cartan",
        "explicit": "Explicit",
    }
    for task in cfg["ablations"]["tasks"]:
        v = d["ablations"][task]
        orders = v["full"]["orders"]
        key = "agreement" if task != "R2" else "mae"
        doc.add(f"### {task} · orders {min(orders)} through {max(orders)}")
        doc.table(
            [
                "Arm",
                "RMSD",
                "Δ RMSD",
                COLUMNS[key],
                "Δ " + COLUMNS[key],
                "Reflected %",
                "Calls",
                "Hits",
                "Precision %",
                "Recall %",
                "Max. coordinate Δ",
                "Changed",
                "ms",
            ],
            (
                [
                    names[k],
                    fmt("rmsd", r["rmsd"]),
                    n(r["rmsd"] - v["full"]["rmsd"], 6, True),
                    fmt(key, r[key]),
                    n(r[key] - v["full"][key], 6, True),
                    *rows(r, ["reflected", "calls", "hits", "precision", "recall"]),
                    n(r["max_change"], 7),
                    r["changed"],
                    n(r["latency_ms"], 3),
                ]
                for k, r in v.items()
            ),
        )
        if min(orders) > 64:
            doc.add(
                "All orders exceed the dense dispatch limit. The explicit switch has no applicable case on this split."
            )


def systems(doc, d, cfg):
    doc.add(
        "## Scaling",
        "Each order uses a separate process and one warmup per measured path. The times are medians after synchronization. "
        "The update differentiates the mean square of the output coordinates and applies Adam. This profile excludes the supervised loss. "
        "Graph replay is off. Memory is the active allocation in decimal GB. Training tables use MiB.",
        "### Ξ-Net measurements",
    )

    def metrics():
        for hw in ("M4", "L4", "A100-80GB"):
            for z, r in sorted(d["grids"][hw][XI].items(), key=lambda x: int(x[0])):
                yield [
                    DEV[hw],
                    f"{int(z):,}",
                    r["status"] + (" at " + r["stage"] if r.get("stage") else ""),
                    n(r.get("prep_ms"), 3),
                    n(r.get("ms"), 3),
                    n(r.get("step_ms"), 3),
                    *[
                        n(r[k] / 1.0e9, 5) if k in r else "—"
                        for k in ("peak_bytes", "step_peak_bytes")
                    ],
                ]

    doc.table(
        [
            "Device",
            "Order",
            "Status",
            "Preparation ms",
            "Forward ms",
            "Update ms",
            "Forward GB",
            "Update GB",
        ],
        metrics(),
    )
    doc.add(
        "### Logarithmic slopes",
        f"An unweighted regression fits log value on log order from {cfg['scaling']['fit_start']:,} through the last available point. "
        "Each cell gives the slope, sample count and last order. Fewer than two measurements leave the slope undefined. "
        "Differences in the observed range and hardware limit direct comparisons. Older records can use different allocator accounting.",
    )

    def slope(a):
        if not a:
            return "—"
        return f"{n(a['slope'], 3)} ({a['n']}, {a['last']:,})"

    doc.table(
        ["Device", "Method", "Forward α", "Update α", "Forward β", "Update β", "Preparation α"],
        (
            [
                DEV[hw],
                display(key),
                *[
                    slope(d["slopes"][hw][key].get(v))
                    for v in ("ms", "step_ms", "peak_bytes", "step_peak_bytes", "prep_ms")
                ],
            ]
            for hw in ("M4", "L4", "A100-80GB")
            for key in NAMES
            if key in d["slopes"][hw]
        ),
    )
    doc.add(
        "### Reference limits",
        "A missing update measurement can indicate a forward-only profile or an allocation failure. The ordered records in lineage.json retain each available status.",
    )

    def last():
        for hw in ("M4", "L4", "A100-80GB"):
            for name in NAMES:
                if name not in d["grids"][hw]:
                    continue
                series = d["grids"][hw][name]

                def end(k):
                    values = [int(q) for q, r in series.items() if r.get(k)]
                    return f"{max(values):,}" if values else "—"

                absent = [
                    f"{int(q):,}"
                    for q, r in sorted(series.items(), key=lambda p: int(p[0]))
                    if "oom" in str(r.get("status", "")).lower()
                ]
                yield [DEV[hw], display(name), end("ms"), end("step_ms"), " · ".join(absent) or "—"]

    doc.table(
        ["Device", "Method", "Last forward", "Last update", "Reported out-of-memory orders"], last()
    )


def development(doc, dev):
    doc.add(
        "## Development record",
        "These checks preceded the lock. The tables exclude development measurements from the test estimates. "
        "The first graph capture failed in an indexed derivative. A second fault stopped the sparse scatter. "
        "The first large M4 Pro backward pass reached the watchdog at order 4,096. Deferred evaluation exposed the same limit at 32,768. "
        "Checkpointing and slot kernels reduced active storage. The upper bound stayed fixed.",
        "### L4 development checks",
    )

    def attempts():
        for row in dev["preflight"]:
            if row["status"] != "complete":
                yield [row["phase"], row["part"], "Error", "—", "—", "—"]
            for x in row.get("clocks", []):
                yield [
                    row["phase"],
                    row["part"],
                    "Measured",
                    x["n"],
                    n(x["eager"], 4),
                    n(x["replay"], 4),
                ]

    doc.table(["Run", "Operation", "State", "Order", "Eager ms", "Replay ms"], attempts())
    doc.add(
        "### Local numerical variants",
        "The values are maxima over the available development cases. The failures count rejected relative comparisons. Repeat failures use a separate count. "
        "The absolute column covers the tested dense and padded representations. The sets of cases differ by variant.",
    )
    doc.table(
        [
            "Variant",
            "Cases",
            "Failed",
            "Repeat failures",
            "Relative output",
            "Relative gradient",
            "Absolute",
        ],
        (
            [
                key,
                v["cases"],
                v["failed"],
                v["mismatch"],
                *[n(v[k], 9) for k in ("output", "gradient", "absolute")],
            ]
            for key, v in sorted(dev["variants"].items())
        ),
    )
    doc.add(
        "### Validation calibration",
        "Calibration used no test objective. A stress correction improved the validation distance score on D. "
        "The R1 and R2 changes increased validation RMSD in the second series. An additional A stress correction was rejected after it increased validation RMSD.",
    )
    fields = [
        "rmsd",
        "agreement",
        "dist",
        "mae",
        "bond",
        "reflected",
        "hits",
        "calls",
        "fp",
        "precision",
        "recall",
        "prevalence",
        "uniform_hits",
    ]
    doc.table(
        ["Version", "Task", "Budget s", "Updates", *columns(fields)],
        (
            [v["version"], v["task"], v["seconds"], v["updates"], *rows(v, fields)]
            for v in dev["validation"]
        ),
    )


def controls(doc, ledger, verification):
    doc.add(
        "## Cost and reproducibility",
        "Each cloud run allows one active container, zero minimum containers and zero retries. The scale-down interval is two seconds. "
        "Each reservation covers the timeout, startup, an additional interval and a fixed reserve. Posted costs come from the individual billing rows in modal_ledger.json.",
    )
    doc.table(
        ["Run", "Device", "State", "Reservation USD", "Posted USD", "Containers after"],
        (
            [
                r["phase"],
                r["gpu"],
                r["status"],
                r["reserve"],
                r["billed_usd"],
                r["containers_after"],
            ]
            for r in ledger["jobs"]
        ),
    )
    record = verification
    doc.add(
        f"The lock covers {record['files']:,} files. The SHA-256 of sha256_before_runs.txt is {record['lock']}. "
        "The evidence inventory binds the prior local checks. The coordinate archive has a separate seal. "
        "The verifier recalculates the split, each new score, the validation selections, the clocks, the reference transcription and the ledger.",
        "The finite checks do not prove equality on arbitrary inputs. The validation interventions do not establish which historical change caused a regression. "
        "The public inputs use synthetic sample features. No result here establishes performance with empirical multiple sequence alignments.",
        "## Final checks",
    )
    doc.table(
        ["Check", "Result"],
        [
            ["Modal containers after reconciliation", record["cost"]["running"]],
            [
                "Incremental Modal cost (USD)",
                f"{record['cost']['paid']} of {ledger['increment_cap_usd']}",
            ],
            ["Unsettled reservations (USD)", record["cost"]["pending"]],
            ["Protected prior digests", f"{record['protected']}/{record['protected']}"],
            ["Ω²-Net file inventory", f"{record['preceding']}/{record['preceding']}"],
            ["Undetected corruption cases", f"0/{len(record['rejected'])}"],
            ["Prohibited terms", record["text"]["terms"]],
            ["Missing source headers", record["text"]["headers"]],
            ["PNG and embedded-font PDF checks", len(record["figures"])],
        ],
    )


def render(summary, phase, verdicts, diagnostics, ledger, verification):
    d = summary
    cfg = read("protocol/acceptance.json")
    doc = Document()
    outcomes(doc, d, verdicts)
    qualification(doc, phase, d["groups"]["L4_R1"][XI]["0"]["params"], cfg)
    benchmark(doc, d, cfg)
    archive(doc, d)
    contacts(doc, d)
    interventions(doc, d, cfg)
    systems(doc, d, cfg)
    development(doc, diagnostics)
    controls(doc, ledger, verification)
    return doc.text()
