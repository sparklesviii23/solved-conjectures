"""Write the checked handoff and append a reproducible results record."""

import re
from pathlib import Path

from collect import PLAN, ROOT, read, require
from report import Document, integer, number, pairs, stats

MARK = "## Locked results and development trace"


def discrepancies(summary):
    initial = [
        v
        for part in ("primary", "challenge")
        for hw, r in summary[part].items()
        if hw in ("L4", "A100")
        for v in r["rows"].values()
    ]
    trained = [
        v
        for group in summary["fitted"]["parity"].values()
        for hw, r in group.items()
        if hw in ("L4", "A100")
        for v in r["rows"].values()
    ]
    return initial, trained


def hits(metrics):
    return pairs(integer(h) for h in metrics["hits"]["values"])


def handoff(s, choices):
    doc = Document()
    doc.add("# Ω-Net handoff", "", read(PLAN / "acceptance.json")["author"])
    doc.add("## Goal")
    doc.add(
        "Implement the bounded pair layout, reversible integer shears, oriented metric solver and rigid-motion tree transport. "
        "Measure accuracy, repeatability, time and memory under the recorded budgets."
    )
    doc.add("## Assumptions")
    doc.add(
        "The archived splits, target scores and original resource records are fixed. "
        "A permits reflection. R1 and R2 require proper rotations. The integer state uses a common finite grid within each stack. "
        "A uses an observation-correlation screen. D uses the known projection and noise scales. "
        "The controlled comparisons estimate the effects of the complete methods."
    )
    doc.add("## Result")
    p = s["runs"]
    a, r1, r2 = p["L4_A"]["metrics"], p["L4_R1"]["metrics"], p["L4_R2"]["metrics"]
    init, trained = discrepancies(s)
    host = [r for p in s["fitted"]["parity"].values() for r in p["CPU"]["rows"].values()]
    doc.add(
        f"The locked implementation has {integer(p['L4_A']['params'])} parameters. "
        f"The L4 mean peak in A was {number(a['peak_mib']['mean'], 2)} MiB. "
        f"The public mean rigid errors were {number(r1['rmsd']['mean'])} Å and {number(r2['rmsd']['mean'])} Å for R1 and R2. "
        f"The primary R1 seeds recovered {hits(r1)} of {integer(r1['pairs']['values'][0])} positives."
    )
    doc.add(
        f"The strict numerical criterion passed {sum(r['strict'] for r in init)} of {len(init)} CUDA cases at initialization. "
        f"It passed {sum(r['strict'] for r in trained)} of {len(trained)} CUDA cases with the fitted checkpoint. "
        f"The fitted CPU comparison passed {sum(r['strict'] for r in host)} of {len(host)} cases. "
        f"All {s['lock']['protected']['count']} protected digests matched. "
        f"Total billed cost was USD {s['ledger']['billed']}. The last container count was {s['ledger']['containers']}."
    )
    doc.add("## Failed attempt")
    correction = s["range_study"]
    doc.add(
        f"The primary R1 metric branch has a lower limit of {number(correction['infimum'], 5)} Å on eligible pairs. "
        f"The separate corrected run recovered {hits(correction['run']['metrics'])} positives per seed. "
        "The same test set was already known. This follow-up does not replace the original result. "
        "The first CUDA development run also failed on a noncontiguous input. The final implementation uses contiguous inputs for that operation."
    )
    doc.add(
        f"The benchmarked arithmetic lost significant bits in a block of subnormal values. "
        f"Version {s['precision']['version']} extends the shift range. "
        "The [separate replay](RESULTS_OMEGA.md#full-exponent-correction) checks the correction against the original arrays."
    )
    doc.add("## Evidence")
    doc.add(
        "[Numerical report](RESULTS_OMEGA.md) · [Raw test groups](results/omega_summary.json) · "
        "[Unrounded criteria](results/omega_decisions.json) · [Certificate](results/certificate.json) · "
        "[Cost ledger](results/modal_ledger.json) · [Derivations and proof limits](MATHEMATICS.md)"
    )
    doc.add("## Replay")
    doc.add(
        "Use the environment in [the reproduction guide](README.md). Run the following commands at the project root."
    )
    doc.add(
        "```sh\nexport PYTHONPATH=src:protocol\npython scripts/verify.py\npython scripts/evidence_tests.py\n"
        "python scripts/replay.py --engine cpu\npython scripts/predict.py --engine cpu --sample val64\n```"
    )
    doc.add("## Next test")
    doc.add(
        "Use an untouched, identity-disjoint set with overlapping order distributions for training, selection and testing. "
        "Keep identical observations in one group. Report the number of distinct inputs and the number of structures. "
        "Before inspecting the targets, fix the candidate budget and evaluation cutoffs. "
        "Report recall, precision, the number of cases with hits and the change in global error. "
        "For numerical reproducibility, repeat the fitted comparison for independent checkpoints."
    )
    return str(doc)


def trace(s, choices):
    doc = Document()
    doc.add(MARK)
    lock = s["lock"]
    after = read(ROOT / "lock/after.json")
    doc.add(
        f"The primary evaluation began after the lock at {lock['utc']}. The post-run comparison was recorded at {after['utc']}. "
        f"The two manifests have digest `{lock['lock_sha256']}`. "
        f"The original manifest matched on {lock['protected']['count']} entries. "
        f"The legacy suite reported {s['legacy'].rstrip('.')}."
    )
    doc.add("### Implementation checks")
    doc.table(["Execution path", "Tests passed"], s["tests"].items())
    doc.add("### Primary outcomes")
    rows = []
    for group, run in s["runs"].items():
        m = run["metrics"]
        name = "dist" if run["task"] == "D" else "rmsd"
        rows.append(
            [
                group,
                name,
                stats(m[name], 5),
                stats(m["step_mean_ms"], 3),
                stats(m["peak_mib"], 2),
                pairs(integer(v) for v in m["best_step"]["values"]),
            ]
        )
    doc.table(
        ["Group", "Measure", "Mean ± sample SD", "Update ms", "Peak MiB", "Selected steps"], rows
    )
    doc.add("### Numerical errors")
    rows = []
    for tag, items in zip(["Initialization", "Fitted A"], discrepancies(s), strict=True):
        rows.append(
            [
                tag,
                number(max(r["max_output"] for r in items), 8),
                number(max(r["max_gradient"] for r in items), 8),
                sum(r["identical"] for r in items),
                sum(r["strict"] for r in items),
                len(items),
            ]
        )
    doc.table(
        [
            "Weights",
            "Largest output error",
            "Largest gradient error",
            "Byte-stable cases",
            "Strict passes",
            "CUDA cases",
        ],
        rows,
    )
    doc.add(
        "The repeat columns refer to byte comparisons within a path. "
        "The cross-device comparison uses the norm of the error relative to the Metal reference. "
        "Each input and each parameter array defines a finite check. A universal cross-device error bound remains unproved."
    )
    doc.add("### R1 range comparison")
    study = s["range_study"]
    rows = []
    for label, m in [
        ("Primary", s["runs"]["L4_R1"]["metrics"]),
        ("Corrected range", study["run"]["metrics"]),
    ]:
        rows.append(
            [
                label,
                hits(m),
                pairs(integer(c) for c in m["called"]["values"]),
                stats(m["precision"], 6),
                stats(m["rmsd"], 5),
            ]
        )
    doc.table(["Study", "Hits by seed", "Calls by seed", "Precision", "RMSD (Å)"], rows)
    doc.add(
        f"The additional study has digest `{study['lock_sha256']}`. "
        f"The checkpoint study has digest `{s['fitted']['lock']}`. "
        "The [main report](RESULTS_OMEGA.md) supplies the raw range diagnostics, resource record and original KBC-Net decisions."
    )
    change = s["precision"]
    old = change["before"]["cpu"]
    doc.add("### Repeated R1 observations")
    repeated = s["repeated_inputs"]
    bounds = repeated["totals"]
    test = repeated["splits"]["test"]
    doc.add(
        f"The {integer(test['count'])} test structures used {integer(test['unique'])} distinct inputs. "
        f"Of {integer(bounds['union'])} distinct input and pair combinations with a positive label, {integer(bounds['conflict'])} had both labels. "
        "The [grouped control](RESULTS_OMEGA.md#repeated-inputs-and-order-ranges) reuses the same hypothetical calls on identical inputs. "
        "It leaves the official score unchanged. All validation cases used the sparse path. All test cases used the dense path."
    )
    doc.add("### Smallest positive input")
    doc.add(
        f"The original CPU conversion produced code {integer(old['code'])} for a required code of {integer(old['expected'])}. "
        f"The separate version {change['version']} has digest `{change['lock']}`. "
        f"Its tests include all {integer(change['nonzero_subnormals'])} signed nonzero subnormal patterns. "
        f"The least-input check passed on {sum(r['passed'] for r in change['after'].values())} of {len(change['after'])} paths. "
        "The [comparison with the original Metal arrays](RESULTS_OMEGA.md#full-exponent-correction) covers both parameter sets. "
        "A previous correction failed to compile for a scalar Metal input. The released kernel receives a one-element array for that case. "
        "The primary measurements and their decisions remain unchanged."
    )
    doc.add("### Development trace")
    doc.add(
        "The following rows use development inputs. A failure count sums the failed derivative arrays over validation orders. "
        "The entries do not enter a test mean. A dash indicates that the application did not supply the value. "
        "Each application directory contains its plan and source digests."
    )
    ledger = read(ROOT / "modal_ledger.json")
    trace = []
    for j in ledger["jobs"][s["ledger"]["previous"] :]:
        name = j["phase"]
        if name.startswith("locked-"):
            continue
        folder = ROOT / name
        failed = []
        count = "—"
        for key, _, _ in read(folder / "plan.json")["commands"]:
            file = folder / (key + ".json")
            if not file.exists():
                continue
            entry = read(file)
            if entry["status"] != "complete":
                failed.append(key)
            if key == "tests":
                match = re.search(r"(\d+) passed", entry.get("output", entry.get("error", "")))
                count = match[1] if match else "—"
        worst = bad = "—"
        if (folder / "parity.json").exists():
            checks = [v["cross"] for v in read(folder / "parity.json")["payload"]["rows"].values()]
            worst = number(max(r["max_gradient"] for r in checks), 8)
            bad = sum(len(r["failed_gradients"]) for r in checks)
        trace.append([name, count, pairs(failed) or "—", bad, worst, j["billed_usd"]])
    doc.table(
        [
            "Application",
            "Tests passed",
            "Failed processes",
            "Failed derivative arrays",
            "Maximum error",
            "USD",
        ],
        trace,
    )
    doc.add("### Accounting and replay")
    ledger = s["ledger"]
    doc.add(
        f"The cumulative expenditure was USD {ledger['billed']}. The original and incremental amounts were USD {ledger['baseline']} and USD {ledger['increment']}. "
        f"The last resource check at {ledger['checked']} found {ledger['containers']} running containers. "
        "The [reproduction guide](README.md) lists the commands and the software versions."
    )
    return str(doc)


def update(s, choices, check=False):
    require(not s["partial"], "complete handoff evidence")
    path = Path("research.md")
    body = path.read_text().split(MARK)[0].rstrip() + "\n\n" + trace(s, choices)
    for path, content in [(path, body), (Path("handoff.md"), handoff(s, choices))]:
        if check:
            require(path.read_text() == content, str(path) + " regenerated text")
        else:
            path.write_text(content)
