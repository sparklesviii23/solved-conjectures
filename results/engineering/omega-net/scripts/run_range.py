"""Run a separately locked measurement with the same serialized cost ledger."""

import argparse
import fcntl
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from collect import read, require
from lock import originals, verify
from staged import LEDGER, launch

from range_study import LABEL, LOCAL, ORIGINAL, check, materialize

WORK = Path(".cache/range-run")


def stage(original):
    check()
    require(originals(original) == read(LOCAL / "before.json")["protected"], "protection")
    if not WORK.exists():
        materialize(WORK)
    subprocess.run(
        [sys.executable, "-B", "scripts/lock.py", "check", "--original", str(original)],
        cwd=WORK,
        check=True,
    )
    require(
        (WORK / ORIGINAL / "before.sha256").read_bytes() == (LOCAL / "before.sha256").read_bytes(),
        "materialized file identity",
    )


def host(original, engine):
    stage(original)
    env = dict(os.environ, PYTHONPATH="src:protocol", PYTHONDONTWRITEBYTECODE="1")
    out = Path("range_study") / (engine + ".json")
    require(not out.exists(), "host record already exists")
    p = subprocess.run(
        [sys.executable, "-B", "-m", "pytest", "-q", "--engine", engine, "--tb=short"],
        capture_output=True,
        text=True,
        cwd=WORK,
        env=env,
        timeout=500,
    )
    print(p.stdout, p.stderr)
    p.check_returncode()
    record = dict(engine=engine, output=p.stdout, lock_sha256=check(), exit_code=p.returncode)
    out.write_text(json.dumps(record, indent=2) + "\n")


def run(original):
    stage(original)
    prior = read(LEDGER)
    require(
        prior["running_containers"] == 0
        and prior["jobs"][-1].get("phase") == "locked-ad-l4"
        and prior["jobs"][-1]["status"] == "completed",
        "previous job completion",
    )
    for device in ("cpu", "metal"):
        report = read(Path("range_study") / (device + ".json"))
        require(
            report["exit_code"] == 0 and report["lock_sha256"] == check(), "host tests " + device
        )
    launch(WORK, LABEL)
    subprocess.run(
        [sys.executable, "-B", "scripts/lock.py", "after", "--original", str(original)],
        cwd=WORK,
        check=True,
    )
    for name in ("after.json", "after.sha256"):
        shutil.copyfile(WORK / ORIGINAL / name, LOCAL / name)
    require(
        (LOCAL / "before.sha256").read_bytes() == (LOCAL / "after.sha256").read_bytes(),
        "range study source check",
    )
    require(verify() == read(ORIGINAL / "before.json")["lock_sha256"], "primary lock")
    print("Both implementations verified")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("cpu", "metal", "cloud"))
    p.add_argument("--original", type=Path, required=True)
    args = p.parse_args()
    with Path(".cache/modal.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.mode == "cloud":
            run(args.original.resolve())
        else:
            host(args.original.resolve(), args.mode)
