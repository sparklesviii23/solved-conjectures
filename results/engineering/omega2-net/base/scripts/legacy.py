"""Run the original suite in an isolated tree. Leave the protected files in place."""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from lock import digest, originals


def run(folder):
    before = originals(folder)
    dest = Path("results/legacy")
    dest.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PYTHONPATH="src", PYTHONDONTWRITEBYTECODE="1")
    env.pop("KBC_INVARIANTS_OUT", None)
    with tempfile.TemporaryDirectory(dir=".cache") as path:
        root = Path(path)
        for directory in ("src", "tests"):
            shutil.copytree(
                folder / directory, root / directory, ignore=shutil.ignore_patterns("__pycache__")
            )
        (root / "data").mkdir()
        for name in ("bench_a_train.pkl", "bench_a_val.pkl", "bench_a_test.pkl"):
            src = folder / "data" / name
            if src.is_file():
                shutil.copyfile(src, root / "data" / name)
        (root / "results").mkdir()
        hashes = {str(p.relative_to(root)): digest(p) for p in sorted(root.rglob("*.py"))}
        p = subprocess.run(
            [
                sys.executable,
                "-B",
                "-m",
                "pytest",
                "tests",
                "-q",
                "-p",
                "no:cacheprovider",
                "--tb=short",
            ],
            cwd=root,
            env=env,
            capture_output=True,
            text=True,
            timeout=420,
        )
        if p.returncode:
            print(p.stdout, p.stderr)
            raise RuntimeError("Legacy tests failed")
        for record in (root / "results").glob("*.json"):
            shutil.copyfile(record, dest / record.name)
        summary = dict(
            before=before, after=originals(folder), output=p.stdout.strip(), sources=hashes
        )
    (dest / "tests.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(summary["output"])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path)
    Path(".cache").mkdir(exist_ok=True)
    run(p.parse_args().folder)
