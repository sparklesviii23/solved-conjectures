"""Assemble the independent full-exponent patch and verify its source and inputs."""

import argparse
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from collect import read, require
from lock import digest, verify

from range_study import ORIGINAL, inventory, write

ROOT = Path("precision")
LOCAL = ROOT / "lock"
JOBS = ("locked-grid-l4", "locked-grid-a100")
HOST = "locked-grid-m4"
MODULES = ("dyadic", "cuda_grid", "metal_grid")
REPLAYS = ("parity", "challenge", "fit_parity", "fit_challenge")
VERSION = "0.1.1"


def files():
    verify()
    source = (ORIGINAL / "before.sha256").read_text().splitlines()
    items = {
        name: Path(name).read_bytes()
        for name in (line.split("  ", 1)[1] for line in source)
        if not name.startswith("protocol/locked-")
    }
    for label in ("locked-m4", *JOBS):
        items["protocol/" + label + ".json"] = (ROOT / (label + ".json")).read_bytes()
    for module in MODULES:
        items["src/omega/" + module + ".py"] = (ROOT / (module + ".py")).read_bytes()
    items["tests/test_grid.py"] = (ROOT / "test_grid.py").read_bytes()
    items["src/omega/grid_replay.py"] = (ROOT / "grid_replay.py").read_bytes()
    items["src/omega/grid_word.py"] = (ROOT / "witness.py").read_bytes()

    def replace(name, old, new):
        text = items[name].decode()
        require(text.count(old) == 1, "source location " + name)
        items[name] = text.replace(old, new).encode()

    replace("pyproject.toml", 'version = "0.1.0"', f'version = "{VERSION}"')
    name = "src/omega/parity.py"
    replace(
        name,
        '("save", "compare", "repeat")',
        '("save", "compare", "repeat", "word", "initialized", "fitted")',
    )
    replace(
        name,
        "    print(json.dumps(run(**vars(p.parse_args())), allow_nan=False))",
        """    args = p.parse_args()
    if args.mode == "word":
        from .grid_word import measure
        result = measure(args.device)
    elif args.mode in ("initialized", "fitted"):
        from .grid_replay import run as bundled
        result = bundled(args.device, args.mode, "challenge" if args.challenge else "parity", Path(args.folder))
    else:
        result = run(**vars(args))
    print(json.dumps(result, allow_nan=False))""",
    )
    return items


def inputs(target=None):
    """Regroup the exact NPY records, without converting any scalar."""
    obs = Path("references/observations.npz")
    weights = Path("example/weights.npz")
    require(
        digest(obs) == read("results/certificate.json")["observations"]["sha256"], "input arrays"
    )
    require(digest(weights) == read("example/fit.json")["sha256"], "fitted arrays")
    refs = {}
    locations = {
        "initialized": (Path("references"), "locked-m4"),
        "fitted": (Path("example/references"), "locked-fit-m4"),
    }
    for label, (folder, machine) in locations.items():
        refs[label] = read(Path("results") / machine / "manifest.json")["references"]
        for name, h in refs[label].items():
            require(digest(folder / name) == h, "reference " + label + " " + name)
    require(refs["initialized"].keys() == refs["fitted"].keys(), "complete inputs")
    result = {}
    if target is not None:
        target.mkdir(parents=True, exist_ok=False)
    for name in sorted(refs["initialized"]):
        sample = Path(name).stem
        stream = io.BytesIO()
        with ZipFile(stream, "w") as store:

            def add(path, prefix, select=""):
                with ZipFile(path) as arrays:
                    for part in sorted(arrays.namelist()):
                        if part == "key.npy" or not part.startswith(select):
                            continue
                        require(part.endswith(".npy") and "/" not in part, "array member")
                        header = ZipInfo(prefix + part[len(select) :])
                        header.create_system = 3
                        header.external_attr = 0o100644 << 16
                        store.writestr(header, arrays.read(part))

            add(obs, "x_", sample + "_")
            if sample == "val64":
                add(weights, "w_")
            for label, (folder, _) in locations.items():
                add(folder / name, label + "_")
        result[name] = hashlib.sha256(stream.getvalue()).hexdigest()
        if target is not None:
            (target / name).write_bytes(stream.getvalue())
    return result


def builder():
    return {
        str(p): digest(p)
        for p in (
            Path("scripts/precision.py"),
            Path("scripts/run_precision.py"),
            Path("scripts/staged.py"),
        )
    }


def check(full=True):
    listing = LOCAL / "before.sha256"
    stamp = digest(listing)
    require(inventory(files()) == listing.read_text(), "revision inventory")
    require(read(LOCAL / "before.json")["lock_sha256"] == stamp, "revision digest")
    require(read(LOCAL / "builder.json") == builder(), "revision assembly scripts")
    if full:
        require(read(LOCAL / "inputs.json") == inputs(), "bundled reference digests")
    return stamp


def freeze(original):
    require(original and not LOCAL.exists(), "fresh revision lock")
    items = files()
    refs = inputs()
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
            inventory(items) == (root / ORIGINAL / "before.sha256").read_text(), "full coverage"
        )
        shutil.copytree(root / ORIGINAL, LOCAL)
        for key, data in [("builder", builder()), ("inputs", refs)]:
            (LOCAL / (key + ".json")).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    print(check())


def materialize(root, locked=True):
    require(not root.exists(), "new destination")
    if locked:
        check(full=False)
    write(root, files())
    if locked:
        shutil.copytree(LOCAL, root / ORIGINAL)
    refs = inputs(root / ".cache/references")
    if locked:
        require(read(LOCAL / "inputs.json") == refs, "materialized reference digests")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("freeze", "check", "export"))
    parser.add_argument("--original", type=Path)
    parser.add_argument("--to", type=Path)
    options = parser.parse_args()
    if options.mode == "freeze":
        freeze(options.original)
    elif options.mode == "check":
        print(check())
    else:
        require(options.to is not None, "fresh export path")
        materialize(options.to)
        print("Exported version", VERSION, check())


if __name__ == "__main__":
    main()
