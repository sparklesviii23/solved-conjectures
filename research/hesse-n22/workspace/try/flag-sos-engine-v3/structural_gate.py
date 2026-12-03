"""Independently evaluate the v3 structural inequalities on archived contacts."""

from fractions import Fraction as F
from itertools import product
from math import prod

from model_v3 import COORDINATES, base_model, box_rows, global_box, trace_ratio
from verify_flag_sos_v2 import evaluate, exact, is_psd, is_symmetric, require

FORMAT = "flag-sos-v3-structural-1"
TOLERANCE = F(1, 10**12)
HESSE = "Hesse_SIC_iso"
HESSE_VISIBILITY = F(793129, 1000000)


def required_moments(equalities, blocks):
    keys = {key for equality in equalities.values() for key in equality}
    keys.update(key for matrix in blocks.values() for row in matrix
                for entry in row for key in entry)
    return keys - {"const"}


def verify_rows(case, equalities, blocks, moments, *, strictly):
    maximum_equality = F(0)
    for name, expression in equalities.items():
        residual = abs(evaluate(expression, moments))
        require(residual < TOLERANCE, f"{case}: {name} has equality residual {residual}")
        maximum_equality = max(maximum_equality, residual)
    maximum_scalar_violation = F(0)
    for name, block in blocks.items():
        matrix = [[evaluate(expression, moments) for expression in row] for row in block]
        require(is_symmetric(matrix), f"{case}: nonsymmetric block {name}")
        if len(matrix) == 1:
            value = matrix[0][0]
            require(value > -TOLERANCE, f"{case}: {name} has value {value}")
            maximum_scalar_violation = max(maximum_scalar_violation, -value)
            continue
        for i, row in enumerate(matrix):
            row[i] += TOLERANCE
        if strictly:
            require(len(matrix) == 2, f"{case}: v3 block {name} has unsupported dimensions")
            positive = matrix[0][0] > 0 and matrix[0][0]*matrix[1][1] > matrix[0][1]**2
        else:
            positive = is_psd(matrix)
        require(positive, f"{case}: {name} fails PSD at tolerance {TOLERANCE}")
    return maximum_equality, maximum_scalar_violation


def contract_moments(name, raw, monomials, keys, v):
    """Compute independent-draw moments directly from archived atom arrays."""
    require(type(raw) is dict and type(raw.get("p")) is list, f"{name}: missing atom arrays")
    n = len(raw["p"])
    terms = {key: monomials[key] for key in keys}
    arity = {kind: len(labels) for monomial in terms.values() for kind, *labels in monomial}
    arity["p"] = 1
    arrays = {}
    for kind, count in arity.items():
        source = raw.get(kind)
        require(type(source) is list and len(source) == n, f"{name}: malformed {kind} array")
        if count == 1:
            arrays[kind] = {(i,): exact(value) for i, value in enumerate(source)}
        else:
            require(count == 2 and all(type(row) is list and len(row) == n for row in source),
                    f"{name}: malformed {kind} matrix")
            arrays[kind] = {(i, j): exact(value) for i, row in enumerate(source)
                            for j, value in enumerate(row)}
    weights = tuple(arrays["p"].values())
    require(sum(weights) == 1 and all(weight > 0 for weight in weights),
            f"{name}: invalid independent-draw probabilities")
    traces = tuple(arrays["s"].values())
    require(min(traces) > 0 and max(traces) <= trace_ratio(v)*min(traces),
            f"{name}: trace profile is outside the gate visibility range")
    require(sum(weight*trace for weight, trace in zip(weights, traces)) == 1,
            f"{name}: trace profile is not normalized")

    def average(monomial):
        # Split disconnected factors before summing, so a one-body times
        # two-body product never needs a cubic enumeration of source labels.
        components = []
        for _, *labels in monomial:
            merged = set(labels)
            retained = []
            for component in components:
                if component & merged:
                    merged |= component
                else:
                    retained.append(component)
            components = [*retained, merged]
        result = F(1)
        for component in components:
            factors = [(kind, labels) for kind, *labels in monomial if labels[0] in component]
            subtotal = F(0)
            for draws in product(range(n), repeat=len(component)):
                by_label = dict(zip(sorted(component), draws))
                value = prod(weights[i] for i in draws)
                for kind, labels in factors:
                    value *= arrays[kind][tuple(by_label[i] for i in labels)]
                subtotal += value
            result *= subtotal
        return result

    return {key: average(monomial) for key, monomial in terms.items()}


def verify_gate(document):
    require(document.get("format") == FORMAT, "Unsupported structural gate format")
    cases = document.get("cases")
    require(type(cases) is list and len(cases) == 200, "Structural gate requires exactly 200 cases")
    seen = set()
    equality_residual = scalar_violation = F(0)
    checked_rows = total_boxes = reconstructed = 0
    hesse_rows = None
    for case in cases:
        require(type(case) is dict, "Malformed structural gate case")
        name = case.get("name")
        require(type(name) is str and name and name not in seen,
                f"Missing or duplicate structural gate case {name!r}")
        seen.add(name)
        v = exact(case.get("v"))
        require(0 < v < 1, f"{name}: invalid gate visibility {v}")
        mode = case.get("mode", "full")
        require(mode == "full", f"{name}: gate must use the full baseline")
        outer = global_box(v)
        raw_box = case.get("box")
        require(type(raw_box) is list and len(raw_box) == len(COORDINATES),
                f"{name}: wrong number of box axes")
        box = []
        for axis, raw, (global_lo, global_hi) in zip(COORDINATES, raw_box, outer):
            require(type(raw) is list and len(raw) == 2, f"{name}: malformed {axis} interval")
            lo, hi = map(exact, raw)
            require(global_lo <= lo <= hi <= global_hi, f"{name}: {axis} box exceeds global bounds")
            box.append((lo, hi))
        model = base_model(v, mode)
        equalities, blocks = box_rows(v, mode, box, model)
        recorded = case.get("moments")
        require(type(recorded) is dict, f"{name}: missing moments")
        local_keys = required_moments(equalities, blocks)
        keys = local_keys.copy()
        if name == HESSE:
            keys.update(model["bounds"])
        require(keys <= recorded.keys() <= model["bounds"].keys(), f"{name}: wrong gate moment IDs")
        moments = {key: exact(value) for key, value in recorded.items()}
        if "raw_atoms" in case:
            contracted = contract_moments(name, case["raw_atoms"], model["monomials"], local_keys, v)
            require(all(moments[key] == value for key, value in contracted.items()),
                    f"{name}: recorded branch moment differs from independent contraction")
            moments.update(contracted)
            reconstructed += 1

        old_eq, old_block = verify_rows(name, equalities, blocks, moments, strictly=True)
        equality_residual = max(equality_residual, old_eq)
        scalar_violation = max(scalar_violation, old_block)
        checked_rows += len(equalities) + len(blocks)
        total_boxes += 1
        if name == HESSE:
            require(v == HESSE_VISIBILITY, f"{name}: benchmark visibility differs from {HESSE_VISIBILITY}")
            for key, bound in model["bounds"].items():
                require(abs(moments[key]) <= bound + TOLERANCE, f"{name}: {key} exceeds its absolute bound")
            verify_rows(name, model["equalities"], model["blocks"], moments, strictly=False)
            hesse_rows = len(model["equalities"]) + len(model["blocks"])

    require(hesse_rows is not None, "Missing isotropic Hesse benchmark")
    require(reconstructed in (0, len(seen)), "Incomplete raw structural corpus")
    return {
        "cases": len(seen),
        "boxes": total_boxes,
        "new_rows_checked": checked_rows,
        "independently_contracted_cases": reconstructed,
        "equality_residual": str(equality_residual),
        "scalar_violation": str(scalar_violation),
        "absolute_tolerance": str(TOLERANCE),
        "hesse_v": str(HESSE_VISIBILITY),
        "hesse_baseline_rows_checked": hesse_rows,
    }
