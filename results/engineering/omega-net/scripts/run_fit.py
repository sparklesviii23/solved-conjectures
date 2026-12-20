"""Serial training and numerical probes for one additional validation checkpoint."""

import argparse
import fcntl
import os
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import local
from collect import read, require, write
from fitted import (
    JOBS,
    LOCK,
    MODEL,
    ORIGINAL,
    ROOT,
    STUDY,
    WEIGHTS,
    check,
    design,
    materialize,
    parameters,
    verify_design,
)
from lock import digest, originals, verify
from staged import LEDGER, launch

WORK = Path(".cache/fit-run")
HOST = Path("results/locked-fit-m4")


def utc():
    return datetime.now(timezone.utc).isoformat()


def preregister():
    verify()
    record = ROOT / "design.sha256"
    with record.open("x") as f:
        f.write(design())
    print(verify_design(), flush=True)
    write(ROOT / "design.json", dict(utc=utc(), sha256=verify_design(), lock=verify()))


def train():
    plan = read(STUDY)
    verify_design()
    require(not WEIGHTS.exists() and not MODEL.exists(), "new fitted model")
    start = utc()
    print("Starting", plan["task"], plan["clock_s"], "s validation fit", flush=True)
    output = local.run("example", plan["command"], plan["timeout_s"])
    path = ROOT / "training_result.json"
    write(path, output)
    require(output["status"] == "complete", path)
    result = output["payload"]
    require(
        result["split"] == "val"
        and result["seed"] == plan["seed"]
        and result["budget"] == plan["clock_s"]
        and result["task"] == plan["task"],
        "validation fit",
    )
    record = dict(
        utc=utc(),
        start=start,
        lock_sha256=verify(),
        seed=plan["seed"],
        design_sha256=verify_design(),
        sha256=digest(WEIGHTS),
        training_sha256=digest(path),
        **parameters(),
    )
    write(MODEL, record)
    print("Completed", result["steps"], "updates. Saved", result["best_step"], flush=True)


def host(original):
    require(not LOCK.exists() and not WORK.exists() and not HOST.exists(), "new host measurement")
    materialize(WORK)
    subprocess.run(
        [sys.executable, "-B", "scripts/lock.py", "before", "--original", str(original)],
        cwd=WORK,
        check=True,
    )
    shutil.copytree(WORK / ORIGINAL, LOCK)
    print(check(), flush=True)
    env = dict(os.environ, PYTHONPATH="src:protocol", PYTHONDONTWRITEBYTECODE="1")
    subprocess.run(
        [sys.executable, "-B", "-u", "scripts/local.py", "checks"], cwd=WORK, check=True, env=env
    )
    shutil.copytree(WORK / "results/locked-m4", HOST)
    shutil.copytree(WORK / ".cache/references", ROOT / "references")
    print(check(), flush=True)


def remote(original, label):
    stamp = check()
    ledger = read(LEDGER)
    require(
        ledger["running_containers"] == 0 and ledger["jobs"][-1]["status"] == "completed",
        "prior shutdown",
    )
    require(
        label in JOBS and all(j.get("phase") != label for j in ledger["jobs"]),
        "new cloud measurement",
    )
    if label == JOBS[-1]:
        require(ledger["jobs"][-1]["phase"] == JOBS[0], "job sequence")
    manifest = read(HOST / "manifest.json")
    require(manifest["lock_sha256"] == stamp, "host sources")
    for name, h in manifest["references"].items():
        require(digest(ROOT / "references" / name) == h, "fitted input " + name)
    work = Path(".cache") / label
    require(not work.exists(), "new stage")
    materialize(work)
    shutil.copytree(LOCK, work / ORIGINAL)
    shutil.copytree(HOST, work / "results/locked-m4")
    shutil.copytree(ROOT / "references", work / ".cache/references")
    launch(work, label)
    subprocess.run(
        [sys.executable, "-B", "scripts/lock.py", "after", "--original", str(original)],
        cwd=work,
        check=True,
    )
    dest = Path("results") / label
    for name in ("after.sha256", "after.json"):
        shutil.copyfile(work / ORIGINAL / name, dest / name)
    require(digest(dest / "after.sha256") == stamp, "post-run sources")
    print("Checked", label, stamp)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "train", "host", *JOBS))
    parser.add_argument("--original", type=Path, required=True)
    args = parser.parse_args()
    original = args.original.resolve()
    require(originals(original) == read(ORIGINAL / "before.json")["protected"], "protected sources")
    if args.mode == "freeze":
        preregister()
        return
    with (
        Path(".cache/modal.lock").open("a") as cloud_lock,
        Path(".cache/local.lock").open("a") as host_lock,
    ):
        for fp in (cloud_lock, host_lock):
            fcntl.flock(fp, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.mode == "train":
            train()
        elif args.mode == "host":
            host(original)
        else:
            remote(original, args.mode)


if __name__ == "__main__":
    main()
