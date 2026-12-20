"""Reproduce the full-exponent release including scalar Metal arithmetic."""

import argparse
import fcntl
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from collect import read, require, write
from lock import digest, originals, verify
from run_precision import CACHE, ENGINE, RECORDS, environment
from staged import LEDGER, launch

import precision as prior
from range_study import ORIGINAL, inventory
from range_study import write as populate

ROOT = prior.ROOT
LOCAL = ROOT / "release"
FAILED = ROOT / "attempt"
HOST, JOBS, REPLAYS = prior.HOST, prior.JOBS, prior.REPLAYS
VERSION = "0.1.2"


def files():
    prior.check(full=False)
    items = prior.files()
    path = "src/omega/metal_grid.py"
    source = items[path].decode()
    for operation, arg in [("encode", "x"), ("decode", "state")]:
        title = f"def {operation}({arg}, e, bits):\n"
        require(source.count(title) == 1, "scalar entry")
        # A scalar kernel input has no subscript. Restore its rank after evaluation.
        source = source.replace(
            title,
            title + f"    if {arg}.ndim == 0:\n"
            f"        return {operation}({arg}.reshape(1), e, bits).reshape(())\n",
        )
    items[path] = source.encode()
    items["tests/test_scalar.py"] = (ROOT / "test_scalar.py").read_bytes()
    items["pyproject.toml"] = items["pyproject.toml"].replace(
        f'version = "{prior.VERSION}"'.encode(), f'version = "{VERSION}"'.encode()
    )
    return items


def previous():
    stamp = prior.check(full=False)
    require(
        digest(FAILED / "after.sha256") == stamp
        and read(FAILED / "after.json")["lock_sha256"] == stamp,
        "prior verification",
    )
    record = read(FAILED / "tests_metal.json")
    require(
        record["status"] == "error"
        and "test_dyadic_counterexample" in record["error"]
        and "subscripted value" in record["error"],
        "prior scalar compilation record",
    )
    return stamp


def metadata():
    return dict(
        builder=digest(Path(__file__)),
        previous=previous(),
        prior_records={
            p.name: digest(p)
            for p in sorted(FAILED.iterdir())
            if p.is_file() and p.suffix in {".json", ".sha256"}
        },
    )


def check(full=True):
    stamp = digest(LOCAL / "before.sha256")
    require(inventory(files()) == (LOCAL / "before.sha256").read_text(), "revision inventory")
    require(read(LOCAL / "before.json")["lock_sha256"] == stamp, "revision digest")
    require(read(LOCAL / "origin.json") == metadata(), "revision assembly")
    require(read(LOCAL / "inputs.json") == read(prior.LOCAL / "inputs.json"), "same input groups")
    if full:
        prior.check()
    return stamp


def materialize(root, locked=True):
    require(not root.exists(), "new destination")
    if locked:
        check(full=False)
    populate(root, files())
    if locked:
        shutil.copytree(LOCAL, root / ORIGINAL)
    refs = prior.inputs(root / ".cache/references")
    require(read(prior.LOCAL / "inputs.json") == refs, "materialized reference digests")


def snapshot(work, action, original):
    subprocess.run(
        [sys.executable, "-B", "scripts/lock.py", action, "--original", str(original)],
        cwd=work,
        check=True,
    )


def freeze(original):
    require(not LOCAL.exists(), "fresh release lock")
    prior.check()
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        populate(root, files())
        snapshot(root, "before", original)
        require(
            inventory(files()) == (root / ORIGINAL / "before.sha256").read_text(),
            "revision coverage",
        )
        shutil.copytree(root / ORIGINAL, LOCAL)
        write(LOCAL / "origin.json", metadata())
        shutil.copyfile(prior.LOCAL / "inputs.json", LOCAL / "inputs.json")
    print(check())


def preflight():
    require(not LOCAL.exists(), "development controls completed before the new lock")
    with tempfile.TemporaryDirectory(dir=CACHE) as folder:
        work = Path(folder) / "tree"
        materialize(work, locked=False)
        for engine in ENGINE:
            print("Full controls", engine, flush=True)
            subprocess.run(
                [sys.executable, "-B", "-m", "pytest", "-q", "--engine", engine, "--tb=short"],
                cwd=work,
                env=environment(),
                timeout=180,
                check=True,
            )
        for mode in ("word", "initialized", "fitted"):
            p = subprocess.run(
                [sys.executable, "-B", "-m", "omega.parity", "metal", mode],
                capture_output=True,
                text=True,
                cwd=work,
                env=environment(),
                timeout=100,
            )
            if p.returncode:
                raise RuntimeError(p.stderr)
            row = json.loads(p.stdout)
            print(
                mode,
                row.get("code")
                if mode == "word"
                else [v["cross"]["identical"] for v in row["rows"].values()],
            )


def run(name, original):
    stamp = check()
    folder = RECORDS / name
    require(not folder.exists(), "fresh result")
    stage = CACHE / name
    materialize(stage)
    if name == HOST:
        subprocess.run(
            [sys.executable, "-B", "-u", "scripts/local.py", "checks"],
            cwd=stage,
            env=environment(),
            check=True,
        )
        shutil.copytree(stage / "results/locked-m4", folder)
    else:
        ledger = read(LEDGER)
        last = ledger["jobs"][-1]
        require(
            ledger["running_containers"] == 0 and last["status"] == "completed", "idle workspace"
        )
        require(
            last["phase"] == ("locked-fit-a100" if name == JOBS[0] else JOBS[0]),
            "application order",
        )
        require(all(j.get("phase") != name for j in ledger["jobs"]), "new application")
        require(
            read(RECORDS / HOST / "manifest.json")
            == dict(lock_sha256=stamp, references=read(LOCAL / "inputs.json"))
            and digest(RECORDS / HOST / "after.sha256") == stamp,
            "local revision test",
        )
        shutil.copytree(RECORDS / HOST, stage / "results/locked-m4")
        launch(stage, name)
    snapshot(stage, "after", original)
    for f in ("after.sha256", "after.json"):
        shutil.copyfile(stage / ORIGINAL / f, folder / f)
    require(digest(folder / "after.sha256") == check(), "unchanged revision")
    print("Verified", name, stamp, flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=("check", "export", "preflight", "freeze", "host", *JOBS))
    parser.add_argument("--original", type=Path)
    parser.add_argument("--to", type=Path)
    args = parser.parse_args()
    if args.group == "check":
        print(check())
        return
    if args.group == "export":
        require(args.to is not None, "fresh export path")
        materialize(args.to)
        print("Exported version", VERSION, check())
        return
    require(args.original is not None, "protected sources")
    original = args.original.resolve()
    require(
        originals(original) == read(ORIGINAL / "before.json")["protected"], "source verification"
    )
    require(verify() == digest(ORIGINAL / "after.sha256"), "original run closure")
    CACHE.mkdir(exist_ok=True)
    with (
        (CACHE / "modal.lock").open("a") as cloud_lock,
        (CACHE / "local.lock").open("a") as host_lock,
    ):
        for handle in (cloud_lock, host_lock):
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.group == "preflight":
            preflight()
        elif args.group == "freeze":
            freeze(original)
        else:
            run(HOST if args.group == "host" else args.group, original)


if __name__ == "__main__":
    main()
