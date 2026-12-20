"""Freeze the implementation, tests, inputs and run plans before evaluation."""

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("results/lock")
BEFORE = ROOT / "before.sha256"
PROTECTED = Path("protocol/protected.sha256")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory():
    files = {Path("pyproject.toml"), PROTECTED}
    for pattern in (
        "src/omega/**/*.py",
        "tests/**/*.py",
        "protocol/locked-*.json",
        "protocol/*_splits.json",
        "protocol/scaledata.py",
    ):
        files.update(Path(".").glob(pattern))
    for name in (
        "acceptance",
        "design",
        "public",
        "benchmarks",
        "scaling",
        "modal_ledger",
        "kbc_summary",
        "kbc_parity",
    ):
        files.add(Path("protocol") / (name + ".json"))
    for name in ("lock", "cloud", "local", "legacy", "historical", "diagnose", "peak", "transfer"):
        files.add(Path("scripts") / (name + ".py"))
    return "".join(f"{digest(p)}  {p.as_posix()}\n" for p in sorted(files))


def verify():
    current = inventory()
    if current != BEFORE.read_text():
        raise ValueError("Source or protocol change after the lock")
    return digest(BEFORE)


def originals(folder):
    expected = {}
    for line in PROTECTED.read_text().splitlines():
        h, name = line.split("  ", 1)
        if name in expected or Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError(name)
        expected[name] = h
    actual = {name: digest(folder / name) for name in expected}
    changed = [name for name, h in actual.items() if h != expected[name]]
    if changed or len(actual) != 101:
        raise ValueError(f"Original file mismatch {changed}")
    return dict(count=len(actual), manifest=digest(PROTECTED), changed=changed)


def record(mode, folder):
    ROOT.mkdir(exist_ok=True, parents=True)
    checked = originals(folder)
    if mode == "before":
        with BEFORE.open("x") as f:
            f.write(inventory())
    h = verify()
    if mode == "after":
        (ROOT / "after.sha256").write_text(inventory())
    summary = dict(
        utc=datetime.now(timezone.utc).isoformat(),
        lock_sha256=h,
        entries=len(BEFORE.read_text().splitlines()),
        protected=checked,
    )
    (ROOT / (mode + ".json")).write_text(json.dumps(summary, indent=2) + "\n")
    return summary


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("before", "after", "check"))
    p.add_argument("--original", type=Path)
    args = p.parse_args()
    if args.mode == "check":
        print(verify())
        if args.original:
            print(originals(args.original))
    else:
        if not args.original:
            p.error("Original folder required")
        print(record(args.mode, args.original))
