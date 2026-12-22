#!/usr/bin/env python3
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


def inherited_tests():
    """Bind the complete earlier suites to the original source inventory."""
    from protect import THETA1,V1_LOCK,digest
    source=THETA1/"results/theta_code_lock/sha256_before_runs.txt"
    require(digest(source)==V1_LOCK,"Earlier source list")
    rows=[line.split("  ",1) for line in source.read_text().splitlines()]
    older={Path(q):h for h,q in rows if q.startswith(("core/tests/","tests/")) and q.endswith(".py")}
    current={q for folder in ("core/tests","tests") for q in Path(folder).rglob("*.py")
             if not q.name.startswith("test_v2")}
    require(set(older)==current and len(current)==23,"Original tests")
    require(all(digest(q)==h for q,h in older.items()),"Original test content")
    return len(current)


def before():
    from host import require_host

    require_host()
    inherited_tests()
    verify_plans()
    require(manifest() == read(REGISTER))
    protected = check()
    require(read("results/start.json") == protected)
    require(protected["counts"] == read(CRITERIA)["gates"]["protected"])
    from bond_control import verify as bonds
    register = read(CRITERIA)
    require(bonds() == register["calibration_scalars"]["bond_centers"],"Training metric")
    if register["config"]["ribbon_fit"]:
        from ribbon_control import verify as ribbon
        require(ribbon()==register["calibration_scalars"]["ribbon_controls"],"Ribbon control training")
    require(740000 <= register["total"] <= 765000,"Capacity")
    from calibration_replay import verify as responses
    require(responses()==63,"Training responses")
    conditional = study()
    from development import tile_coverage
    require(len(tile_coverage(conditional))==6,"Final leaf coverage")
    require(conditional["win1200a"]["intervals"]["period"]==3 and conditional["cv1200e"]["steps"]==1200,"Grouped training controls")
    for task in ("R1","Scratch"):
        require(any(study.get("groups",{}).get(task,{}).get("settings",0)>1
                    for study in conditional.values()),"Grouped controls")
    for task in ("A","R2"):
        require(any(study.get("task")==task for study in conditional.values()),"Validation controls")
    local = phasecheck()
    require(sitecustomize.ACTIVE and not sitecustomize.ATTEMPTS)
    return protected, conditional, local


def qualify():
    require(not LOCK.exists())
    _, _, result = before()
    from calibration_replay import verify as responses
    require(responses(True)==63,"Training response replay")
    from product_bound import replay as products
    require(products(result["local"])==24,"Integer product replay")
    from numerical_replay import verify as reconstruct
    require(reconstruct()==result["reconstruction"],"Numerical replay")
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
    require(len(negative)>=read(CRITERIA)["gates"]["negative_min"],"Corruption coverage")
    print(len(negative), "corruptions rejected", flush=True)
    build = mode == "--build"
    if (build and not TARGET.exists()) or mode == "--replay":
        from calibration_replay import verify as responses
        require(responses(True)==63,"Training response replay")
        from product_bound import replay as products
        require(products(phase["local"])==24,"Integer product replay")
        from numerical_replay import verify as reconstruct
        require(reconstruct()==phase["reconstruction"],"Numerical replay")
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
    artifacts.ensure(Path("results/theta_v2_measurements.json"), serialize(d), build)
    artifacts.ensure(Path("RESULTS_THETA_V2.md"), results(d), build)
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
