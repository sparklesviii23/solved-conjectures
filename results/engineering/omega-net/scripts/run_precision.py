"""Run one full-exponent regression group at a time. Vlad-Andrei Pomirleanu."""

import argparse
import fcntl
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from collect import read, require, write
from lock import digest, originals, verify
from staged import LEDGER, launch

from precision import HOST, JOBS, LOCAL, ORIGINAL, ROOT, check, materialize

CACHE = Path(".cache")
RECORDS = Path("results")
ENGINE = ("cpu", "mlx", "metal")


def environment():
    env = dict(
        os.environ,
        PYTHONPATH="src:protocol",
        PYTHONDONTWRITEBYTECODE="1",
        OMP_NUM_THREADS="2",
        OPENBLAS_NUM_THREADS="1",
        MKL_NUM_THREADS="1",
        VECLIB_MAXIMUM_THREADS="2",
    )
    env.pop("OMEGA_INPUT", None)
    return env


def preflight():
    require(not LOCAL.exists(), "use preflight before the separate revision lock")
    with tempfile.TemporaryDirectory(dir=CACHE) as folder:
        work = Path(folder) / "tree"
        materialize(work, locked=False)
        for engine in ENGINE:
            print("Boundary controls", engine, flush=True)
            subprocess.run(
                [
                    sys.executable,
                    "-B",
                    "-m",
                    "pytest",
                    "-q",
                    "--engine",
                    engine,
                    "--tb=short",
                    "tests/test_grid.py",
                ],
                cwd=work,
                env=environment(),
                timeout=180,
                check=True,
            )
        print("Metal reference paths", flush=True)
        for group in ("initialized", "fitted"):
            p = subprocess.run(
                [sys.executable, "-B", "-m", "omega.parity", "metal", group],
                capture_output=True,
                text=True,
                cwd=work,
                env=environment(),
                timeout=120,
            )
            if p.returncode:
                raise RuntimeError(p.stderr)
            print(
                group,
                [(n, v["cross"]["identical"]) for n, v in json.loads(p.stdout)["rows"].items()],
            )


def witness():
    path = ROOT / "witness.json"
    require(not path.exists(), "original measurement already present")
    rows = {}
    for dev in ENGINE:
        p = subprocess.run(
            [sys.executable, "-B", "precision/witness.py", dev],
            capture_output=True,
            check=True,
            text=True,
            env=environment(),
            timeout=90,
        )
        rows[dev] = json.loads(p.stdout)
        print(dev, rows[dev]["code"], rows[dev]["output_word"])
    write(path, dict(original=verify(), rows=rows))


def finish(work, name, original):
    subprocess.run(
        [sys.executable, "-B", "scripts/lock.py", "after", "--original", str(original)],
        cwd=work,
        check=True,
    )
    folder = RECORDS / name
    for target in ("after.sha256", "after.json"):
        shutil.copyfile(work / ORIGINAL / target, folder / target)
    require(digest(folder / "after.sha256") == check(), "post-run implementation")
    print("Verified", name, flush=True)


def host(original):
    stage, destination = CACHE / HOST, RECORDS / HOST
    require(not destination.exists(), "fresh local result")
    materialize(stage)
    subprocess.run(
        [sys.executable, "-B", "-u", "scripts/local.py", "checks"],
        cwd=stage,
        env=environment(),
        check=True,
    )
    shutil.copytree(stage / "results/locked-m4", destination)
    finish(stage, HOST, original)


def remote(original, name):
    ledger = read(LEDGER)
    stamp = check()
    prev = ledger["jobs"][-1]
    require(ledger["running_containers"] == 0 and prev["status"] == "completed", "idle workspace")
    require(prev["phase"] == ("locked-fit-a100" if name == JOBS[0] else JOBS[0]), "job order")
    require(all(j.get("phase") != name for j in ledger["jobs"]), "new application")
    local = RECORDS / HOST
    require(
        read(local / "manifest.json")
        == dict(lock_sha256=stamp, references=read(LOCAL / "inputs.json"))
        and digest(local / "after.sha256") == stamp,
        "host regression",
    )
    stage = CACHE / name
    materialize(stage)
    shutil.copytree(local, stage / "results/locked-m4")
    launch(stage, name)
    finish(stage, name, original)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=("preflight", "witness", "host", *JOBS))
    parser.add_argument("--original", required=True, type=Path)
    args = parser.parse_args()
    original = args.original.resolve()
    require(originals(original) == read(ORIGINAL / "before.json")["protected"], "protected files")
    require(verify() == digest(ORIGINAL / "after.sha256"), "completed primary runs")
    CACHE.mkdir(exist_ok=True)
    with (
        (CACHE / "modal.lock").open("a") as cloud_lock,
        (CACHE / "local.lock").open("a") as host_lock,
    ):
        for handle in (cloud_lock, host_lock):
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.group == "preflight":
            preflight()
        elif args.group == "witness":
            witness()
        elif args.group == "host":
            host(original)
        else:
            remote(original, args.group)


if __name__ == "__main__":
    main()
