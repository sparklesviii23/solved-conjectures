# (c) 2026 Vlad-Andrei Pomirleanu
"""Immutable source, design, split, qualification and input manifest."""

import json, sys
from pathlib import Path
from protect import digest, check

LOCK = Path("results/xi_code_lock/sha256_before_runs.txt")
AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"
ROOTS = (
    "src",
    "scripts",
    "tests",
    "protocol",
    "base/src",
    "base/tests",
    "base/protocol",
    "controls",
    "analysis",
)


def files():
    paths = set(Path("results").glob("*.npz"))
    for root in ROOTS:
        for p in Path(root).rglob("*"):
            if p.is_file() and p.suffix in (
                ".py",
                ".json",
                ".sha256",
                ".cu",
                ".metal",
                ".npz",
                ".toml",
            ):
                paths.add(p)
    return sorted(paths)


def manifest():
    return "".join(f"{digest(p)}  {p.as_posix()}\n" for p in files())


def evidence():
    root = Path("results")
    paths = [root / (k + ".json") for k in ("start", "archive_query", "pool", "partition", "fit")]
    for device, label in json.loads(Path("protocol/qualified.json").read_text()).items():
        if device in ("metal", "mlx", "cpu"):
            paths.extend(
                root / (k + "_" + device + ".json")
                for k in ("initial", "fitted", "duality", "gate")
            )
            paths.append(root / "components" / (device + ".json"))
            paths.extend(root / part / (device + ".log") for part in ("inherited", "components"))
        else:
            paths.extend((root / label).glob("*.json"))
    for folder in ("dev",):
        paths.extend(
            p for p in (root / folder).rglob("*") if p.is_file() and not p.name.startswith(".")
        )
    for folder in root.iterdir():
        if folder.is_dir() and folder.name.startswith(("preflight-", "qualification-")):
            paths.extend(folder.glob("*.json"))
    return {str(p): digest(p) for p in sorted(set(paths))}


def verify():
    if manifest() != LOCK.read_text():
        raise RuntimeError("Code lock mismatch")
    return digest(LOCK)


def verify_local():
    stamp = verify()
    if check() != json.loads(Path("results/start.json").read_text()):
        raise RuntimeError("Reference change")
    if evidence() != json.loads(Path("protocol/evidence.json").read_text())["sha256"]:
        raise RuntimeError("Qualification change")
    return stamp


def freeze():
    from phase import accepted
    from account import verify as account
    from verify_xi import read
    from holdout import metadata
    from lineage import build

    if LOCK.exists():
        raise ValueError("Lock exists")
    if not __debug__:
        raise ValueError("Enable assertion checks")
    checked = accepted()
    ledger = read("results/modal_ledger.json")
    account(ledger, read("protocol/previous.json"))
    for device in ("L4", "A100-80GB"):
        label = checked[device]["label"]
        if not any(
            j["phase"] == label and j["gpu"] == device and j["status"] == "completed"
            for j in ledger["jobs"]
        ):
            raise ValueError("Missing accelerator record")
    metadata(True)
    if build() != read("protocol/lineage.json"):
        raise ValueError("Baseline change")
    if check() != read("results/start.json"):
        raise ValueError("Reference change")
    Path("protocol/evidence.json").write_text(
        json.dumps(dict(author=AUTHOR, sha256=evidence()), indent=2, sort_keys=True) + "\n"
    )
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with LOCK.open("x") as f:
        f.write(manifest())
    stamp = verify_local()
    (LOCK.parent / "manifest.json").write_text(
        json.dumps(dict(author=AUTHOR, sha256=stamp, files=len(files())), indent=2) + "\n"
    )
    return stamp


if __name__ == "__main__":
    print(freeze() if sys.argv[1:] == ["freeze"] else verify_local())
