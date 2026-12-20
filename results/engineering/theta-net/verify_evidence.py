#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Post-run evidence inventory. The frozen release verifier has a failed label check."""

import ast
import fcntl
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
from bootstrap import start

if __name__ == "__main__":
    start()

import sitecustomize
import artifacts
import verify_release as frozen
from evidence import require
from inputs import AUTHOR, read, serialize
from protect import check, digest
from seal import verify, PIN
from register import CRITERIA, CALIBRATION
from negatives import audit

ROOT = "3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310"
SOURCE = Path("scripts/negatives.py")
PROBLEM = "Wrong graph order"
FAULT = Path("results/frozen_verifier.json")
MEASUREMENTS = Path("results/theta_v2_measurements.json")


def rejected(root):
    """Report the exact exception and preserve the original rejection sequence."""
    require(root == ROOT)
    require(digest(SOURCE) == "02421b2a51aea7471b1d986dbad3cbd7a2bba55813aaeae4636f6b90d9608ead")
    require(digest(Path("verify_release.py")) == "eb54b4ce8fb703bf71c74540465753487f47ef2c44220cfe3df254758489a0f2")
    try:
        audit(root)
    except ValueError as exc:
        # The rejection list is read only after the frozen function has stopped.
        # Each append follows rejection of one altered record by its validator.
        tb = exc.__traceback__.tb_next
        if not (str(exc) == "Numerical certificate" and tb is not None
                and tb.tb_frame.f_code is audit.__code__ and tb.tb_lineno == 317
                and tb.tb_next is not None and tb.tb_next.tb_frame.f_code is require.__code__
                and tb.tb_next.tb_next is None):
            raise
        labels = list(tb.tb_frame.f_locals["tests"])
    else:
        raise ValueError("The frozen diagnostic changed")
    calls = [node for node in ast.walk(ast.parse(SOURCE.read_text()))
             if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "exercise"]
    cases = [case for call in sorted(calls, key=lambda a: a.lineno) for case in call.args[2].elts]
    require(labels == [ast.literal_eval(node.elts[0]) for node in cases], "Rejection sequence")
    require(len(labels) == 188 and len(set(labels)) == 187 and labels.count(PROBLEM) == 2)
    require(len(set(labels)) >= read(CRITERIA)["gates"]["negative_min"])
    duplicates = [dict(line=node.lineno, field=ast.literal_eval(node.elts[1]),
                       replacement=ast.literal_eval(node.elts[2]))
                  for name, node in zip(labels, cases, strict=True) if name == PROBLEM]
    require(duplicates == [dict(line=179, field=["n"], replacement=16000),
                           dict(line=304, field=["rank", "graph", "order"], replacement=16384)])
    failure = dict(author=AUTHOR, inventory=root, command="./verify_release.py --replay",
                   status="FAIL", file=str(SOURCE), line=317, rejected=len(labels),
                   distinct_labels=len(set(labels)), duplicate=PROBLEM, cases=duplicates,
                   cause="Two distinct mutations have one common case label.",
                   changed_frozen_files=0)
    print("Frozen release verifier FAIL. 188 rejected mutations, 187 distinct labels.", flush=True)
    return labels, failure


def status():
    return """## Frozen verification failure

The frozen command `./verify_release.py --replay` fails at line 317 of
`scripts/negatives.py`. All 188 altered records were rejected. The 188 labels
contain 187 distinct strings. Lines 179 and 304 both use `Wrong graph order`.
The first changes `n` to 16,000. The second changes `rank.graph.order` to 16,384.
The required equality of label counts is false. See `results/frozen_verifier.json`.

The frozen sources and the 34 execution records are unchanged. The separate
post-run command `./verify_evidence.py --replay` checks the evidence inventory.
It records the failure, compares the full rejection sequence with the declared
cases, and runs the remaining replay and publication checks. The command does
not certify a successful frozen release. The evidence inventory includes this
additional reporting program. The pre-run inventory excludes it."""


def document(raw):
    heading, rest = raw.split("\n", 1)
    return heading + "\n\n" + status() + "\n" + rest + (
        "\n## Evidence replay\n\n"
        "The original command reproduces the label failure. Use the separate command "
        "below to check the subsequent measurements and the evidence inventory.\n\n"
        "```sh\n./verify_evidence.py --replay\n```\n"
    )

def collect(mode):
    from splits import replay as partitions
    from records import inspect_runs
    from replay import replay, validate, TARGET
    from outcomes import finish

    root = verify()
    require(root == ROOT, "Frozen source mismatch")
    protected, conditional, phase = frozen.before()
    require(read("results/end.json") == protected)
    require(phase == read("results/qualification.json"))
    splits = partitions()
    print("Partition records, numerical checks and protected files passed.", flush=True)
    records = inspect_runs(root, splits)
    print("All clocks, arrays, coordinates and scores passed.", flush=True)
    negative, problem = rejected(root)
    if mode == "--replay":
        from calibration_replay import verify as responses
        from product_bound import replay as products
        from numerical_replay import verify as reconstruct
        require(responses(True) == 63, "Training response replay")
        require(products(phase["local"]) == 24, "Integer product replay")
        require(reconstruct() == phase["reconstruction"], "Numerical replay")
        restored = replay(root)
    else:
        restored = validate(read(TARGET), root)
    d = finish(dict(
        records, author=AUTHOR, criteria=read(CRITERIA), prior=read(CALIBRATION), splits=splits,
        phase=phase, protected={k:v for k,v in protected.items() if k != "earlier"},
        folds=conditional, negative=negative, lock=read(PIN), restore=restored,
    ))
    d["frozen_verifier"] = problem
    d["verdicts"]["corruption_labels"] = dict(
        text="Distinct rejection labels in the frozen verifier", value=problem["distinct_labels"],
        operator="=", limit=problem["rejected"], section="Integrity", verdict="FAIL")
    d["counts"]["Integrity"]["FAIL"] += 1
    return d, protected


def main(mode):
    from report import results, handoff, research
    build = mode == "--build"
    if build:
        require(not artifacts.FINAL.exists(), "Inventory already published")
    d, protected = collect(mode)
    print(d["counts"], d["restore"], flush=True)
    artifacts.ensure(FAULT, serialize(d["frozen_verifier"]), build)
    artifacts.ensure(MEASUREMENTS, serialize(d), build)
    for name, make in (("RESULTS_THETA_V2.md", results), ("handoff.md", handoff), ("research.md", research)):
        artifacts.ensure(Path(name), document(make(d)), build)
    if build:
        from figures import render
        render(d, Path("figures"))
    visuals = artifacts.figures()
    require(verify() == ROOT and check() == protected and not sitecustomize.ATTEMPTS and sitecustomize.ACTIVE)
    if build:
        print(artifacts.scan(artifacts.release_files()), "Inspect all publication figures.", flush=True)
    else:
        count = artifacts.release(d, protected, visuals, mode == "--inspected")
        print(count, "evidence files checked.", len(visuals), "inspected publication files.")
        print("Protected", protected["counts"], "local cost in USD", d["execution"]["charge_usd"])
        print("Evidence inventory consistent. Frozen release verifier FAIL.")


if __name__ == "__main__":
    require(len(sys.argv) == 2 and sys.argv[1] in ("--build", "--replay", "--inspected", "--check"))
    with open(".cache/schedule.lock", "a+") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        main(sys.argv[1])
