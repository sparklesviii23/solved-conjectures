"""Package v3 tree and pinned-primal replays as a dependency-free zipapp."""

import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

HERE = Path(__file__).resolve().parent
V2 = HERE.parent / "flag-sos-engine-v2"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gate", type=Path, required=True)
    parser.add_argument("--tree", type=Path, action="append", default=[])
    parser.add_argument("--primal", type=Path, action="append", default=[])
    parser.add_argument("--pin-grid", type=Path, action="append", default=[])
    parser.add_argument("--law", type=Path, action="append", nargs=2, default=[],
                        metavar=("LAW", "PRIMAL"))
    parser.add_argument("--extended", type=Path, action="append", default=[], metavar="PRIMAL")
    parser.add_argument("--spectral", type=Path, action="append", default=[], metavar="PRIMAL")
    parser.add_argument("--ratio", type=Path, action="append", default=[])
    parser.add_argument("--conditional", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path, default=HERE / "verify_flag_sos_v3.pyz")
    args = parser.parse_args()
    index = {"format": "flag-sos-v3-replay-1", "trees": [], "primals": [],
             "laws": [], "extended": [], "spectral": [], "ratios": [],
             "conditional": [], "pin_grids": []}
    temporary = args.output.with_suffix(".staging.pyz")
    with ZipFile(temporary, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        archive.writestr("__main__.py", "import sys\nfrom verify_v3 import main\nsys.exit(main())\n")
        for name in ("verify_v3.py", "model_v3.py", "structural_gate.py"):
            archive.write(HERE / name, name)
        for name in ("model_v2.py", "legacy_model.py", "verify_flag_sos_v2.py"):
            archive.write(V2 / name, name)
        archive.write(args.gate, "gate.json")
        primal_names = {}

        def archive_primal(path):
            path = path.resolve()
            if path not in primal_names:
                name = f"primals/{len(primal_names)}.json"
                archive.write(path, name)
                primal_names[path] = name
                index["primals"].append(name)
            return primal_names[path]

        for path in args.primal:
            archive_primal(path)
        for kind, paths in (("trees", args.tree), ("ratios", args.ratio),
                            ("conditional", args.conditional), ("pin_grids", args.pin_grid),
                            ("spectral", args.spectral)):
            for ordinal, path in enumerate(paths):
                extension = ".json.gz" if path.suffix == ".gz" else ".json"
                name = f"{kind}/{ordinal}{extension}"
                archive.write(path, name)
                index[kind].append(name)
        if args.law:
            archive.write(HERE / "law_verify.py", "law_verify.py")
        for ordinal, (law, primal) in enumerate(args.law):
            name = f"laws/{ordinal}.json"
            archive.write(law, name)
            index["laws"].append([name, archive_primal(primal)])
        if args.extended:
            archive.write(HERE / "extended_diagnostic.py", "extended_diagnostic.py")
            index["extended"] = [archive_primal(path) for path in args.extended]
        if args.spectral:
            for name in ("strengthened_single_draw.py", "single_draw.py", "spectral_diagnostic.py"):
                archive.write(HERE / name, name)
            archive.write(V2 / "solve_v2.py", "solve_v2.py")
        if args.ratio:
            archive.write(HERE / "ratio_proof.py", "ratio_proof.py")
        if args.conditional:
            archive.write(HERE / "conditional_proof.py", "conditional_proof.py")
        if args.ratio or args.conditional:
            inherited = V2 / "verify_recovery_v2.pyz"
            archive.write(inherited, "inherited/verify_recovery_v2.pyz")
            with ZipFile(inherited) as original:
                archive.writestr("inherited_switch.py", original.read("switch.py"))
        if args.pin_grid:
            archive.write(HERE / "pinned_grid.py", "pinned_grid.py")
        archive.writestr("replay.json", json.dumps(index, sort_keys=True))
    temporary.replace(args.output)


if __name__ == "__main__":
    main()
