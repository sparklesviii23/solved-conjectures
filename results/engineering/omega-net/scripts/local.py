"""Run one guarded process at a time and retain the result of every command."""

import argparse
import fcntl
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from lock import digest, verify

BASE = Path("results/locked-m4")
PLAN = Path("protocol/locked-m4.json")


def write(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    tmp.replace(path)


def run(key, args, timeout):
    env = dict(
        os.environ,
        PYTHONDONTWRITEBYTECODE="1",
        PYTHONPATH=os.pathsep.join(("src", "protocol")),
        OMP_NUM_THREADS="2",
        OPENBLAS_NUM_THREADS="1",
        MKL_NUM_THREADS="1",
        VECLIB_MAXIMUM_THREADS="2",
    )
    start = time.monotonic_ns()
    try:
        p = subprocess.run(
            [sys.executable, "-B", "-m", *args],
            capture_output=True,
            text=True,
            env=env,
            timeout=timeout,
        )
        if p.returncode:
            err = (p.stdout + p.stderr)[-3000:].replace(str(Path.home()), "~")
            row = dict(status="error", exit_code=p.returncode, error=err)
        elif args[0] == "pytest":
            row = dict(status="complete", output=p.stdout[-2000:])
        else:
            row = dict(status="complete", payload=json.loads(p.stdout))
    except subprocess.TimeoutExpired:
        row = dict(status="error", error="Process timeout")
    return dict(key=key, duration_ns=time.monotonic_ns() - start, **row)


def suite(group):
    stamp = verify()
    plan = json.loads(PLAN.read_text())
    BASE.mkdir(exist_ok=True, parents=True)
    file = BASE / "manifest.json"
    manifest = dict(lock_sha256=stamp, references={})
    if file.exists():
        manifest = json.loads(file.read_text())
        if manifest["lock_sha256"] != stamp:
            raise RuntimeError("Lock change")
    write(BASE / "plan.json", plan)
    write(BASE / "source.json", {str(p): digest(p) for p in sorted(Path("src/omega").glob("*.py"))})
    write(file, manifest)
    for key, args, seconds in plan["commands"]:
        if group != "all" and key not in plan["groups"][group]:
            continue
        dest = BASE / (key + ".json")
        if dest.exists():
            if json.loads(dest.read_text())["status"] != "complete":
                raise RuntimeError("Inspect the failed record " + str(dest))
            continue
        if verify() != stamp:
            raise RuntimeError("Lock change")
        print("Starting", key, flush=True)
        row = run(key, args, seconds)
        write(dest, row)
        print(key, row["status"], round(row["duration_ns"] / 1e9, 3), flush=True)
        if row["status"] != "complete":
            raise RuntimeError("Inspect " + str(dest))
        if key in ("parity", "challenge"):
            prefix = "val" if key == "parity" else "challenge"
            files = sorted(Path(".cache/references").glob(prefix + "*.npz"))
            if len(files) != len(row["payload"]["rows"]):
                raise ValueError("Reference count differs")
            manifest["references"].update({p.name: digest(p) for p in files})
            write(file, manifest)
    verify()


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("group", choices=("checks", "scale", "train", "all"))
    args = p.parse_args()
    Path(".cache").mkdir(exist_ok=True)
    with open(".cache/local.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        suite(args.group)
