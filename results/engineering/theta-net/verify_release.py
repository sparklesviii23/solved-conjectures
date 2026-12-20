# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify the frozen implementation, all primary measurements and publication files."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
from bootstrap import start

if __name__ == "__main__":
    start()

import fcntl
import sitecustomize
from evidence import phasecheck, require
from inputs import AUTHOR, REGISTER, manifest, serialize, read
from protect import check
from register import verify_plans, CRITERIA, CALIBRATION
from seal import LOCK, PIN, verify
import artifacts
from development import study


def before():
    from host import require_host

    require_host()
    verify_plans()
    require(manifest() == read(REGISTER))
    protected = check()
    require(read("results/start.json") == protected)
    require(protected["counts"] == read(CRITERIA)["gates"]["protected"])
    conditional = study()
    register = read(CRITERIA)
    for task, cells in conditional["fields"]["improvement"].items():
        for stratum in ("short", "val"):
            require(all(cells[stratum].values()), "Development score " + task + " " + stratum)
    from pilots import fingerprint

    a = read("results/development/a600_03.json")
    implementation = fingerprint()
    for name in (register["development"]["paired"], "a600_03", "scale02"):
        require(conditional["pilots"][name]["source"] == implementation, "Development source")
    require(a["start_source"] == implementation, "A pilot startup digest")
    require(
        a["config"] == register["config"] and a["budget_ns"] == register["budgets"]["A"] * 10**9,
        "A validation clock and configuration",
    )
    best = conditional["pilots"]["a600_03"]["best"]
    require(
        best["rmsd"] < register["gates"]["rmsd_design"]
        and best["agreement"] > register["gates"]["agreement_early"],
        "A development criterion",
    )
    local = phasecheck()
    require(sitecustomize.ACTIVE and not sitecustomize.ATTEMPTS)
    return protected, conditional, local


def qualify():
    require(not LOCK.exists())
    _, _, result = before()
    artifacts.scan(artifacts.release_files())
    artifacts.ensure(Path("results/qualification.json"), serialize(result), True)
    print(result["summary"], flush=True)


def final(mode):
    from splits import replay as partitions
    from records import inspect_runs
    from replay import replay, validate, TARGET
    from negatives import audit
    from outcomes import finish
    from report import results, handoff, research

    root = verify()
    protected, conditional, phase = before()
    require(read("results/end.json") == protected)
    require(phase == read("results/qualification.json"), "Phase 1 record changed")
    splits = partitions()
    print("Partition records, numerical checks and protected files passed.", flush=True)
    records = inspect_runs(root, splits)
    print("All clocks, arrays, coordinates and scores passed.", flush=True)
    negative = audit(root)
    print(len(negative), "corruptions rejected", flush=True)
    build = mode == "--build"
    if (build and not TARGET.exists()) or mode == "--replay":
        restored = replay(root)
    else:
        restored = validate(read(TARGET), root)
    d = finish(
        dict(
            records,
            author=AUTHOR,
            criteria=read(CRITERIA),
            prior=read(CALIBRATION),
            splits=splits,
            phase=phase,
            protected={k: v for k, v in protected.items() if k != "earlier"},
            folds=conditional,
            negative=negative,
            lock=read(PIN),
            restore=restored,
        )
    )
    artifacts.ensure(Path("results/theta_measurements.json"), serialize(d), build)
    artifacts.ensure(Path("RESULTS_THETA.md"), results(d), build)
    artifacts.ensure(Path("handoff.md"), handoff(d), build)
    artifacts.ensure(Path("research.md"), research(d), build)
    print(d["counts"], flush=True)
    if build and not artifacts.FINAL.exists():
        from figures import render

        render(d, Path("figures"))
    visuals = artifacts.figures()
    require(
        verify() == root
        and protected == check()
        and sitecustomize.ACTIVE
        and not sitecustomize.ATTEMPTS
    )
    if build:
        print(
            artifacts.scan(artifacts.release_files()),
            "Check each publication image before the final inventory.",
        )
    else:
        count = artifacts.release(d, protected, visuals, mode == "--inspected")
        print(
            count,
            "verified files,",
            len(visuals),
            "publication artifacts, no prohibited vocabulary.",
        )
    print(
        "Local records",
        records["execution"],
        "Protected",
        protected["counts"],
        "Restored",
        restored,
    )


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if len(sys.argv) > 2 or mode not in ("--qualify", "--build", "--replay", "--inspected", ""):
        raise ValueError("Invalid mode")
    with open(".cache/schedule.lock", "a+") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if mode == "--qualify":
            qualify()
        else:
            final(mode)
