"""Produce the publication tables from the checked JSON evidence."""

import argparse
import math
from pathlib import Path

from collect import PLAN, ROOT, TRAINING, collect, read, require, write
from decisions import FIELDS, LOWER, archived, derive

METRIC = {
    "rmsd": "RMSD",
    "dist": "Distance error",
    "sq": "Squared-distance error",
    "agreement": "Agreement",
    "tm": "TM score",
    "mae": "Pair MAE",
    "bond": "Bond MAE",
    "contacts": "Recall",
    "overlap": "Overlap (%)",
    "step_mean_ms": "Training step (ms)",
}
DEVICE = {"CPU": "CPU", "M4": "M4 Pro", "L4": "L4", "A100": "A100 80 GB"}
MIB = 2**20


def number(x, dec=4):
    if x is None:
        return "—"
    if x == 0:
        return "0"
    if abs(x) < 10 ** (-dec) or abs(x) < 0.001:
        return f"{x:.{max(0, 3 - math.floor(math.log10(abs(x))))}f}"
    return f"{x:,.{dec}f}"


def stats(q, dec=4):
    if q["mean"] is None:
        return "—"
    return number(q["mean"], dec) + " ± " + number(q["sd"], dec)


def yes(ok):
    return "PASS" if ok else "FAIL"


def pairs(xs):
    return ", ".join(str(x) for x in xs)


def integer(x):
    return f"{int(x):,}"


def elapsed(t):
    return number(t, 2)


def label(name):
    return {"Omega-Net": "Ω-Net", "Dense": "Dense Pairformer"}.get(name, name)


def clean(text):
    return (
        str(text)
        .replace("Falsifier: ", "Falsifier · ")
        .replace("|", r"\|")
        .replace("; ", ", ")
        .replace("\n", " ")
    )


class Document:
    def __init__(self):
        self.lines = []

    def add(self, *lines):
        self.lines.extend(lines)
        self.lines.append("")

    def table(self, headers, rows):
        def row(values):
            values = list(values)
            require(len(values) == len(headers), "table width")
            return "| " + " | ".join(clean(x) for x in values) + " |"

        self.add(row(headers), row(["---"] * len(headers)), *(row(r) for r in rows))

    def __str__(self):
        return "\n".join(self.lines).rstrip() + "\n"


def compare_section(doc, s, decisions, base, spec, design, public):
    nruns = len(spec["training"]["seeds"])
    models = spec["publication"]["controls"]
    doc.add("## Test results")
    doc.add(
        f"Each entry gives the arithmetic mean and sample standard deviation over {nruns} seeds. "
        "Each seed uses the same test split. The archived controls use the same device, split, training time and score definition. "
        "The objective, prior information, optimizer implementation and number of updates can differ. The measurements do not isolate an architectural effect."
    )
    doc.add(
        "A permits reflection. R1 and R2 require a proper rotation. Public lengths are in ångströms. "
        "The overlap column gives a percentage. Agreement and recall are fractions. "
        "The arrows show the preferred directions. The original metric definitions are in `protocol/design.json`."
    )
    doc.add(
        "A and D use generated inputs. R1 uses single-chain C4′ coordinates from RCSB PDB. "
        "R2 uses QM9 conformations. The assignments are in `pdb_rna_splits.json` and `mol3d_splits.json`. "
        f"The maximum R1 identity across splits was {public['identity_max']:.4%}. "
        "The identity calculation divides identical columns by the global alignment length. "
        "R1 includes the sequence and a random field generated from the input graph. "
        "No multiple sequence alignment enters the model."
    )
    summary = []
    for key in TRAINING:
        if key not in s["runs"]:
            continue
        run = s["runs"][key]
        counts = run["sample_count"]
        group = key.replace("_", " / ")
        summary.append(
            [
                group,
                *[integer(counts[k]) for k in ("train", "val", "test")],
                f"{integer(run['minimum_order'])}–{integer(run['maximum_order'])}",
                integer(spec["training"]["budgets_s"][run["task"]]),
                spec["training"]["selection"][run["task"]],
            ]
        )
    if summary:
        doc.table(
            ["Set", "Train", "Validation", "Test", "Test order", "s per seed", "Selection"], summary
        )
    for key in TRAINING:
        if key not in s["runs"]:
            continue
        run = s["runs"][key]
        task = run["task"]
        title = f"{DEVICE[run['device']]} / {task}"
        doc.add("### " + title)
        columns = FIELDS[task]
        rows = []
        for model in [*models, "Omega-Net"]:
            m = run["metrics"] if model == "Omega-Net" else base[key][model]
            params = run["params"] if model == "Omega-Net" else m["params"]
            rows.append([label(model), integer(params), *(stats(m[f]) for f in columns)])
        doc.table(
            ["Model", "Parameters", *[METRIC[f] + (" ↓" if f in LOWER else " ↑") for f in columns]],
            rows,
        )
        doc.add(
            "A strict win requires a better unrounded mean. A tie fails this comparison. "
            "The count in parentheses gives the number of matching seed indices with a better result. "
            "These counts do not measure statistical significance."
        )
        doc.table(
            ["Ω-Net vs", *(METRIC[f] for f in columns)],
            [
                [
                    label(model),
                    *(
                        f"{yes(vals[f]['better'])} ({vals[f]['seed_wins']}/{nruns})"
                        if not vals[f]["tied"]
                        else "FAIL (tie)"
                        for f in columns
                    ),
                ]
                for model, vals in decisions["comparisons"][key].items()
            ],
        )
        if task == "D":
            floors = design["thresholds"]["floors"]
            margins = run["metrics"]["minimum_margin"]["values"]
            misses = run["metrics"]["below_floor"]["values"]
            doc.add(
                f"The smallest per-case difference between the observed squared-distance error and its rank bound was {number(min(margins), 6)}. "
                f"The number of violations across all cases and seeds was {integer(sum(misses))}."
            )
            doc.add(
                f"The target squared distances have rank {integer(floors['rank_sq'])}. "
                f"The mean lower bound on squared-distance error is {number(floors['rigorous_sq_floor'], 6)}. "
                f"The numerical stress reference for distance error is {number(floors['smacof_dist'], 6)}. "
                f"The proximity test uses a factor of {number(design['thresholds']['near'], 2)}. "
                "The reference has no certificate of global optimality. The lower bound applies to squared distances only."
            )
    if "L4_R1" in s["runs"]:
        r = s["runs"]["L4_R1"]["metrics"]
        doc.add("### R1 contact counts")
        import re

        cut, sep = re.search(
            r"recall at ([\d.]+) A and separation >=(\d+)", design["metrics"]["R1"]
        ).groups()
        doc.add(
            f"A contact requires a distance below {cut} Å and an index separation of at least {sep}. "
            "Each eligible unordered pair enters the count once per seed. The seed evaluations reuse the same targets. "
            "A dash indicates undefined precision when the predicted set is empty."
        )
        columns = (
            "eligible",
            "pairs",
            "called",
            "hits",
            "false_positive",
            "false_negative",
            "contacts",
            "precision",
            "base_rate",
        )
        doc.table(
            [
                "Seed",
                "Eligible",
                "Positives",
                "Predicted",
                "Hits",
                "False positive",
                "Missed",
                "Recall",
                "Precision",
                "Prevalence",
            ],
            [
                [
                    i,
                    *[
                        integer(r[k]["values"][i])
                        if k in columns[:6]
                        else number(r[k]["values"][i], 6)
                        for k in columns
                    ],
                ]
                for i in spec["training"]["seeds"]
            ],
        )
        positives = s["certificate"]["tasks"]["R1"]["contacts"]["cases_with_positives"]
        doc.add(
            f"Only {positives} test cases contain positive pairs. "
            "The descriptive control holds the number of predictions in each case fixed. "
            "It assumes uniform sampling without replacement from that case. Its expected hit count equals the sum of predictions times the positive fraction in each case. "
            "The zero-hit probability assumes independent case draws. This calculation does not test a predeclared hypothesis."
        )
        doc.table(
            [
                "Seed",
                "Cases with predictions",
                "Cases with hits",
                "Hits",
                "Expected uniform hits",
                "Probability of zero",
            ],
            [
                [
                    i,
                    integer(r["cases_called"]["values"][i]),
                    integer(r["cases_hit"]["values"][i]),
                    integer(r["hits"]["values"][i]),
                    number(r["uniform_hits"]["values"][i], 3),
                    number(r["uniform_none"]["values"][i], 4),
                ]
                for i in spec["training"]["seeds"]
            ],
        )
        if all(base["L4_R1"][name]["contacts"]["mean"] == 0 for name in models):
            doc.add(
                f"Every archived control recovered zero of the {integer(r['pairs']['values'][0])} positives. "
                "The archived summary gives recall only. It cannot establish the number of calls or precision for those controls."
            )
        calls = sum(r["called"]["values"])
        hits = sum(r["hits"]["values"])
        if calls:
            doc.add(
                f"Across repeated predictions, {integer(hits)} of {integer(calls)} calls were correct. "
                f"The pooled precision was {hits / calls:.4%}. The positive fraction was {r['base_rate']['mean']:.4%}. "
                "The repeated calls are dependent. These counts do not establish recovery on a new split."
            )
        else:
            doc.add("The model made no calls. The contact objective remains unresolved.")
        if s.get("repeated_inputs"):
            input_section(doc, s["repeated_inputs"])
    if s["runs"]:
        doc.add("### Effect of the rotation constraint")
        doc.add(
            "The unrestricted fit permits a reflection. The last column gives the mean fraction of cases in which the unrestricted solution used a reflection. "
            "The fit measures a property of the reported coordinates. It does not identify a causal failure mechanism."
        )
        doc.table(
            ["Set", "Official RMSD", "Unrestricted RMSD", "Reflected fraction"],
            [
                [
                    k,
                    stats(v["metrics"]["rmsd"]),
                    stats(v["metrics"]["orthogonal_rmsd"]),
                    stats(v["metrics"]["reflected"]),
                ]
                for k, v in s["runs"].items()
                if v["task"] != "D"
            ],
        )


def input_section(doc, study):
    doc.add("### Repeated inputs and order ranges")
    groups = study["groups"]
    splits = study["splits"]
    totals = study["totals"]
    largest = max(groups, key=lambda g: g["positive"])
    doc.add(
        "This analysis followed the test runs. An input group contains byte-identical feature, field and edge arrays with the same shapes and types. "
        "These groups also match the groups of identical sequences. The reference coordinates can differ within one group. "
        "The official scores keep every case."
    )
    doc.table(
        ["R1 split", "Structures", "Distinct inputs", "Order range", "Dense", "Sparse"],
        [
            [
                name,
                integer(r["count"]),
                integer(r["unique"]),
                "–".join(map(integer, r["orders"])),
                integer(r["dense"]),
                integer(r["count"] - r["dense"]),
            ]
            for name, r in (
                ("Training", splits["train"]),
                ("Validation", splits["val"]),
                ("Test", splits["test"]),
            )
        ],
    )
    if splits["val"]["dense"] == 0 and splits["test"]["dense"] == splits["test"]["count"]:
        doc.add(
            "Each validation case used the sparse representation. Each test case used the dense representation. "
            "Thus validation selected the checkpoint on a different range of orders and a different representation. "
            "This comparison cannot separate these effects."
        )
    doc.add(
        f"The test set has {integer(totals['eligible'])} distinct combinations of input and eligible index pair. "
        f"At least one structure has a positive label for {integer(totals['union'])} combinations. "
        f"The largest positive group contributes {integer(largest['positive'])} of {integer(totals['positive'])} positive observations "
        f"from {integer(largest['union'])} pairs across {integer(len(largest['members']))} structures."
    )
    doc.table(
        [
            "Group",
            "Structures",
            "Order",
            "Eligible pairs",
            "Positive observations",
            "Positive in any",
            "Positive in all",
            "Conflicts",
        ],
        [
            [
                i,
                len(g["members"]),
                g["order"],
                integer(g["eligible"]),
                g["positive"],
                g["union"],
                g["common"],
                g["conflict"],
            ]
            for i, g in enumerate(groups, 1)
        ],
    )
    doc.add(
        f"For a deterministic binary prediction, identical inputs must receive the same label for each pair. "
        f"The minimum error count over all such assignments is {integer(totals['minimum_errors'])}. "
        f"With zero false calls, an assignment can recover at most {integer(totals['hits_at_zero_false_calls'])} positive observations. "
        f"Full recall requires at least {integer(totals['calls_at_full_recall'])} calls. "
        "These exact limits use the observed labels. They impose no three-dimensional feasibility constraint."
    )
    doc.add(
        "A second uniform control selects a subset once per distinct input. The same subset applies to all structures in the group. "
        "Selection is independent across groups. The observed number of calls agrees within every group. "
        "Equal counts alone cannot establish equal predicted sets. The probability below applies only to the stated sampling rule."
    )
    doc.table(
        [
            "Study",
            "Seed",
            "Selected pairs across inputs",
            "Calls across structures",
            "Actual hits",
            "Expected hits",
            "Probability of zero",
        ],
        [
            [
                label,
                row["seed"],
                integer(row["draws"]),
                integer(row["predicted"]),
                integer(row["observed"]),
                number(row["expected"], 3),
                number(row["none"], 4),
            ]
            for key, label in (("primary", "Primary"), ("range", "Range change"))
            for row in study["controls"][key]
        ],
    )
    doc.add(
        "The [input census](results/r1_inputs.json) gives case indices and label pattern counts. "
        "The [mathematical specification](MATHEMATICS.md#repeated-inputs) gives the counting argument. "
        "Neither control estimates the probability of success on unseen inputs."
    )


def small_training(s, spec):
    n = min(spec["systems"]["small_N"])
    detail = [v["timings"]["by_order"][str(n)] for v in s["runs"]["L4_R2"]["seeds"]]
    mean = math.fsum(item["mean_ms"] for item in detail) / len(detail)
    return n, detail, mean


def training(doc, s, spec, base):
    if not s["runs"]:
        return
    doc.add("## Training and selection")
    doc.add(
        "The clock starts after preparation and input synchronization. It includes the forward pass, derivatives, optimizer, moving average and output synchronization. "
        "The last update can cross the time limit. Validation and input preparation are outside the training clock. "
        "The run time includes preparation, validation, omissions and test scoring after initialization. "
        "The first best validation checkpoint determines the weights. The test score has no role in selection."
    )
    doc.add(
        "The original KBC-Net prediction time on R1 was "
        f"{elapsed(base['L4_R1']['KBC-Net']['latency_ms']['mean'])} ms. "
        f"The training time per update was {elapsed(base['L4_R1']['KBC-Net']['step_mean_ms']['mean'])} ms. "
        "The speed ratio uses training seconds divided by steps for each seed. The ratio compares the means of those seed averages. "
        "Graph capture and replay use matching buffer shapes on CUDA for A, D and R2. R1 uses ordinary execution."
    )
    rows = []
    for key, run in s["runs"].items():
        m = run["metrics"]
        ref = base[key]["KBC-Net"]
        rows.append(
            [
                key,
                stats(m["step_mean_ms"], 2),
                stats(ref["step_mean_ms"], 2),
                number(ref["step_mean_ms"]["mean"] / m["step_mean_ms"]["mean"], 2),
                stats(m["peak_mib"], 2),
                stats(ref["peak_mib"], 2),
                number(ref["peak_mib"]["mean"] / m["peak_mib"]["mean"], 2),
            ]
        )
    doc.table(
        [
            "Set",
            "Ω step (ms)",
            "KBC step (ms)",
            "Speed ratio",
            "Ω peak (MiB)",
            "KBC peak (MiB)",
            "Peak ratio",
        ],
        rows,
    )
    doc.add(
        "The peak gives the maximum allocation during training and validation. CUDA reserved memory appears separately below. "
        "The system comparison includes changes to data residency and optimizer execution. It does not measure the effect of integer reversal alone. "
        "The A memory target applies to the complete mixed-order training run."
    )
    rows = []
    for k, r in s["runs"].items():
        m = r["metrics"]
        for i in spec["training"]["seeds"]:

            def value(field, idx=i, metrics=m):
                return metrics[field]["values"][idx] if field in metrics else None

            rows.append(
                [
                    k,
                    i,
                    integer(value("steps")),
                    integer(value("best_step")),
                    *[
                        elapsed(value(f))
                        for f in (
                            "seconds",
                            "prep_seconds",
                            "wall_seconds",
                            "step_mean_ms",
                            "step_p50_ms",
                            "step_p95_ms",
                        )
                    ],
                    integer(value("graph_replays")),
                    number(value("peak_mib"), 2),
                    number(value("reserved_mib"), 2),
                ]
            )
    doc.table(
        [
            "Set",
            "Seed",
            "Updates",
            "Selected",
            "Train s",
            "Prep s",
            "Run s",
            "Mean ms",
            "P50 ms",
            "P95 ms",
            "Replays",
            "Peak MiB",
            "Reserved MiB",
        ],
        rows,
    )
    doc.add("### Prediction and data preparation")
    doc.add(
        "A uses the largest test order for latency. The other sets use every test example. "
        "Preparation gives the mean over the entire test set. D has no archived latency in the comparison table."
    )
    doc.table(
        ["Set", "Preparation (ms)", "Ω prediction (ms)", "KBC prediction (ms)"],
        [
            [
                k,
                stats(v["metrics"]["prep_ms"], 3),
                stats(v["metrics"]["latency_ms"], 3),
                stats(base[k]["KBC-Net"]["latency_ms"], 3)
                if "latency_ms" in base[k]["KBC-Net"]
                else "—",
            ]
            for k, v in s["runs"].items()
        ],
    )
    if "L4_R2" in s["runs"]:
        probes = spec["systems"]
        n, detail, step_mean = small_training(s, spec)
        doc.add("### Observed small-order training steps")
        doc.add(
            f"The mean of the per-seed R2 step times at exactly {n} vertices was {number(step_mean, 4)} ms. "
            f"The tighter {probes['step20_ms_strict']} ms target gave {yes(step_mean < probes['step20_ms_strict'])}. "
            "These steps use the complete training objective. The fixed-input probe uses a different objective."
        )
        doc.table(
            ["Seed", "Order", "Sampled updates", "Mean ms", "P50 ms", "P95 ms"],
            [
                [
                    i,
                    n,
                    integer(row["count"]),
                    number(row["mean_ms"]),
                    number(row["p50_ms"]),
                    number(row["p95_ms"]),
                ]
                for i, row in enumerate(detail)
            ],
        )
    doc.add("### Scores by seed")
    for task, fields in FIELDS.items():
        rows = []
        for key, run in s["runs"].items():
            if task != run["task"]:
                continue
            for i in spec["training"]["seeds"]:
                rows.append([key, i, *[number(run["metrics"][f]["values"][i], 6) for f in fields]])
        if rows:
            doc.table(["Set", "Seed", *[METRIC[f] for f in fields]], rows)
    doc.add("### Validation with fixed weights")
    if "L4_R1" in s["runs"]:
        count = s["certificate"]["tasks"]["R1"]["splits"]
        doc.table(
            ["R1 split", "Orders", "Cases", "Dense cases", "Sparse cases"],
            [
                [
                    name,
                    f"{v['orders'][0]}–{v['orders'][1]}",
                    v["count"],
                    v["dense"],
                    v["count"] - v["dense"],
                ]
                for name, v in count.items()
            ],
        )
        r1 = s["runs"]["L4_R1"]
        doc.add(
            f"Mean R1 recall was {r1['validation_controls']['full']['contacts']['mean']:.3%} on validation "
            f"and {r1['metrics']['contacts']['mean']:.3%} on test. "
            "All validation cases use the sparse branch. All test cases use the dense branch. "
            "This split changes both order and representation. It cannot isolate either effect."
        )
    doc.add(
        "Each omission disables one component during validation. No weights change. The full model supplies the test output. "
        "The span screen applies to A only. D has no omission series. These comparisons do not predict the result of training a reduced model."
    )
    for key, run in s["runs"].items():
        val = run["validation_controls"]
        if not val:
            continue
        fields = FIELDS[run["task"]]
        rows = []
        for mode, values in val.items():
            name = "Full" if mode == "full" else "Omit " + mode.removeprefix("omit_")
            rows.append([key, name, *[stats(values[f]) for f in fields]])
        doc.table(["Set", "Setting", *[METRIC[f] for f in fields]], rows)
    doc.add(
        "The A input screen uses correlations between spans of observations. D uses the known projection scale and noise variance. "
        "R2 uses all supplied edges and element radii for nonadjacent pairs. R1 uses additional input-derived hypotheses. "
        "The methods differ in these priors and in supervision. The comparison measures the complete methods."
    )


def parity_section(doc, s, spec):
    config = spec["parity"]
    doc.add("## Numerical reproducibility")
    doc.add(
        f"The primary set uses the first A validation case per order with seed {s['primary']['M4']['seed']}. "
        f"The challenge set uses the second validation case per order with seed {s['challenge']['M4']['seed']}. "
        f"Each case has {integer(config['repeats'])} evaluations with identical inputs and initial weights. "
        "The primary inputs participated in development. The challenge set tests the locked implementation on separate examples."
    )
    doc.add(
        "Each tensor error equals the maximum absolute difference divided by the maximum absolute M4 Pro reference entry. "
        "A zero reference requires exact equality. All discrete index and mask entries must agree. "
        f"The error for every tensor must be below {config['relative_error_strict']:.1g}. "
        "The output group includes the objective. The derivative group includes all parameter tensors."
    )
    counts = next(iter(s["primary"]["M4"]["rows"].values()))
    doc.add(
        f"Each comparison contains {counts['output_count']} output arrays and {counts['gradient_count']} parameter derivatives. "
        "The repeat test compares bytes within one execution path. Agreement to tolerance across devices does not imply byte equality."
    )
    for cohort in ("primary", "challenge"):
        rows = []
        for hw, run in s[cohort].items():
            for n, r in run["rows"].items():
                cross = "strict" in r
                rows.append(
                    [
                        DEVICE[hw],
                        integer(n),
                        yes(r["identical"]),
                        number(r["max_repeat"], 7),
                        number(r.get("max_output"), 7),
                        r.get("worst_output", "—"),
                        number(r.get("max_gradient"), 7),
                        r.get("worst_gradient", "—"),
                        yes(r["index_equal"]) if cross else "—",
                        ("yes" if r["cross_identical"] else "no") if cross else "—",
                        yes(r["strict"]) if cross else "reference",
                    ]
                )
        doc.add("### " + cohort.title())
        doc.table(
            [
                "Device",
                "Order",
                "Repeat bytes",
                "Repeat gradient",
                "Output",
                "Tensor",
                "Gradient",
                "Parameter",
                "Indices",
                "Same bytes across devices",
                "Strict",
            ],
            rows,
        )
    doc.add(
        "These measurements concern the stated inputs, implementations and weights. They give no bound for other inputs or trained weights. "
        "The shared fixed-point grid loses small terms. Reversal is exact for encoded states when the increments are reproducible and no overflow occurs. "
        "The full-range accumulator is an independent control. The real-valued shear proof requires a fixed drive."
    )


def scaling_section(doc, s, spec):
    p = spec["systems"]
    doc.add("## Hardware measurements")
    doc.add(
        "The order probes use a single resident input and a coordinate mean-square loss. The optimizer probe includes differentiation and an update. "
        "This loss omits the all-pairs supervision in training. Each timing follows a warm-up. "
        "The ordinary path includes host dispatch. The CUDA graph path excludes graph capture, input replacement and preparation. "
        "Only the full training records measure updates with the task loss."
    )
    rows = []
    for hw, system in s["systems"].items():
        for n, b in system["small"].items():
            a = b["live"]
            rows.append(
                [
                    DEVICE[hw],
                    n,
                    "Ordinary",
                    elapsed(a["ms"]),
                    elapsed(a["step_ms"]),
                    len(a["step_times_ms"]),
                    number(a["step_peak_bytes"] / MIB, 2),
                ]
            )
            if "replay" in b:
                a = b["replay"]
                rows.append(
                    [
                        DEVICE[hw],
                        n,
                        "Graph",
                        elapsed(a["forward"]["median_ms"]),
                        elapsed(a["step"]["median_ms"]),
                        len(a["step"]["times_ms"]),
                        number(a["step"]["peak_bytes"] / MIB, 2),
                    ]
                )
    doc.table(
        ["Device", "Order", "Execution", "Forward ms", "Step ms", "Steps", "Step peak MiB"], rows
    )
    doc.add("### Saved state and reconstruction")
    doc.add(
        "The comparison changes the storage and recomputation policy at a fixed order. "
        "A ratio above one indicates a smaller allocation for reconstruction. The peak covers the optimizer probe only."
    )
    rows = []
    for hw, system in s["systems"].items():
        a = system["rows"][0]
        b = system["tape"]
        rows.append(
            [
                DEVICE[hw],
                integer(a["N"]),
                number(a["step_peak_bytes"] / MIB, 2),
                number(b["step_peak_bytes"] / MIB, 2),
                number(system["tape_ratio"], 3),
                elapsed(a["step_ms"]),
                elapsed(b["step_ms"]),
            ]
        )
    doc.table(
        [
            "Device",
            "Order",
            "Reconstruct MiB",
            "Full tape MiB",
            "Ratio",
            "Reconstruct ms",
            "Full tape ms",
        ],
        rows,
    )
    doc.add("### Scaling")
    doc.add(
        f"Each slope uses ordinary least squares on log measurements against log order for N ≥ {integer(p['fit_min'])}. "
        "The table gives the slope, the coefficient of determination and the number of measured orders. "
        "A dash indicates insufficient measurements. Missing steps have no effect on a completed forward measurement."
    )
    fields = {
        "ms": "Forward α",
        "peak_bytes": "Peak β",
        "prep_ms": "Preparation α",
        "step_ms": "Step α",
        "step_peak_bytes": "Step peak β",
    }
    rows = []
    for hw, system in s["systems"].items():
        for field, title in fields.items():
            fit = system["fits"][field]
            if fit is None:
                rows.append([DEVICE[hw], title, "—", "—", "—", "—"])
                continue
            orders = fit["orders"]
            rows.append(
                [
                    DEVICE[hw],
                    title,
                    number(fit["slope"]),
                    number(fit["r2"]),
                    len(orders),
                    f"{integer(min(orders))}–{integer(max(orders))}",
                ]
            )
    doc.table(["Device", "Quantity", "Slope", "R²", "Count", "Order range"], rows)
    doc.add(
        f"The local memory limit was {p['max_apple_bytes'] / 1e9:g} GB. The MLX cache limit was {p['cache_bytes'] / 1e9:g} GB. "
        f"The watchdog period was {p['watchdog_s'] * 1000:g} ms. The final A100 order had a {p['ceiling_GB']:g} GB ceiling. "
        "A preflight limit means that the step did not start. OOM indicates an allocation failure during the stated phase. "
        "The peak columns give allocated memory. The CUDA reserve column gives the allocator reserve during a completed step."
    )
    rows = []
    for hw, system in s["systems"].items():
        for r in system["rows"]:

            def gb(key, row=r):
                return number(row[key] / 1e9, 3) if row.get(key) is not None else "—"

            rows.append(
                [
                    DEVICE[hw],
                    integer(r["N"]),
                    elapsed(r["prep_ms"]),
                    elapsed(r["ms"]),
                    gb("peak_bytes"),
                    elapsed(r.get("step_ms")),
                    gb("step_peak_bytes"),
                    gb("step_reserved_bytes"),
                    r.get("stage", "") + " " + r["status"],
                ]
            )
    doc.table(
        [
            "Device",
            "Order",
            "Prep ms",
            "Forward ms",
            "Peak GB",
            "Step ms",
            "Step peak GB",
            "Reserve GB",
            "Status",
        ],
        rows,
    )
    doc.add(
        "The scaling probes use the archived generated inputs. The controls in `protocol/scaling.json` have separate timing records. "
        "The largest completed forward pass gives no guarantee that a full training run fits at that order. "
        "The fitted powers describe the measured range only."
    )


def history_section(doc, history):
    old = history["parity"]
    approved = history["revised"]
    doc.add("## KBC-Net reference checks")
    doc.add(
        "These checks belong to the earlier KBC-Net evaluation. The locked comparison uses the later symmetric reference runs. "
        "In particular, the reference for the original A decisions differs from the later Dense runs."
    )
    doc.add(
        f"The original FP32 threshold was {history['original']:g} for both forward and gradient errors. "
        f"The CUDA suite passed {history['invariants']}/{approved['invariants']} invariants. "
        f"The approved revision requires pair error below {approved['pair']:g}, coordinate and full distance error below {approved['forward']:g}, "
        "and disclosure of the cross-device and repeated MLX derivatives."
    )
    rows = []
    for n, r in old.items():
        rows.append(
            [
                n,
                number(r["pair"], 7),
                number(r["forward"], 7),
                number(r["pivot"], 7),
                number(r["gradient"], 7),
                pairs(number(x, 7) for x in r["repeats"]),
                number(max(r["floor"]), 7),
                yes(r["original"]),
                yes(r["revised"]),
            ]
        )
    doc.table(
        [
            "Order",
            "Pair max",
            "Coordinate / distance max",
            "Pivot inverse",
            "Gradient max",
            "MLX repeats",
            "Largest witness bound",
            "Original",
            "Revised",
        ],
        rows,
    )
    doc.add(
        "The solver control holds the pair inputs fixed. Rounding in the FP32 pivot inverse changes the resulting coordinates. "
        "The original derivative tolerance is smaller than the observed repeat discrepancy. "
        "For two reference arrays the norm of their difference divided by the sum of their norms bounds the common relative error from below. "
        "The witness rules out a simultaneous match to both recorded references at the original threshold. "
        "It gives no universal impossibility result for FP32 arithmetic. The revision does not certify gradient equality."
    )
    items = history["verdicts"]
    doc.add(
        f"### Original KBC-Net decisions · {history['passed']} PASS · {len(items) - history['passed']} FAIL"
    )
    doc.table(
        ["ID", "Criterion", "Required", "Recorded", "Verdict"],
        [[r["key"], r["label"], r["limit"], r["value"], yes(r["passed"])] for r in items],
    )


def fitted_section(doc, s):
    data = s["fitted"]
    if data is None:
        return
    doc.add("## Separate comparison after training")
    doc.add(
        f"A separate M4 Pro fit used seed {data['seed']} on A for {elapsed(data['seconds'])} training seconds. "
        f"The validation rule selected update {integer(data['selection']['step'])} of {integer(data['steps'])}. "
        f"The selected validation agreement was {number(data['selection']['objective'], 6)}. "
        "This fit supplied the [bundled checkpoint](example/weights.npz). It supplied no held-out score."
    )
    doc.add(
        f"The file SHA-256 digest is `{data['sha256']}`. "
        "All paths use this one checkpoint with both sets of validation inputs. The input index changes between sets. "
        "The parameter initialization seed does not change. The same strict tolerances and byte comparisons apply."
    )
    tested = []
    cpu = []
    rows = []
    for group, paths in data["parity"].items():
        for device, entry in paths.items():
            for n, r in entry["rows"].items():
                cross = "strict" in r
                if cross:
                    (cpu if device == "CPU" else tested).append(r)
                rows.append(
                    [
                        group,
                        DEVICE[device],
                        n,
                        yes(r["identical"]),
                        number(r.get("max_output"), 8),
                        number(r.get("max_gradient"), 8),
                        r.get("worst_gradient", "—"),
                        yes(r["index_equal"]) if cross else "—",
                        yes(r["strict"]) if cross else "reference",
                    ]
                )
    passed = sum(v["strict"] for v in tested)
    doc.add(
        f"The CUDA comparisons passed {passed} of {len(tested)} cases. "
        f"The maximum CUDA output error was {number(max(v['max_output'] for v in tested), 8)}. "
        f"The maximum CUDA gradient error was {number(max(v['max_gradient'] for v in tested), 8)}. "
        f"The CPU comparison passed {sum(v['strict'] for v in cpu)} of {len(cpu)} cases."
    )
    doc.table(
        [
            "Inputs",
            "Device",
            "Order",
            "Repeat bytes",
            "Output",
            "Gradient",
            "Worst parameter",
            "Indices",
            "Strict",
        ],
        rows,
    )
    failures = []
    for group, paths in data["parity"].items():
        for device, entry in paths.items():
            for n, r in entry["rows"].items():
                if r.get("strict") is False:
                    failures.append(
                        [
                            group,
                            DEVICE[device],
                            n,
                            pairs(r["failed_outputs"]) or "—",
                            pairs(r["failed_gradients"]) or "—",
                        ]
                    )
    if failures:
        doc.add("### Failed fitted comparisons")
        doc.table(["Inputs", "Device", "Order", "Output arrays", "Derivative arrays"], failures)
        doc.add(
            "The initialized comparison cannot certify all trained parameters. "
            "The failed cases retain their original numerical limit. The record contains the discrepancy for every array."
        )
    else:
        doc.add(
            "These measurements cover one selected fit. They do not prove an error limit for every possible parameter array."
        )
    doc.add(
        "The source, input hashes, measurement order and parameter digests are recorded in `example/fit.json`, "
        "`example/lock/before.sha256` and the `results/locked-fit-*` directories."
    )


def range_section(doc, s):
    r = s["range_study"]
    doc.add("## Separate R1 range study")
    doc.add(
        f"The primary R1 operator has a lower limit of {number(r['infimum'], 6)} Å for each stored pair at separation at least {r['gap']}. "
        f"The required distance is below {r['threshold']} Å. An intermediate distance cannot represent a positive pair under this map. "
        "The final coordinates can still produce values below the threshold. This algebraic limit does not explain every error in the coordinate output."
    )
    doc.add(
        "The secondary run changes the contracting branch of the long-range distance response. "
        "The value and first derivative at zero remain unchanged. The model size, data, seeds, clock, selection rule and test score remain fixed. "
        "The correction was specified after inspection of the first results. It reuses the same test split. "
        "It supplies an exploratory comparison with no independent confirmation. The main tables and figures retain the primary results."
    )
    if "run" not in r:
        return
    doc.add(
        f"The separate SHA-256 lock is `{r['lock_sha256']}`. "
        f"Each of the {len(r['tests'])} checked paths passed {min(r['tests'].values())} tests. "
        "The [plan](range_study/plan.json) specifies the comparison. The [derivation](MATHEMATICS.md) gives the bound."
    )
    base = s["runs"]["L4_R1"]["metrics"]
    new = r["run"]["metrics"]
    fields = {
        "rmsd": "RMSD (Å)",
        "agreement": "Agreement",
        "tm": "TM score",
        "overlap": "Overlap (%)",
        "contacts": "Recall",
        "precision": "Precision",
        "called": "Calls",
        "hits": "Hits",
        "step_mean_ms": "Training step (ms)",
        "latency_ms": "Prediction (ms)",
        "peak_mib": "Training peak (MiB)",
    }
    doc.table(
        ["Measure", "Primary", "Range change", "Mean change"],
        [
            [
                label,
                stats(base[key]),
                stats(new[key]),
                number(new[key]["mean"] - base[key]["mean"])
                if None not in (base[key]["mean"], new[key]["mean"])
                else "—",
            ]
            for key, label in fields.items()
        ],
    )
    doc.add(
        "The official decision uses distances from the final coordinates only. The count of positives is constant across seeds. "
        "The expected number of hits uses the same conditional uniform control as the primary run."
    )
    rows = []
    for row in r["observations"]:
        i = row["seed"]
        rows.append(
            [
                i,
                integer(new["pairs"]["values"][i]),
                integer(new["called"]["values"][i]),
                integer(new["hits"]["values"][i]),
                integer(new["false_positive"]["values"][i]),
                number(new["precision"]["values"][i], 6),
                number(new["contacts"]["values"][i], 6),
                number(new["uniform_hits"]["values"][i], 3),
                number(new["uniform_none"]["values"][i]),
            ]
        )
    doc.table(
        [
            "Seed",
            "Positives",
            "Predicted",
            "Hits",
            "False positive",
            "Precision",
            "Recall",
            "Expected hits",
            "Probability of zero",
        ],
        rows,
    )
    doc.add("### Support and ranking diagnostics")
    doc.add(
        "The metric row uses the average of available directed lengths for each unordered pair. "
        "The score row uses the mean available proposal score and a zero threshold. "
        "The coordinate row uses the official test threshold. The ranked list retains up to N eligible entries per case. "
        "A higher proposal score or a shorter length has priority. Ties use index order. These lists do not alter any output."
    )
    rows = []
    for split in ("validation", "test"):
        for record in r["observations"]:
            for name in ("metric", "score", "coordinates"):
                values = record[split][name]
                rows.append(
                    [
                        split,
                        record["seed"],
                        name,
                        *[
                            integer(values[k])
                            for k in (
                                "eligible",
                                "available",
                                "calls",
                                "hits",
                                "ranked",
                                "ranked_hits",
                            )
                        ],
                        number(values["ranked_precision"], 6),
                    ]
                )
    doc.table(
        [
            "Split",
            "Seed",
            "Quantity",
            "Represented",
            "Represented positives",
            "Calls",
            "Hits",
            "Ranked",
            "Ranked hits",
            "Ranked precision",
        ],
        rows,
    )
    minimum = min(row["test"]["minimum"] for row in r["observations"])
    largest = min(t["test"]["score"]["available"] for t in r["observations"])
    cutoff = r["threshold"]
    ranked = [t["test"]["score"]["ranked_hits"] for t in r["observations"]]
    if largest == new["pairs"]["values"][0] and not any(ranked):
        doc.add(
            f"The score table included all {integer(largest)} positive pairs in every test run. "
            "None entered the ranked subset. Missing candidate support cannot explain this result. "
            "The ordering of the available candidates failed to recover the positives."
        )
    if minimum >= cutoff:
        doc.add(
            f"The corrected map can represent a value below {cutoff} Å. "
            "No fitted test entry reached this interval. All final calls arose after coordinate recovery."
        )
    doc.add(
        f"The smallest represented test length was {number(minimum, 5)} Å. "
        f"The mean recall comparison with the primary implementation was {yes(new['contacts']['mean'] > base['contacts']['mean'])}. "
        "A higher recall alone cannot establish predictive utility. The number of false positives and the positive fraction also apply."
    )


def installation_section(doc, s):
    if not s.get("installed"):
        return
    names = {"cpu": "PyTorch CPU", "mlx": "MLX CPU", "metal": "MLX Metal"}
    package = s["installed"]["metal"]
    doc.add("### Installed package")
    doc.add(
        f"The [wheel](dist/{package['wheel']}) has SHA-256 digest `{package['wheel_sha256']}`. "
        "The prediction command used the fitted weights and the observations without target coordinates. "
        "Each input used both a named case and an independent file. The JSON and CSV outputs agreed at FP32. "
        "The command rejected a nonfinite input and an existing output filename."
    )
    doc.add(
        "The table compares the installed package with the saved Metal coordinates. "
        "An identical case has the same coordinate bytes as its reference. "
        "These checks cover prediction only. The fitted derivative test retains its separate result."
    )
    rows = []
    for key, data in s["installed"].items():
        cases = list(data["metrics"].values())
        rows.append(
            [
                f"[{names[key]}](results/installed/{key}.json)",
                len(cases),
                sum(m["bit_identical"] for m in cases),
                number(data["max_relative_error"], 10),
                number(data["tolerance"], 8),
                yes(data["max_relative_error"] < data["tolerance"]),
            ]
        )
    doc.table(
        ["Path", "Cases", "Identical cases", "Max. relative error", "Strict limit", "Result"], rows
    )


def costs(doc, s, spec):
    ledger = s["ledger"]
    jobs = read(ROOT / "modal_ledger.json")["jobs"]
    doc.add("## Cost and resource record")
    doc.add(
        f"The original expenditure was USD {ledger['baseline']}. The additional posted cost was USD {ledger['increment']}. "
        f"The combined posted cost was USD {ledger['billed']} under the USD {spec['systems']['modal_total_usd']:.2f} limit. "
        f"The public allocation used USD {ledger['public']} under the USD {spec['systems']['modal_public_usd']:.2f} sublimit."
    )
    if ledger["pending"]:
        doc.add(
            "Preliminary billing. Open reservations are included in the conservative total of USD "
            + ledger["upper"]
            + "."
        )
    else:
        doc.add(
            f"All {ledger['count']} application charges reconciled with the resource records. "
            f"The container count after each job was {ledger['containers']}. The last check was at {ledger['checked']}."
        )
    doc.add(
        "The table lists the new applications in execution order. Worker time excludes client preparation and retrieval. "
        "The ledger includes the earlier applications, resource lines and identifiers. Development failures remain in the record."
    )
    doc.table(
        ["Application", "Device", "Worker s", "Limit s", "USD", "Containers after", "Status"],
        [
            [
                j["phase"],
                j["gpu"],
                elapsed(j["runtime_ns"] / 1e9) if j.get("runtime_ns") else "—",
                integer(j["timeout_s"]),
                j.get("billed_usd") or "pending",
                j.get("containers_after", "—"),
                j["status"],
            ]
            for j in jobs[ledger["previous"] :]
        ],
    )


def build(s, decisions):
    spec = read(PLAN / "acceptance.json")
    design = read(PLAN / "design.json")
    public = read(PLAN / "public.json")
    base = archived()
    doc = Document()
    doc.add("# Ω-Net · Numerical and systems results")
    doc.add(spec["author"])
    if s["partial"]:
        doc.add("**Development preview. Some runs or charges are incomplete.**")
    lock = s["lock"]
    doc.add(
        "[Test results](#test-results) · [Hardware](#hardware-measurements) · [Numerical reproducibility](#numerical-reproducibility) · [Range study](#separate-r1-range-study) · [Repeated inputs](#repeated-inputs-and-order-ranges) · [Fitted comparison](#separate-comparison-after-training) · [Arithmetic correction](#full-exponent-correction) · [Figures](#figures)"
    )
    doc.add("## Findings")
    headline = []
    if s["runs"]:
        for key in ("L4_A", "L4_R1", "L4_R2", "L4_D", "M4_A", "M4_D"):
            if key not in s["runs"]:
                continue
            r = s["runs"][key]
            f = "dist" if r["task"] == "D" else "rmsd"
            field = "relative distance error" if f == "dist" else "RMSD"
            val = r["metrics"][f]["mean"]
            best = min(spec["publication"]["controls"], key=lambda v: base[key][v][f]["mean"])
            lowest = base[key][best][f]["mean"]
            if r["task"].startswith("R"):
                field += " (Å)"
            headline.append(
                [
                    DEVICE[r["device"]],
                    r["task"],
                    field,
                    number(val, 5),
                    number(base[key]["KBC-Net"][f]["mean"], 5),
                    label(best),
                    number(lowest, 5),
                    number(val - lowest, 5),
                ]
            )
        doc.add(
            "The table gives test means. Lower values are better. The last column subtracts the best archived mean from the Ω-Net mean."
        )
        doc.table(
            [
                "Device",
                "Set",
                "Measure",
                "Ω-Net",
                "KBC-Net",
                "Best reference",
                "Reference",
                "Difference",
            ],
            headline,
        )
        if "L4_R1" in s["runs"]:
            m = s["runs"]["L4_R1"]["metrics"]
            doc.add(
                f"- On **R1**, the primary seeds recovered {pairs(integer(v) for v in m['hits']['values'])} "
                f"of {integer(m['pairs']['values'][0])} positives. The corresponding call counts were "
                f"{pairs(integer(v) for v in m['called']['values'])}."
            )
            if s.get("repeated_inputs"):
                census = s["repeated_inputs"]
                cohort = census["splits"]["test"]
                doc.add(
                    f"- The {integer(cohort['count'])} R1 test structures had **{integer(cohort['unique'])} distinct inputs**. "
                    f"The positives covered {integer(census['totals']['union'])} distinct combinations of input and index pair. "
                    "The [grouped analysis](#repeated-inputs-and-order-ranges) accounts for repeated cases."
                )
    if "L4_A" in s["runs"]:
        controls = s["runs"]["L4_A"]["validation_controls"]
        full = controls["full"]["contacts"]["mean"]
        reduced = controls["omit_spans"]["contacts"]["mean"]
        doc.add(
            f"- On **A validation**, contact recovery was {full:.2%} with the span screen and {reduced:.2%} without it at fixed weights. "
            "The input generator adds a shared random component to each contact. The screen uses that covariance. "
            "This experiment cannot attribute the result to geometry alone."
        )
    if s.get("range_study", {}).get("run"):
        fixed = s["range_study"]["run"]["metrics"]
        doc.add(
            f"- The **separate R1 range study** recovered {pairs(integer(v) for v in fixed['hits']['values'])} "
            f"positives from {pairs(integer(v) for v in fixed['called']['values'])} calls. "
            "The change followed the primary evaluation and reused the same split."
        )
    errors = [
        row
        for h in ("primary", "challenge")
        for device, r in s[h].items()
        if device in ("L4", "A100")
        for row in r["rows"].values()
    ]
    if errors:
        doc.add(
            f"- At **initialization**, the largest relative GPU output error was {number(max(r['max_output'] for r in errors), 8)}. "
            f"The largest relative gradient error was {number(max(r['max_gradient'] for r in errors), 8)}. "
            f"The strict cross-device verdict was {yes(all(r['strict'] for r in errors))}."
        )
    if s.get("fitted"):
        trained = [
            v
            for panels in s["fitted"]["parity"].values()
            for hw, grp in panels.items()
            if hw in ("L4", "A100")
            for v in grp["rows"].values()
        ]
        cpu = [v for panel in s["fitted"]["parity"].values() for v in panel["CPU"]["rows"].values()]
        doc.add(
            f"- **After training**, the separate comparison passed {sum(r['strict'] for r in trained)} of {len(trained)} GPU cases. "
            f"The maximum relative GPU gradient error was {number(max(r['max_gradient'] for r in trained), 8)}. "
            f"The CPU passed {sum(r['strict'] for r in cpu)} of {len(cpu)} cases. "
            f"Its maximum relative gradient error was {number(max(r['max_gradient'] for r in cpu), 8)}."
        )
    if "A100" in s["systems"]:
        last = s["systems"]["A100"]["rows"][-1]
        doc.add(
            f"- In the largest forward test, the **A100** evaluated {integer(last['N'])} vertices in {number(last['ms'] / 1000, 3)} s. "
            f"The peak allocation was {number(last['peak_bytes'] / 1e9, 3)} GB."
        )
    if "L4_A" in s["runs"]:
        peak = s["runs"]["L4_A"]["metrics"]["peak_mib"]["mean"]
        ratio = base["L4_A"]["KBC-Net"]["peak_mib"]["mean"] / peak
        doc.add(
            f"- On **L4**, the mean training peak in A was {number(peak, 2)} MiB. "
            f"The KBC-Net peak was {number(ratio, 2)} times this value. This comparison changes the entire implementation."
        )
    if {"L4", "M4"} <= s["systems"].keys():
        l4 = s["systems"]["L4"]
        host = s["systems"]["M4"]
        doc.add(
            f"- The **storage comparison** at {integer(l4['rows'][0]['N'])} vertices changes only the storage and recomputation policy. "
            f"The ratio of full-tape peak to reconstruction peak was {number(l4['tape_ratio'], 3)} on L4 "
            f"and {number(host['tape_ratio'], 3)} on M4 Pro. A value below one means that reconstruction used more memory."
        )
    if {"L4_R1", "L4_R2"} <= s["runs"].keys() and "L4" in s["systems"]:
        n, _, step = small_training(s, spec)
        replay = s["systems"]["L4"]["small"][str(n)]["replay"]["step"]["median_ms"]
        doc.add(
            f"- **L4 training** took {number(s['runs']['L4_R1']['metrics']['step_mean_ms']['mean'], 2)} ms per update on R1 "
            f"and {number(s['runs']['L4_R2']['metrics']['step_mean_ms']['mean'], 2)} ms on R2. "
            f"At {n} vertices the R2 mean was {number(step, 3)} ms. "
            f"Fixed-input replay with a simpler loss had a median of {number(replay, 3)} ms at that order."
        )
    doc.add("## Evidence and test coverage")
    cert = s["certificate"]
    raw = cert["tasks"]
    inputs = sum(r["inputs_checked"] for r in raw.values())
    r1 = raw["R1"]
    r2 = raw["R2"]["splits"]["test"]
    count = sum(d["alignments"] for d in r1["disjoint"].values())
    doc.add(
        f"The input check prepared {integer(inputs)} examples with only the features, observations and edge list. "
        f"The R1 split check repeated {integer(count)} global alignments across splits. "
        "The R2 splits have no common identifier, scaffold or canonical string. "
        f"The input operator retained all {integer(r2['edges'])} R2 test edges. The maximum test degree was {integer(r2['max_degree'])}."
    )
    doc.add(
        f"The independent check recomputed all distances from {len(cert['references'])} sets of MLX reference coordinates. "
        f"The largest relative discrepancy after the model's length regularization was {number(max(r['distance_relative'] for r in cert['references'].values()), 8)}. "
        f"The largest measured rank of the unregularized squared-distance matrices was {max(r['rank'] for r in cert['references'].values())}. "
        "The reference arrays are initialization diagnostics. They contain no fitted checkpoints."
    )
    doc.add(
        f"The lock covers {lock['entries']} files. The lock time was {lock['utc']}. "
        f"The SHA-256 digest is `{lock['lock_sha256']}`. "
        f"The protected manifest contains {lock['protected']['count']} files. "
        f"The legacy suite reported {s['legacy'].rstrip('.')}."
    )
    if not s["partial"]:
        doc.add(
            "The manifests before and after the runs are identical. All protected files retained their original digests."
        )
    tests = []
    for key, count in s["tests"].items():
        device, engine = key.split("/")
        if engine == "cpu":
            info = s["primary"]["CPU"]["info"]
        else:
            info = s["primary"][device]["info"]
        tests.append([DEVICE[device], engine, info["backend"], info["version"], count])
    doc.table(["Host", "Engine", "Library", "Version", "Tests passed"], tests)
    doc.add("## Numerical criteria")
    checks = decisions["checks"]
    passed = sum(row["passed"] for row in checks)
    doc.add(
        f"The primary table has **{passed} PASS** and **{len(checks) - passed} FAIL** results across {len(checks)} checks. "
        "These counts exclude the later range, checkpoint and arithmetic studies. Several checks use the same observations. "
        "The counts have no statistical interpretation."
    )
    doc.add(
        "Each row evaluates the stated inequality before rounding. Rows with different execution modes test different claims. "
        "A tolerance applies to the measured cases only. The historical decisions have a separate table."
    )
    rows = []
    for t in decisions["checks"]:

        def fmt(x, unit=t["unit"]):
            if not unit and float(x).is_integer():
                return integer(x)
            val = number(x, 6)
            if "." in val and "e" not in val:
                val = val.rstrip("0").rstrip(".")
            return val + (" " + unit if unit else "")

        rows.append(
            [
                t["group"],
                t["name"],
                fmt(t["value"]),
                t["relation"] + " " + fmt(t["limit"]),
                yes(t["passed"]),
            ]
        )
    doc.table(["Group", "Check", "Value", "Requirement", "Verdict"], rows)
    compare_section(doc, s, decisions, base, spec, design, public)
    training(doc, s, spec, base)
    parity_section(doc, s, spec)
    scaling_section(doc, s, spec)
    range_section(doc, s)
    fitted_section(doc, s)
    from precision_results import render as correction

    correction(doc, s)
    installation_section(doc, s)
    costs(doc, s, spec)
    history_section(doc, decisions["history"])
    doc.add("## Provenance")
    doc.add(
        "The data tables use `results/omega_summary.json`, `results/certificate.json` and `results/omega_decisions.json`. "
        "The reference tables use `protocol/benchmarks.json`, `protocol/kbc_parity.json` and `protocol/kbc_summary.json`. "
        "The decision rules use `protocol/acceptance.json` and `protocol/design.json`. "
        "The split record is `protocol/public.json`. The detailed charges are in `results/modal_ledger.json`."
    )
    doc.add(
        "[Mathematical specification](MATHEMATICS.md) · [Research record](research.md) · [Reproduction](README.md)"
    )
    doc.add("## Figures")
    for title, slug in [
        ("Generated tests", "benchmark"),
        ("Public structures", "public"),
        ("Scaling", "scaling"),
        ("Systems and derivatives", "systems"),
    ]:
        root = f"figures/omega_{slug}"
        doc.add(
            f"**{title}** · [Light PNG]({root}_light.png) · [Dark PNG]({root}_dark.png) · [Vector PDF]({root}_light.pdf)"
        )
    return str(doc)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--partial", action="store_true")
    args = parser.parse_args()
    s = collect(args.partial)
    directory = Path(".cache") if args.partial else ROOT
    path = Path(".cache/preview.md") if args.partial else Path("RESULTS_OMEGA.md")
    write(directory / "omega_summary.json", s)
    # Use the same string keys as a downstream JSON reader.
    s = read(directory / "omega_summary.json")
    decisions = derive(s)
    write(directory / "omega_decisions.json", decisions)
    path.write_text(build(s, decisions))
    if not args.partial:
        from record import update

        update(s, decisions)
    print(path, len(s["runs"]), "training groups", len(decisions["checks"]), "checks")


if __name__ == "__main__":
    main()
