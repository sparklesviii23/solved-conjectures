"""Replay exact box partitions and Flag-SOS leaf certificates."""

import argparse
import gzip
import json
from decimal import Decimal
from fractions import Fraction
from math import prod
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import BadZipFile, ZipFile

from model_v3 import COORDINATES, MODES, build_model, global_box, trace_ratio
from verify_flag_sos_v2 import (
    VerificationError, check_certificate, check_primal, evaluate, exact,
    invalid_json_constant, object_without_duplicate_keys, require,
)

TREE_FORMAT = "flag-sos-v3-tree-1"
PRIMAL_FORMAT = "flag-sos-v3-pinned-primal-1"


def decode_json(data, *, container=dict):
    value = json.loads(
        data, object_pairs_hook=object_without_duplicate_keys,
        parse_float=Decimal, parse_constant=invalid_json_constant,
    )
    require(type(value) is container, f"Expected a JSON {container.__name__}")
    return value


def exact_box(value):
    require(isinstance(value, list), "Expected a list of box axes")
    bounds = []
    for interval in value:
        require(isinstance(interval, list) and len(interval) == 2, "Invalid box interval")
        lower, upper = map(exact, interval)
        require(lower <= upper, "Reversed box interval")
        bounds.append((lower, upper))
    return tuple(bounds)


def model_parameters(data):
    v = exact(data.get("v"))
    require(0 < v < 1, f"Visibility outside (0, 1): {v}")
    mode = data.get("mode")
    require(mode in MODES, f"Unsupported model mode {mode!r}")
    return v, mode


def volume(box):
    return prod(upper - lower for lower, upper in box)


def verify_tree(manifest):
    require(manifest.get("format") == TREE_FORMAT, "Unsupported branch tree format")
    v, mode = model_parameters(manifest)
    root = exact_box(manifest.get("root_box"))
    require(root == tuple(global_box(v)), "Root differs from the exact global box")
    full_volume = volume(root)
    require(full_volume > 0, "Global box has zero volume")

    stack = [("r", root, manifest.get("tree"))]
    certified_volume = Fraction(0)
    partition_volume = Fraction(0)
    minimum_margin = None
    certified = unresolved = nonzero_blocks = 0
    while stack:
        path, box, node = stack.pop()
        require(type(node) is dict, f"{path}: missing or malformed node")
        if "box" in node:
            require(exact_box(node["box"]) == box, f"{path}: claimed box differs from inherited box")
        if "status" not in node:
            require({"axis", "split", "left", "right"} <= node.keys()
                    and "certificate" not in node, f"{path}: malformed binary branch")
            axis = node["axis"]
            require(type(axis) is int and 0 <= axis < len(box), f"{path}: invalid split axis")
            split = exact(node["split"])
            lower, upper = box[axis]
            require(lower < split < upper, f"{path}: split is not strictly interior")
            # The children share precisely the splitting face. Their union is
            # the parent, including its entire boundary and every corner.
            left = (*box[:axis], (lower, split), *box[axis + 1:])
            right = (*box[:axis], (split, upper), *box[axis + 1:])
            stack.extend(((path + "1", right, node["right"]), (path + "0", left, node["left"])))
            continue

        require(not {"axis", "split", "left", "right"} & node.keys(),
                f"{path}: a terminal node cannot contain split data")
        leaf_volume = volume(box)
        partition_volume += leaf_volume
        if node["status"] == "unresolved":
            require("certificate" not in node, f"{path}: unresolved leaf has a certificate")
            unresolved += 1
            continue
        require(node["status"] == "certified", f"{path}: unknown leaf status")
        certificate = node.get("certificate")
        require(type(certificate) is dict, f"{path}: missing exact dual")
        require(exact(certificate.get("v")) == v and certificate.get("stage") == mode,
                f"{path}: dual metadata differs from tree mode or visibility")
        try:
            result = check_certificate(certificate, build_model(v, mode, box))
        except VerificationError as exc:
            raise VerificationError(f"{path}: {exc}") from exc
        minimum_margin = result.margin if minimum_margin is None else min(minimum_margin, result.margin)
        certified_volume += leaf_volume
        nonzero_blocks += result.nonzero_blocks
        certified += 1

    require(partition_volume == full_volume, "Leaves do not partition the exact global volume")
    require(unresolved or certified_volume == full_volume, "Certified leaves do not cover the global volume")
    for key, value in (("certified", certified), ("unresolved", unresolved)):
        if key in manifest:
            require(type(manifest[key]) is int and manifest[key] == value,
                    f"Manifest's declared {key} count differs from exact traversal")
    return {
        "mode": mode,
        "v": str(v),
        "exact_partition": True,
        "certified": certified,
        "unresolved": unresolved,
        "certificate_coverage": str(certified_volume / full_volume),
        "minimum_margin": str(minimum_margin) if minimum_margin is not None else None,
        "nonzero_dual_blocks": nonzero_blocks,
    }


def verify_primal(document):
    require(document.get("format") == PRIMAL_FORMAT, "Unsupported v3 pinned primal format")
    v, mode = model_parameters(document)
    box = exact_box(document.get("box"))
    global_bounds = tuple(global_box(v))
    require(len(box) in (3, len(global_bounds)), "Pinned box dimension is invalid")
    pinned = sum(lo == hi for lo, hi in box)
    require(pinned > 0, "Primal witness has no pinned coordinates")
    require(all(a <= lo <= hi <= b for (lo, hi), (a, b) in zip(box, global_bounds)),
            "Pinned box extends outside the exact global box")
    certificate = document.get("certificate")
    require(type(certificate) is dict, "Missing exact primal certificate")
    require(exact(certificate.get("v")) == v and certificate.get("stage") == mode,
            "Primal metadata differs from point mode or visibility")
    model = build_model(v, mode, box)
    moments = check_primal(certificate, model)
    coordinates = {axis: evaluate(model["coordinates"][axis][0], moments) for axis in COORDINATES}
    defects = {
        axis: str(evaluate(model["coordinates"][axis][1], moments) - mean**2)
        for axis, mean in coordinates.items()
    }
    return {
        "mode": mode,
        "v": str(v),
        "pinned_coordinates": pinned,
        "moments": len(moments),
        "scalars": {axis: str(mean) for axis, mean in coordinates.items()},
        "self_factorization_defects": defects,
    }


def verify_spectral_primal(document):
    from strengthened_single_draw import law_model

    require(document.get("format") == "flag-sos-v3-spectral-law-primal-1",
            "Unsupported spectral primal format")
    v, mode = model_parameters(document)
    contact = document.get("contact", False)
    require(type(contact) is bool, "Invalid contact geometry switch")
    entries = document.get("law")
    require(type(entries) is list and 1 <= len(entries) <= 9, "Invalid single-label law")
    law = []
    for row in entries:
        require(type(row) is dict and row.keys() == {"p", "s", "g", "q"}, "Invalid single-label atom")
        p, s, g, q = map(exact, (row["p"], row["s"], row["g"], row["q"]))
        require(0 < p <= Fraction(1, 3) and 0 < s and 0 <= g <= s and 2*q == s*s+g*g,
                "Single-label atom violates exact spectral constraints")
        law.append({"p": p, "s": s, "g": g, "q": q})
    require(sum(row["p"] for row in law) == sum(row["p"]*row["s"] for row in law) == 1,
            "Single-label law not normalized")
    traces = [row["s"] for row in law]
    require(max(traces) <= trace_ratio(v)*min(traces), "Single-label law outside trace domain")
    model = law_model(v, mode, law, contact)
    certificate = document.get("certificate")
    require(type(certificate) is dict and exact(certificate.get("v")) == v
            and certificate.get("stage") == mode, "Invalid spectral primal metadata")
    moments = check_primal(certificate, model)
    return {
        "v": str(v), "mode": mode, "labels": len(law), "contact_geometry": contact,
        "equalities": len(model["equalities"]), "psd_blocks": len(model["blocks"]),
        "moments": len(moments),
    }


def archive_replay(path, allow_incomplete):
    from structural_gate import verify_gate

    with ZipFile(path) as archive:
        index = decode_json(archive.read("replay.json"))
        require(index.get("format") == "flag-sos-v3-replay-1", "Unsupported archive index")
        gate = verify_gate(decode_json(archive.read("gate.json")))
        require(gate["independently_contracted_cases"] == gate["cases"],
                "Archive lacks raw atom arrays for the 200-case structural gate")
        print(json.dumps({"structural_gate": gate}, sort_keys=True), flush=True)
        results = []
        for name in index["trees"]:
            result = verify_tree(decode_json(archive.read(name)))
            print(json.dumps({"tree": result}, sort_keys=True), flush=True)
            results.append(result)
        for name in index["primals"]:
            result = verify_primal(decode_json(archive.read(name)))
            print(json.dumps({"pinned_primal": result}, sort_keys=True), flush=True)
        if index.get("pin_grids"):
            from pinned_grid import replay

            for name in index["pin_grids"]:
                payload = archive.read(name)
                if name.endswith(".gz"):
                    payload = gzip.decompress(payload)
                result = replay(decode_json(payload))
                print(json.dumps({"exact_pinned_grid": result}, sort_keys=True), flush=True)
        if index.get("laws"):
            from law_verify import verify

            for law, primal in index["laws"]:
                witness = decode_json(archive.read(primal))
                result = {"v": str(exact(witness["v"])), "mode": witness["mode"],
                          **verify(decode_json(archive.read(law), container=list), witness)}
                print(json.dumps({"one_body_law": result}, sort_keys=True), flush=True)
        if index.get("extended"):
            from extended_diagnostic import verify_extended_primal

            for name in index["extended"]:
                result = verify_extended_primal(decode_json(archive.read(name)))
                print(json.dumps({"extended_pinned_primal": result}, sort_keys=True), flush=True)
        for name in index.get("spectral", []):
            result = verify_spectral_primal(decode_json(archive.read(name)))
            print(json.dumps({"spectral_pinned_primal": result}, sort_keys=True), flush=True)
        if index.get("ratios") or index.get("conditional"):
            from inherited_switch import data

            inherited_constants = data(3)[:4]
            recovery = archive.read("inherited/verify_recovery_v2.pyz")
            with tempfile.TemporaryDirectory(prefix="flag-sos-recovery-") as tmp:
                inherited = Path(tmp) / "verify_recovery_v2.pyz"
                inherited.write_bytes(recovery)
                subprocess.run([sys.executable, "-IS", str(inherited)], cwd=tmp, check=True)
            print("[VERIFIED INHERITED] Gram positivity and recovery score", flush=True)
        if index.get("ratios"):
            from ratio_proof import constants, verify

            require(constants() == inherited_constants, "Ratio proof recovery constants differ")
            for name in index["ratios"]:
                document = decode_json(archive.read(name))
                cells, margin = verify(document)
                require(cells > 0 and margin > 0, "Nonpositive ratio proof margin")
                result = {"v": str(exact(document["v"])), "ratio_leaves": len(document["leaves"]),
                          "scalar_cells": cells, "minimum_margin": str(margin)}
                print(json.dumps({"ordered_trace_ratio_proof": result}, sort_keys=True), flush=True)
        if index.get("conditional"):
            from conditional_proof import constants, verify

            require(constants() == inherited_constants, "Conditional proof recovery constants differ")
            for name in index["conditional"]:
                document = decode_json(archive.read(name))
                cells, margin = verify(document)
                require(cells > 0 and margin > 0, "Nonpositive conditional proof margin")
                result = {"v": str(exact(document["v"])), "scalar_cells": cells,
                          "minimum_margin": str(margin)}
                print(json.dumps({"conditional_ordered_trace_ratio_proof": result}, sort_keys=True),
                      flush=True)
    globally_verified = [result for result in results if not result["unresolved"]]
    require(allow_incomplete or globally_verified,
            "No tree has an exact certificate on every leaf of the global box")
    for result in globally_verified:
        print(f"[VERIFIED GLOBAL] {result['mode']} v={result['v']} "
              f"on {result['certified']} exact leaves")
    if not globally_verified:
        print("[INCOMPLETE] No global bound verified")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-incomplete", action="store_true",
                        help="replay partial trees without requiring any global result")
    parser.add_argument("--tree", type=Path, help="replay one external tree instead of the packaged data")
    args = parser.parse_args()
    try:
        require(__debug__, "Replay must run with assertions enabled")
        if args.tree:
            result = verify_tree(decode_json(args.tree.read_bytes()))
            print(json.dumps({"tree": result}, sort_keys=True), flush=True)
            require(args.allow_incomplete or not result["unresolved"], "Tree has unresolved leaves")
        else:
            archive_replay(sys.argv[0], args.allow_incomplete)
    except (AssertionError, ValueError, TypeError, ArithmeticError, OSError, subprocess.SubprocessError,
            KeyError, RecursionError, BadZipFile) as exc:
        print(f"[FAILED] {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
