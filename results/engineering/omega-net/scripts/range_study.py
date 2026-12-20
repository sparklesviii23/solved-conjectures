"""Materialize the separately locked range study in a clean working directory."""

import argparse
import hashlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from collect import read, require
from lock import digest, verify

STUDY = Path("range_study")
PLAN = STUDY / "plan.json"
LABEL = "locked-range-l4"
ORIGINAL = Path("results/lock")
LOCAL = STUDY / "lock"


def files():
    """Rebuild the exact source inventory from the frozen files and explicit changes."""
    verify()
    items = {
        p: Path(p).read_bytes()
        for p in (
            l.split("  ", 1)[1] for l in (ORIGINAL / "before.sha256").read_text().splitlines()
        )
    }

    def amend(module, old, new):
        path = "src/omega/" + module + ".py"
        blob = items[path].decode()
        require(blob.count(old) == 1, "one insertion at " + module)
        items[path] = blob.replace(old, new).encode()

    line = "    d = prior * (o.xp.sqrt(1 + a * a) + a) * o.float(mask)"
    amend(
        "geometry",
        line,
        line + '\n    if b["task"] == "R1":\n'
        "        from .range_response import contract\n"
        "        d = contract(o, gap, raw[..., 0], amplitude, prior, d, mask)",
    )
    amend("training", "def predict(self, b):", "def predict(self, b, details=False):")
    amend("training", 'return out["X"]', 'return out if details else out["X"]')
    amend("benchmark", "def evaluate(tr, examples):", "def evaluate(tr, examples, details=False):")
    amend(
        "benchmark",
        "        x = tr.predict(b)",
        '        inspect = details and tr.task == "R1"\n'
        "        result = tr.predict(b, details=inspect)\n"
        '        x = result["X"] if inspect else result\n'
        "        if not inspect:\n            del result",
    )
    diag = "        row.update(diagnostics(tr.task, x, e))"
    amend(
        "benchmark",
        diag,
        diag + "\n        if inspect:\n"
        "            from .range_response import audit\n"
        '            row["range"] = audit(o, result, e["X"])\n'
        "            del result",
    )
    amend(
        "benchmark",
        'out = {"full": evaluate(tr, samples)}',
        'out = {"full": evaluate(tr, samples, details=True)}',
    )
    amend(
        "benchmark",
        "rows = evaluate(tr, subset(split))",
        "rows = evaluate(tr, subset(split), details=True)",
    )
    items["src/omega/range_response.py"] = (STUDY / "range_response.py").read_bytes()
    items["tests/test_range.py"] = (STUDY / "checks.py").read_bytes()
    items[f"protocol/{LABEL}.json"] = PLAN.read_bytes()
    return items


def inventory(items):
    return "".join(
        f"{hashlib.sha256(blob).hexdigest()}  {name}\n" for name, blob in sorted(items.items())
    )


def write(folder, items):
    for name, blob in items.items():
        dest = folder / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("xb") as f:
            f.write(blob)


def check():
    items = files()
    listing = LOCAL / "before.sha256"
    stamp = digest(listing)
    require(inventory(items) == listing.read_text(), "range study implementation")
    record = read(LOCAL / "before.json")
    require(record["lock_sha256"] == stamp, "range study digest")
    require(record["protected"] == read(ORIGINAL / "before.json")["protected"], "protection")
    require(
        (LOCAL / "builder.sha256").read_text() == digest(Path(__file__)) + "\n", "builder identity"
    )
    return stamp


def materialize(folder):
    check()
    write(folder, files())
    shutil.copytree(LOCAL, folder / ORIGINAL)


def freeze(original):
    require(original and not LOCAL.exists(), "new study lock")
    items = files()
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        write(root, items)
        subprocess.run(
            [
                sys.executable,
                "-B",
                "scripts/lock.py",
                "before",
                "--original",
                str(original.resolve()),
            ],
            cwd=root,
            check=True,
        )
        require(
            inventory(items) == (root / ORIGINAL / "before.sha256").read_text(),
            "range lock coverage",
        )
        shutil.copytree(root / ORIGINAL, LOCAL)
        (LOCAL / "builder.sha256").write_text(digest(Path(__file__)) + "\n")
    print(check())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "prepare", "check"))
    parser.add_argument("--original", type=Path)
    parser.add_argument("--directory", type=Path)
    args = parser.parse_args()
    if args.mode == "freeze":
        freeze(args.original)
    elif args.mode == "prepare":
        require(args.directory and not args.directory.exists(), "fresh destination")
        materialize(args.directory)
        print(args.directory, check())
    else:
        print(check())


if __name__ == "__main__":
    main()
