# (c) 2026 Vlad-Andrei Pomirleanu
"""One-shot enrollment of every executable, criterion, and input digest."""

from bootstrap import start

if __name__ == "__main__":
    start()

import hashlib, sys, zipfile
from pathlib import Path
import numpy as np
from inputs import AUTHOR, read, serialize, manifest, REGISTER
from protect import digest, check

LOCK = Path("results/theta_code_lock/sha256_before_runs.txt")
PIN = LOCK.with_name("inventory.json")
ENROLLED = (
    "core",
    "src",
    "controls",
    "scripts",
    "protocol",
    "tests",
    "analysis",
    "verify_release.py",
)
EVIDENCE = (
    "results/phase",
    "results/development",
    "results/start.json",
    "results/qualification.json",
    "MATHEMATICS_THETA.md",
    "README.md",
)


def save_weights(path, arrays):
    if not arrays or any(not np.isfinite(a).all() for a in arrays.values()):
        raise ValueError("Invalid archive")
    path = Path(path)
    with path.open("xb") as file:
        np.savez(file, **arrays)
    with zipfile.ZipFile(path, mode="a") as z:
        z.comment = AUTHOR.encode()


def files(roots):
    for item in roots:
        p = Path(item)
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in p.rglob("*"):
                if "__pycache__" in f.parts or f.name == ".DS_Store":
                    continue
                if f.is_symlink():
                    raise ValueError("Unexpected link")
                if f.is_file():
                    yield f
        else:
            raise ValueError("Missing " + item)


def table(entries):
    return "".join(f"{digest(p)}  {p.as_posix()}\n" for p in sorted(entries))


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def sources():
    return table(files((*ENROLLED, "native/partition.dylib")))


def inventory():
    return table(files((*ENROLLED, "native/partition.dylib", *EVIDENCE)))


def verify():
    data = inventory()
    key = sha(data)
    if LOCK.read_text() != data or read(PIN) != dict(
        author=AUTHOR, count=len(data.splitlines()), sha256=key
    ):
        raise ValueError("Code lock mismatch")
    return key


def freeze():
    if LOCK.exists() or PIN.exists():
        raise ValueError("Lock already present")
    from evidence import phasecheck
    from register import verify_plans

    verify_plans()
    if read(REGISTER) != manifest() or read("results/start.json") != check():
        raise ValueError("Reference check failed")
    if phasecheck() != read("results/qualification.json"):
        raise ValueError("Phase 1 is incomplete")
    data = inventory()
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with LOCK.open("x") as f:
        f.write(data)
    with PIN.open("x") as f:
        f.write(serialize(dict(author=AUTHOR, count=len(data.splitlines()), sha256=sha(data))))
    return verify()


if __name__ == "__main__":
    print(freeze() if sys.argv[1:] == ["--freeze"] else verify())
