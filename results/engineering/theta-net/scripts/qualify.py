# (c) 2026 Vlad-Andrei Pomirleanu
"""Serial local tests and measurement of both parity checkpoints."""

from bootstrap import start, environment, PYTHON

if __name__ == "__main__":
    start()

import sys, time, fcntl, subprocess, resource
from pathlib import Path
import sitecustomize
from omega.runtime import setup, info
from omega import guards
from inputs import AUTHOR, serialize
from seal import LOCK, sources, sha
from compare import ENGINES


def record(engine, folder):
    from hingecheck import measure as hinge
    from capcheck import measure, interval
    from theta_patterns import patterns
    from theta_scramble import scramble
    from patch_check import measure as patch
    from chain_audit import latency
    from grouping import grouped
    from theta.holonomy import propose
    from theta.config import Config

    from certify_v2 import witness
    o = setup(engine)
    if not o.is_torch:
        o.xp.set_cache_limit(250000000)
    arrays = []
    for task in ("R1", "Scratch"):
        for split in ("train", "val"):
            for row in grouped(task, split):
                x = row["entries"][0]["feats"][:, :4].argmax(1)
                arrays.append(dict(key=row["key"], symbols=x, v=propose(x, Config())))
    out = dict(
        author=AUTHOR,
        info=info(o),
        capacity=measure(engine),
        witnesses=witness(o),
        interval=interval(),
        subnormals=patterns(o),
        invariance=scramble(o,extended=True),
        timings=latency(arrays, 9),
        patch=patch(o),
        hinge=[hinge(o, k) for k in ("joint", "impossible", "single")],
    )
    out.update(
        guard=guards._installed,
        network_disabled=sitecustomize.ACTIVE,
        blocked=len(sitecustomize.ATTEMPTS),
        rss_peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
    )
    with (folder / f"evidence_{engine}.json").open("x") as f:
        f.write(serialize(out))


def collect(folder):
    if LOCK.exists():
        raise ValueError("Phase 1 is sealed")
    folder.mkdir(exist_ok=False, parents=True)
    source = sha(sources())
    runs = []

    def command(key, argv, engine=None):
        env = environment()
        if engine:
            env["SIGMA_BACKEND"] = engine
        t = time.time_ns()
        with (folder / (key + ".log")).open("x") as stream:
            print("#", AUTHOR, file=stream, flush=True)
            subprocess.run(
                [str(PYTHON), "-B", *argv],
                env=env,
                stdout=stream,
                stderr=subprocess.STDOUT,
                check=True,
            )
        end = time.time_ns()
        runs.append(dict(key=key, start_ns=t, end_ns=end))
        print(key, round((end - t) * 1.0e-9, 1), flush=True)

    for engine in ENGINES:
        base = ["-m", "pytest", "-q", "-p", "no:cacheprovider"]
        command("base_" + engine, [*base, "core/tests", "--engine", engine], engine)
        all_files = sorted(Path("tests").glob("test_*.py"))
        legacy = [str(p) for p in all_files if not p.name.startswith(("test_theta","test_v2"))]
        extra = [str(p) for p in all_files if p.name.startswith("test_theta")]
        v2 = [str(p) for p in all_files if p.name.startswith("test_v2")]
        command("sigma_" + engine, [*base, *legacy], engine)
        command("theta_" + engine, [*base, *extra], engine)
        command("v2_" + engine, [*base, *v2], engine)
        command("record_" + engine, ["scripts/qualify.py", "--record", engine, str(folder)])
    command("fit", ["scripts/compare.py", str(folder), "fit"])
    for engine in ENGINES:
        command("compare_" + engine, ["scripts/compare.py", str(folder), engine, "3"])
    if source != sha(sources()):
        raise ValueError("Code changed during qualification")
    with (folder / "run.json").open("x") as f:
        f.write(serialize(dict(author=AUTHOR, source=source, runs=runs, charge_usd=0)))


if __name__ == "__main__":
    if sys.argv[1:2] == ["--record"]:
        record(sys.argv[2], Path(sys.argv[3]))
    else:
        with open(".cache/device.lock", "a+") as guard:
            fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
            collect(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("results/phase"))
