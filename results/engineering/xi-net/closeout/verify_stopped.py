# (c) 2026 Vlad-Andrei Pomirleanu
"""Read the locked checks for the subset completed at termination."""

import sys, os, math, tempfile
from pathlib import Path
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
sys.dont_write_bytecode = True
sys.path[:0] = [
    str(ROOT / p) for p in ("scripts", "analysis", "src", "base/src", "base/protocol", "controls")
]
os.environ.setdefault("OMEGA_INPUT", str(ROOT.parent / "kbc-net/data/jobs"))
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache/mpl"))
from verify_xi import read, require, encode, reproduce
from release_gate import AUTHOR, verify_local, files
from measurements import verify_run, verify_grid, aggregate, slopes, hardware
from trial import data_for, XI
from plans import plans
from phase import accepted
from protect import digest, check
from audit import diagnostics, frozen_splits, training
from integrity import check_text, check_plots, injections, public_files
from lineage import build, NAMES
from account import verify
from holdout import build as scratch
from report import (
    Document,
    qualification,
    archive,
    development,
    controls,
    n,
    stats,
    columns,
    rows,
    FIELDS,
    display,
)
from plots import render, STOP

cfg = read("protocol/acceptance.json")
lock = verify_local()
phase = accepted()
require(phase == read("results/phase1.json"))
ledger = read("results/modal_ledger.json")
cost = verify(ledger, read("protocol/previous.json"), True)
job = ledger["jobs"][-1]
(app,) = read("results/closure/app.json")
require(
    job["app_id"] == app["app_id"] == "ap-lALoVlTuGvDCCWeB2ACFEh"
    and app["state"] == "stopped"
    and int(app["tasks"]) == 0
)
require(
    job["status"] == "interrupted"
    and job["containers_after"] == 0
    and read("results/closure/containers.json") == []
)
require(job["resources"] == read("results/closure/stop-billing.json"))
require(
    Decimal(ledger["open_reservations_usd"]) == 0
    and all(Decimal(v["open_reservation_usd"]) == 0 for v in ledger["jobs"])
)
require(Path("results/closure/processes.log").read_text().splitlines()[0] == "A_Xi-Net_0 complete")
require(
    [v["phase"] for v in ledger["jobs"] if v["phase"].startswith("locked-")] == ["locked-ad-l4"]
)
prev = build()
require(prev == read("protocol/lineage.json"))
d = dict(
    author=AUTHOR,
    groups={k: v for k, v in prev["groups"].items() if k.startswith("M4_")},
    grids={"M4": prev["grids"]["M4"]},
    samples={},
    files={},
    cloud={},
    ablations={},
    training=training(),
)
d["grids"]["M4"][XI] = {}
for plan in plans():
    name = plan["name"]
    root = Path("results") / name
    require(read("protocol/" + name + ".json") == plan)
    if plan["gpu"] != "M4":
        require(not any((root / (k + ".json")).exists() for k, _, _ in plan["commands"]))
        d["cloud"][name] = dict(status=STOP, launched=name == job["phase"], returned_scores=0)
        continue
    for key, args, timeout in plan["commands"]:
        path = root / (key + ".json")
        rec = read(path)
        v = rec["payload"]
        require(
            rec["stamp"] == v["lock_sha256"] == lock
            and rec["status"] == "complete"
            and rec["key"] == key
            and rec["args"] == args
        )
        require(0 < rec["duration_ns"] < timeout * 1.0e9 and hardware("M4", v["info"]))
        d["files"][str(path)] = digest(path)
        if args[0] == "scaling":
            require(v["N"] == int(args[2]))
            d["grids"]["M4"][XI][args[2]] = verify_grid(v, cfg)
        else:
            task = args[2]
            group = "M4_" + task
            data = data_for(task, False)
            d["samples"][group] = {k: len(r) for k, r in data.items()}
            d["groups"][group].setdefault(XI, {})[args[3]] = verify_run(v, args, False, data, cfg)[
                0
            ]
require(len(d["files"]) == 14)
d["statistics"] = {
    k: {m: aggregate(seeds) for m, seeds in models.items()} for k, models in d["groups"].items()
}
d["slopes"] = slopes(d["grids"], cfg["scaling"]["fit_start"])
if "--plots" in sys.argv:
    render("figures", d, phase, cfg)
    sys.exit(0)


write = "--write" in sys.argv
require(check() == read("results/start.json") == read("results/end.json"))
require(scratch(True)["lock"] == lock)
d["frozen_splits"] = frozen_splits()
development_rows = diagnostics()
a = d["statistics"]["M4_A"][XI]
b = d["statistics"]["M4_D"][XI]
rules = [
    ("A", "RMSD vs Ω-Net target", a["rmsd"]["mean"], "<", cfg["A"]["omega_rmsd"]),
    ("A", "RMSD vs Pairmixer target", a["rmsd"]["mean"], "<", cfg["A"]["pairmixer_rmsd"]),
    ("A", "Agreement", a["agreement"]["mean"], ">", cfg["A"]["agreement"]),
    (
        "D",
        "D1 squared error floor",
        b["sq"]["mean"],
        "≥",
        read("protocol/design.json")["thresholds"]["floors"]["rigorous_sq_floor"],
    ),
    ("D", "D2 distance error", b["dist"]["mean"], "≤", cfg["D"]["near"]),
    (
        "D",
        "D3 distance vs Dense",
        b["dist"]["mean"],
        "<",
        d["statistics"]["M4_D"]["Dense"]["dist"]["mean"],
    ),
    ("D", "Distance error target", b["dist"]["mean"], "<", cfg["D"]["target"]),
]
decisions = [
    dict(
        hardware="M4 Pro",
        task=t,
        criterion=k,
        value=x,
        comparison=sign,
        limit=y,
        verdict="PASS" if {"<": x < y, ">": x > y, "≥": x >= y, "≤": x <= y}[sign] else "FAIL",
    )
    for t, k, x, sign, y in rules
]
for key, v in [
    ("measurements", d),
    ("verdicts", dict(author=AUTHOR, criteria=decisions, cloud=d["cloud"])),
    ("development", dict(author=AUTHOR, **development_rows)),
]:
    reproduce(f"results/{key}.json", encode(v), write)
plots = check_plots()
if not write:
    with tempfile.TemporaryDirectory(dir=".cache") as path:
        render(path, d, phase, cfg)
        require(plots == check_plots(Path(path)))
protected = read("results/end.json")
count = (
    protected["SHA256SUMS"][0]
    + protected["protected.sha256"][0]
    + sum(k in protected for k in ("A", "D", "R1", "R2"))
)
require(count == 663)
status = dict(
    author=AUTHOR,
    scope="Phase 1 and completed M4 Pro records",
    cost=cost,
    lock=lock,
    files=len(files()),
    protected=count,
    preceding=len(protected["omega2"]),
    rejected=injections(False),
    figures=plots,
    text=check_text(),
    stop=job["app_id"],
    completed=len(d["files"]),
)
reproduce("results/verification.json", encode(status), write)
doc = Document()
passed = sum(r["verdict"] == "PASS" for r in decisions)
doc.add(
    "# Ξ-Net · Results at termination",
    AUTHOR,
    f"Phase 1 passed all five paths. M4 Pro completed A, D and all eight scaling orders. The measured targets give **{passed} PASS and {len(decisions) - passed} FAIL**. Stopped comparisons have no verdict.",
    "## Scope of the stop",
    f"The service stopped application {job['app_id']} at {app['stopped_at']}. The process log records completion of A seed 0. The batch held its payload in memory. Termination returned no score, weights or checkpoint. No L4 or A100 results from Phase 2 enter these estimates.",
    f"The terminated application cost USD {job['billed_usd']}. All {cost['jobs']} applications cost USD {cost['paid']} in this experiment. Open reservations total USD {ledger['open_reservations_usd']}. The final container list is empty.",
)
doc.table(
    ["Phase 2 workload", "Status", "Evidence"],
    (
        [k, STOP, detail]
        for k, detail in [
            ("L4 · A and D", "Stopped during A. One process finished without a returned payload."),
            ("L4 · R1 and R2", "No launch"),
            ("L4 · R1-Holdout", "No launch for any of the four methods"),
            ("L4 · Fixed-weight interventions", "No returned measurements"),
            ("L4 · Scaling", "No launch"),
            ("A100 · Scaling to 65,536", "No launch"),
        ]
    ),
)
doc.add(
    "## M4 Pro targets",
    "The rules use the original unrounded target values. Lower errors indicate better fits. D1 is a lower bound.",
)
doc.table(
    ["Test", "Criterion", "Value", "Rule", "Verdict"],
    (
        [
            r["task"],
            r["criterion"],
            n(r["value"], 7),
            r["comparison"] + " " + n(r["limit"], 7),
            r["verdict"],
        ]
        for r in decisions
    ),
)
doc.add(
    "A missed both RMSD targets and the agreement target. D passed all three falsification tests and the additional distance target. The D correction uses a complete observation-derived metric. The result gives no evidence of an improvement on the public tasks."
)
for task in ("A", "D"):
    group = "M4_" + task
    sample = d["samples"][group]
    doc.add(
        "### " + task + f" · {cfg['budgets'][task]} seconds per seed",
        f"The split has {sample['train']} training, {sample['val']} validation and {sample['test']} test records. The table gives means and sample standard deviations across available seeds. An em dash indicates missing evidence. The two single-seed D controls have no dispersion estimate.",
    )
    fields = FIELDS[task] + ["steps", "step_mean_ms", "peak_mib"]
    doc.table(
        ["Method", "Seeds", *columns(fields)],
        (
            [
                display(m),
                len(d["groups"][group][m]),
                *[stats(d["statistics"][group][m], k) for k in fields],
            ]
            for m in NAMES
        ),
    )
    extra = ["seconds", "selection_step", "latency_ms"] + (
        ["minimum_margin", "below_floor"] if task == "D" else []
    )
    doc.table(
        ["Ξ-Net seed", *columns(fields + extra)],
        ([s, *rows(r, fields + extra)] for s, r in sorted(d["groups"][group][XI].items())),
    )
doc.add(
    "The synchronized clocks include observation transfer, the gradient and the optimizer. Host preparation and validation are separate. A selects maximum validation agreement. D selects minimum validation distance error. A permits an orthogonal alignment. Its contact rate uses the supplied center pairs. The reflected percentage describes unrestricted fits.",
    "D compares relative Frobenius errors of distances and squared distances. Each reference squared distance matrix has rank 12. The 3D approximation has rank at most five. No measured margin breached the singular-value lower bound.",
)
doc.add(
    "## M4 Pro scaling",
    "Each row gives the median of three synchronized samples after warmup. The update uses the gradient of the mean square coordinate output and Adam. The memory unit is decimal GB. The scaling objective differs from the supervised loss.",
)
g = d["grids"]["M4"][XI]
doc.table(
    ["Order", "Host ms", "Forward ms", "Update ms", "Forward GB", "Update GB"],
    (
        [
            int(k),
            n(v["prep_ms"], 3),
            n(v["ms"], 3),
            n(v["step_ms"], 3),
            n(v["peak_bytes"] / 1e9, 5),
            n(v["step_peak_bytes"] / 1e9, 5),
        ]
        for k, v in sorted(g.items(), key=lambda t: int(t[0]))
    ),
)
doc.add(
    "The log-log fits start at order 2,048 and end at order 32,768. Each fit uses the same five orders."
)
doc.table(
    ["Quantity", "Slope", "R²"],
    (
        [name, n(d["slopes"]["M4"][XI][k]["slope"], 5), n(d["slopes"]["M4"][XI][k]["r2"], 5)]
        for k, name in [
            ("ms", "Forward time"),
            ("step_ms", "Update time"),
            ("peak_bytes", "Forward memory"),
            ("step_peak_bytes", "Update memory"),
            ("prep_ms", "Preparation time"),
        ]
    ),
)
qualification(doc, phase, d["groups"]["M4_A"][XI]["0"]["params"], cfg)
archive(doc, d)
doc.add(
    "The scratch split was prepared and checked. No scratch test scores were obtained. The contact counts in the training check are input diagnostics."
)
development(doc, development_rows)
doc.add(
    "## Verification scope",
    "The frozen verifier ran in precheck mode. Its full run requires the cancelled cloud results. The separate closeout verifier uses the locked scoring, split, timing, parity and account functions. It verifies all returned measurements and rejects fabricated cloud rows. The presentation code in closeout is separate from the original lock.",
)
controls(doc, ledger, status)
reproduce("RESULTS_XI.md", doc.text(), write)
require(check_text() == status["text"] and verify_local() == lock)
seal = Path("RELEASE.sha256")
reproduce(
    seal,
    "".join(f"{digest(p)}  {p.as_posix()}\n" for p in sorted(public_files()) if p != seal),
    write,
)
print(
    dict(
        PASS=passed,
        FAIL=len(decisions) - passed,
        protected=count,
        previous=status["preceding"],
        rejections=len(status["rejected"]),
        plots=len(plots),
        text=status["text"],
        cost=cost,
        lock=lock,
    )
)
