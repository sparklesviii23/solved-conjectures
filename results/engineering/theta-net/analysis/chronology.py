# (c) 2026 Vlad-Andrei Pomirleanu
"""Maintain a quantitative chronology with a link to each full pilot record."""

from inputs import read, AUTHOR
from pathlib import Path
from statistics import mean, median

BASE = Path("results/development")
NOTES = {
    "elastic": "Screened the elastic prior and covariance powers on A. The shape score suggested a separate radius fit.",
    "radius": "Compared radius models by length class. The selected rule uses three training coefficients and covariance power 0.625.",
    "spectral01": "The first low-rank flow improved the A baseline estimate. Subsequent arithmetic tests found sensitivity in the backward pass.",
    "spectral02": "Tested a bounded distance ratio and a smaller spectral blend. The results motivated the longer clock check.",
    "spectral_issue": "Separated the operator, block powers, alignment and force errors. Near-zero displacements and weak subspace directions amplified FP32 differences.",
    "a600_01": "The early agreement checkpoint led the final update. The first implementation failed the precision screen.",
    "a600_02": "The revised blend used 0.03 and the tether used 0.29. The fixed-weight zero-blend control had lower RMSD and lower agreement.",
    "a600_03": "Repeated the complete training clock with the corrected Householder frame.",
    "distance01": "Checked alternative D shrinkage strengths. The validation difference was small and the training order differed. Retain the registered coefficient.",
    "audit01": "A direct self-affinity at zero lag was null. The observed mode rank lost one direction.",
    "audit02": "Substituted the local occupancy variance and a conditional fluctuation. Recomputed all ranks, timing and shift diagnostics.",
    "chain_metric01": "An unrestricted duplex field constrained too many weak spans. It degraded the scaffold.",
    "chain_metric02": "Reserved a single duplex valence in supported runs. Compared bridge lengths, stack sizes, face weights and orientation.",
    "chain_reference": "Restored the three preceding states on the permitted observations. Training scores are in sample. They cannot replace held-fold controls.",
    "chain_cv01": "Fitted each of five complementary folds and one full training set for each task. Saved states for paired parameter changes.",
    "chain_energy01": "Varied the two Ising coefficients, recruitment threshold, sheet binding and compliance. High binding often increased false calls.",
    "chain_barrier01": "A long-tailed repulsion displaced too many unsupported pairs. The term was rejected.",
    "chain_barrier02": "Restricted repulsion to a compact interval and tested centroid weights. Long-range precision and the number of short calls traded off.",
    "chain_cv02": "Fixed-state checks removed each geometry component separately. Some removals improved one stratum. No component has a universal empirical dominance claim.",
    "chain_pressure01": "Crossed clearance, force, log-odds slope and orientation controls on fixed states.",
    "chain_sigmaCV": "Fitted a separate matched Σ-Net control on each permitted training complement. Official historical rows remain unchanged.",
    "chain_cv03": "Increased the fit to 800 updates. The strongest pressure eliminated the few short Scratch hits.",
    "chain_sigma800": "Repeated the matched control with 800 updates, identical folds, deterministic sampling and fold-only calibration.",
    "chain_balance01": "Reused the 800-update states for the pressure and centroid grid. A compact, weaker penalty retained short contacts in both tasks.",
    "orientation01": "Evaluated the two proper charts separately for each input at both fit lengths. The initial distortion margin could cause a second preference for the same sign.",
    "sheet_precision": "Independent dyadic scales removed a one-bit background dependence on other sheet forces.",
    "parity01": "The first force and spectral implementation failed the fitted derivative tolerance.",
    "parity02": "A scalar shift preserved the spectral subspace. This change alone was insufficient.",
    "parity03": "Bounded the force ratio and composed the proper frame analytically. Some comparisons still exceeded the threshold.",
    "parity04": "Reduced duplex pressure. A low-temperature sheet mixture retained unstable derivatives.",
    "parity05": "Used a discrete energy minimizer in both modes. Normalized the long support. Residual errors still crossed the limit.",
    "parity06": "Reduced the blend and adjusted the tether. The bias reduction still exceeded the limit.",
    "parity07": "Reduced the broadcast adjoint in a fixed order on a 30-bit grid. This two-repeat screen preceded the three-repeat qualification.",
    "scale02": "Repeated the largest-order preflight on the final model. The registered schedule uses an independent clock.",
    "chain_cv05": "Repeated the grouped 800-update comparison with factored orientation differences and eight fixed-state conditions.",
    "chain_cv04": "Repeated the 800-update grouped comparison with a smaller centroid term, separate sheet exponents and compact pressure.",
    "orientation60": "Measured both possible chart outcomes at the selected timed states. A repeated input changed the entry-weighted reflection diagnostic.",
    "orientation02": "Compared the two sign decisions on the stored charts and retained the small centroid weight.",
    "rehearsal02": "Recomputed every development score and restored the selected state. Integer division removed a rounding error in the development budget check.",
    "rehearsal03": "Repeated each validation trial with the final chart and verified the criterion at every saved state.",
    "scale01": "Tested the largest order with a full supervised step. The result is a memory preflight only.",
}


def brief(key, r, item, f):
    if "explanation" in r:
        return r["explanation"]
    if "comparisons" in r:
        return f"{item['failed']} of {item['count']} directions failed. Output {item['value']:.8g}. Gradient {item['gradient']:.8g}."
    if "best" in item:
        b = item["best"]
        return f"{b['step']:,} of {item['count']:,} steps. RMSD {b['rmsd']:.6f}. Agreement {b['agreement']:.6f}."
    if "tasks" in r and "folds" in item:
        return (
            f"{len(next(iter(item['folds'].values())))} settings. "
            + str(r.get("steps", "Stored"))
            + " updates per fit."
        )
    if "views" in r:
        return f"{len(r['negative'])} rejected faults. {sum(z['samples'] for z in r['restore'].values())} restored predictions."
    if "timing" in r:
        z = r["timing"]
        return f"Forward {median(z['forward_ns']) * 1.0e-6:.3f} ms. Step {median(z['step_ns']) * 1.0e-6:.3f} ms. Peak {z['step_peak_bytes'] / 1.0e9:.4f} GB."
    if "tables" in r:
        return f"{sum(len(z['groups']) for z in r['tables'].values())} task and input combinations."
    if "by_state" in r:
        return f"{len(r['by_state'])} state families. {len(next(iter(r['by_state'].values()))['R1']['grid'])} orientation settings."
    if "rows" in r:
        return f"{len(r['rows'])} records or split tables."
    if "summary" in r:
        return f"{sum(len(t) for t in r['summary'].values())} diagnostic cells."
    return "Complete measurements in the linked record."


def diagnostic(d, table, f, pct):
    items = d["folds"]["pilots"]
    ordered = sorted(items, key=lambda k: items[k]["time_ns"])
    data = {k: read(BASE / (k + ".json")) for k in ordered}
    lines = [
        "# Θ-Net research record",
        AUTHOR,
        "## Goal and scope",
        "Measure whether an oriented two-scale chain model recovers long-range contacts while a shared spectral solver reduces A error. Preserve the D certificate, local numerical reproducibility and the one-process memory bound.",
        "Each development record uses training or validation observations. A registered checksum permits verification of the full file. No development trial is a held-out result. "
        "Changes to the implementation invalidate the use of earlier timings as final benchmarks. Earlier records include the program digest at collection. Later records use the digest at startup.",
        "## Complete development chronology",
        table(
            ["Receipt", "Observation", "Decision or interpretation"],
            [
                (
                    f"[{k}](results/development/{k}.json)",
                    brief(k, data[k], items[k], f),
                    NOTES.get(k, "The full record gives the numerical checks."),
                )
                for k in ordered
            ],
        ),
        "Development logs for incomplete unit checks remain outside the enrolled outputs. The chronology includes the numerical failures, corrections and successive screens. "
        "A measurement at a fixed state gives a conditional difference. A change to a fitting parameter requires a new state for confirmation.",
        "## Spectral initialization and checkpoint selection",
        "The covariance fit estimates a shape and a separate norm. The norm parameters use only training observations. "
        "The held validation score controls checkpoint choice. The final update is included for each full clock.",
        table(
            ["Study", "Elapsed (s)", "Update", "Validation RMSD", "Agreement", "Selected"],
            [
                (
                    k,
                    f(z.get("seconds"), 3),
                    f(z["step"]),
                    f(z["rmsd"], 7),
                    f(z["agreement"], 7),
                    "Yes" if z["step"] == data[k]["selected"] else "",
                )
                for k in ordered
                if "best" in items[k]
                for z in data[k]["trace"]
            ],
        ),
        "The following fixed-weight interventions use each clock's selected state. The same coefficient can be present at more than one grid position. Identical settings appear once.",
        table(
            ["Study", "Blend", "Tether", "RMSD", "Agreement"],
            [
                (k, f(a, 3), f(t, 3), f(r, 7), f(v, 7))
                for k in ordered
                if k.startswith("a600")
                for a, t, r, v in sorted(
                    set(
                        (z["alpha"], z["tether"], z["rmsd"], z["agreement"])
                        for z in data[k]["grid"]
                    )
                )
            ],
        ),
        "### Shrinkage for D",
        table(
            ["Split", "Shrinkage", "Relative distance", "Relative squared error"],
            [
                (
                    k,
                    f(entry[0]["shrink"], 1),
                    f(mean(z["dist"] for z in entry), 8),
                    f(mean(z["sq"] for z in entry), 8),
                )
                for k, entries in data["distance01"]["rows"].items()
                for entry in zip(*entries, strict=True)
            ],
        ),
        "## Chain calibration",
        "Five folds use disjoint observable digests within each task. A separate permutation for each size stratum assigns fold numbers cyclically. The short stratum has at most 85 sites. "
        "The full fit uses the training partition and evaluates validation once per candidate. Multiple comparisons use the same validation register. They can overestimate transfer.",
        table(
            ["Task", "Fold", "Short digests", "Medium digests"],
            [
                (t, "Validation" if k == "-1" else k, *z)
                for t, folds in d["folds"]["folds"].items()
                for k, z in folds.items()
            ],
        ),
        "Only four short Scratch training digests exist. One held fold therefore has no short group. "
        "The short Scratch comparison can change when a single contact changes. The Scratch validation register includes more than one length stratum.",
    ]
    a = data["audit02"]["tables"]
    lines.extend(
        [
            "### Field diagnostics",
            table(
                [
                    "Task",
                    "Stratum",
                    "Min mode rank",
                    "Min row rank",
                    "Old exclusions",
                    "Shared hits",
                    "True pairs",
                    "Median bond",
                    "Median rung",
                    "Duplex hits / calls",
                    "Information",
                    "Permuted",
                ],
                [
                    (
                        t,
                        k,
                        r["min_rank"],
                        r["min_row_rank"],
                        r["old_ban"],
                        r["shared"],
                        r["hits"],
                        f(r["bond_median"], 4),
                        f(r["rung_median"], 4),
                        f"{r['duplex_hits']} / {r['duplex_pairs']}",
                        f(r["mi"], 8),
                        f(r["permuted_mi"], 8),
                    )
                    for t, v in a.items()
                    for k in ("short", "medium", "val")
                    for r in [v[k]]
                ],
            ),
            "The first rank uses 64 mode columns. The second uses one row per site. The minima use lengths of at least 64. "
            "Information uses the binned Frobenius norm against the contact indicator. A within-input random permutation gives the control. "
            "The statistics measure association. They do not prove a sufficient statistic for distance. A duplex target is a prior. The short Scratch sample contains an exception.",
            "### Half-pitch control",
            "The score-only check selects the first twelve proposals from each field. Folds fit the nonnegative shift weights on their complements. "
            "The validation fold uses the full training partition. The final kernel uses equal weights. The fitted kernel did not show a stable advantage.",
            table(
                [
                    "Task",
                    "Fold",
                    "Training groups",
                    "Held groups",
                    "Center hits",
                    "Equal shifts",
                    "Fitted shifts",
                    "Uniform",
                ],
                [
                    (
                        t,
                        z["fold"],
                        z["train"],
                        len(z["rows"]),
                        *(sum(r[q] for r in z["rows"]) for q in ("center", "flat", "shifted")),
                        f(sum(r["uniform"] for r in z["rows"]), 4),
                    )
                    for t, b in a.items()
                    for z in b["folds"]
                ],
            ),
            "### Training complements and validation",
            "Each entry below is a contact count on distinct inputs. Geometry retains entry weights. "
            "The earlier stored states include three seeds. The matched controls use one independent fit per fold. "
            "Quantities from the two control designs have different denominators.",
        ]
    )

    def values(z):
        return [
            z["hits"],
            f(z["calls"]),
            f(z["uniform_hits"], 3),
            pct(z["precision"]),
            pct(z["recall"]),
            f(z["rmsd"], 4),
            f(z["agreement"], 5),
            pct(z["reflected"]),
        ]

    header = [
        "Study",
        "Task",
        "Group",
        "Hits",
        "Calls",
        "Uniform",
        "Precision",
        "Recall",
        "RMSD",
        "Agreement",
        "Reflections",
    ]
    rows = []
    for k in ordered:
        if "folds" not in items[k]:
            continue
        for t, group in items[k]["folds"].items():
            for side, z in group["full"].items():
                rows.append([k, t, side, *values(z)])
    lines.append(table(header, rows))
    lines.extend(
        [
            "### Fixed-state variations",
            "In each cell, the first two counts are hits and calls. The next values are RMSD and the reflection fraction. "
            "The linked records give every fold, entry count, individual input and parameter dictionary. The background controls in early pilots also changed the attenuation field. The enrolled sheet-zero control isolates the sheet.",
        ]
    )
    for k in ordered:
        if "folds" not in items[k] or not any(len(z) > 1 for z in items[k]["folds"].values()):
            continue

        def cell(v):
            if not v:
                return "—"
            return f"{v['hits']} / {v['calls']} · {v['rmsd']:.3f} · {pct(v['reflected'])}"

        lines.extend(
            [
                "#### " + k,
                table(
                    ["Task", "Setting", "Short", "Medium", "Validation"],
                    [
                        (t, key, *(cell(z.get(q)) for q in ("short", "medium", "val")))
                        for t, group in items[k]["folds"].items()
                        for key, z in group.items()
                    ],
                ),
            ]
        )
    cfg = d["criteria"]["config"]
    lines.extend(
        [
            "### Fit and chart evidence",
            "The first orientation pass minimizes the residual of a proper screw fit. The second pass compares the local and coarse signed-volume predictions on two fitted charts. "
            f"The final weight of the coarse term is {cfg['angle_weight']}. The weight for the raw correlation is {cfg['raw_weight']}. The repeated fit-margin weight is {cfg['hand_weight']}. "
            f"The compact pressure uses a cutoff of {cfg['clearance']} Å and a coefficient of {cfg['barrier']}. "
            "The full orientation grid stores both candidate outcomes for each input. A second use of the local fit margin favored one orientation even when the predicted volumes opposed it.",
        ]
    )
    for k in ordered:
        if "by_state" not in data[k]:
            continue
        rows = []
        for source, tasks in data[k]["by_state"].items():
            for task, cases in tasks.items():
                for v in cases["grid"]:
                    if v["coefficients"] not in (
                        [1.0, 0.04, 0.18, 0.0],
                        [1.0, 0.15, 0.18, 0.15],
                        [1.0, 0.45, 0.18, 0.15],
                    ):
                        continue
                    rows.extend(
                        [
                            (
                                source + " · " + "/".join(map(str, v["coefficients"][1:])),
                                task,
                                side,
                                *values(z),
                            )
                            for side, z in v["metrics"].items()
                        ]
                    )
        lines.append(table(header, rows))
    for k in ordered:
        r = data[k]
        if "views" not in r:
            continue
        lines += [
            "### Validation rehearsal " + k,
            table(
                [
                    "Task",
                    "Variant",
                    "Grouped hits",
                    "Calls",
                    "Uniform",
                    "Precision",
                    "Recall",
                    "RMSD",
                    "Agreement",
                    "Reflections",
                ],
                [
                    (
                        t,
                        label,
                        *values(
                            dict(
                                v["distinct_table"],
                                rmsd=v["rmsd"],
                                agreement=v["agreement"],
                                reflected=v["reflected"],
                            )
                        ),
                    )
                    for t in ("R1", "Scratch")
                    for label, v in r["views"][t]["summary"]["ablations"].items()
                ],
            ),
        ]
    return lines


def calibration(d, table, f, pct):
    c = d["criteria"]
    groups = d["folds"]["pilots"]
    trials = [(k, z) for k, z in groups.items() if k.startswith("a600")]
    trials.sort(key=lambda pair: pair[1]["time_ns"])
    key, item = trials[-1]
    row = item["best"]
    chain = c["development"]["paired"]
    reference = c["development"]["control"]

    def pick(label, t):
        return groups[label]["folds"][t]["full"]

    details = []
    for t in ("R1", "Scratch"):
        current = pick(chain, t)
        ref = pick(reference, t)
        for label in ("short", "medium", "val"):
            a, b = current[label], ref[label]
            ok = [(a[x] or 0.0) > (b[x] or 0.0) for x in ("precision", "recall")] + [
                a[x] < b[x] for x in ("rmsd", "reflected")
            ]

            def pair(k, fn):
                return fn(b[k]) + " → " + fn(a[k])

            details.append(
                [
                    t,
                    label,
                    pair("precision", pct),
                    pair("recall", pct),
                    pair("rmsd", lambda x: f(x, 3)),
                    pair("reflected", pct),
                    f"{sum(ok)} / {len(ok)}",
                ]
            )
    return [
        "## Development checks before enrollment",
        f"The final A pilot `{key}` selected step {row['step']:,} by agreement. Validation RMSD was {row['rmsd']:.6f}. Agreement was {row['agreement']:.6f}. "
        "These scores quantify performance on the development split. They do not predict the test mean.",
        f"The grouped comparison uses `{reference}` and `{chain}`. Each training complement has a separate fit. "
        "The validation fit uses all training records. Each arrow runs from the matched Σ-Net fit to Θ-Net. "
        "A gain requires a strict increase for precision and recall or a strict decrease for RMSD and reflections.",
        table(
            ["Task", "Stratum", "Precision", "Recall", "RMSD (Å)", "Reflections", "Gains"], details
        ),
        "The short cutoff is 85 sites. Only four short training sequences occur in R1-Scratch. The corresponding ratios have large sampling uncertainty. "
        "All training examples of a repeated input have one fold assignment. The archived full-data state is a separate reference in the research record.",
    ]
