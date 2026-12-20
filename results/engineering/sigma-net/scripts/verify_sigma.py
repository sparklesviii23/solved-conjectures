# (c) 2026 Vlad-Andrei Pomirleanu
"""Verify the frozen implementation, all primary measurements and publication files."""

from bootstrap import start

if __name__ == "__main__":
    start()

import fcntl, sys
from pathlib import Path
import sitecustomize
from evidence import phasecheck, require, verify_matrix as verify_matrix
from inputs import AUTHOR, REGISTER, manifest, serialize, read
from protect import check
from plans import verify_plans, CRITERIA, CALIBRATION
from seal import LOCK, PIN, verify
import artifacts
from foldcheck import study


def before():
    from host import require_host

    require_host()
    verify_plans()
    require(manifest() == read(REGISTER))
    protected = check()
    require(read("results/start.json") == protected)
    require(protected["counts"] == read(CRITERIA)["gates"]["protected"])
    conditional = study()
    require(conditional == read("results/development/conditioning.json"), "Training folds")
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
    from report import results, handoff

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
    if build and not TARGET.exists() or mode == "--replay":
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
            protected=dict(counts=protected["counts"], xi=protected["xi"]),
            folds=conditional,
            negative=negative,
            lock=read(PIN),
            restore=restored,
        )
    )
    artifacts.ensure(Path("results/sigma_measurements.json"), serialize(d), build)
    artifacts.ensure(Path("RESULTS_SIGMA.md"), results(d), build)
    artifacts.ensure(Path("handoff.md"), handoff(d), build)
    print(d["verdicts"], flush=True)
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
