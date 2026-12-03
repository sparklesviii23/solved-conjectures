#!/usr/bin/env python3
"""Check exact primal and dual evidence for the fixed Flag-SOS v2 model.

The certificate supplies moments or dual weights. The adjacent model_v2.py
reconstructs all rows, moment bounds, and block dimensions.

For feasible x, H(x) = sum lambda_i E_i(x) + sum tr(Q_j B_j(x)) >= 0.
If H = h_0 + sum h_i x_i, then H <= h_0 + sum |h_i| bound_i.
The certificate proves infeasibility when this upper bound is strictly negative.
"""

import argparse
import gzip
import importlib.util
import json
import sys
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
from pathlib import Path


EXACT_FORMAT = "flag-sos-v2-exact-dual-1"
BRANCH_FORMAT = "flag-sos-v2-weight-branch-dual-1"
PRIMAL_FORMAT = "flag-sos-v2-exact-primal-1"
MIN_MEAN_WEIGHT = Fraction(1, 9)
MAX_MEAN_WEIGHT = Fraction(1, 3)


class VerificationError(ValueError):
    """The input does not prove strict infeasibility."""


@dataclass(frozen=True)
class Result:
    constant: Fraction
    error_budget: Fraction
    variables: int
    equalities: int
    blocks: int
    nonzero_blocks: int

    @property
    def margin(self):
        return -self.constant - self.error_budget


def require(condition, message):
    if not condition:
        raise VerificationError(message)


def exact(value):
    require(type(value) in (str, int, Fraction), f"Expected an exact rational, got {value!r}")
    return Fraction(value)


def object_without_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON object key {key!r}")
        result[key] = value
    return result


def invalid_json_constant(value):
    raise VerificationError(f"Invalid numeric literal {value!r}")


def read_json(path):
    open_json = gzip.open if path.suffix == ".gz" else open
    with open_json(path, "rt", encoding="utf-8") as handle:
        result = json.load(
            handle,
            object_pairs_hook=object_without_duplicate_keys,
            parse_float=Decimal,
            parse_constant=invalid_json_constant,
        )
    require(type(result) is dict, "Certificate must be a JSON object")
    return result


def build_model(v, stage):
    path = Path(__file__).resolve().with_name("model_v2.py")
    spec = importlib.util.spec_from_file_location("model_v2", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    # Isolated mode excludes the script directory from imports. Allow trusted
    # helper modules next to the script, regardless of the working directory.
    sys.path.insert(0, str(path.parent))
    try:
        spec.loader.exec_module(module)
        return module.build_model(v, stage)
    finally:
        sys.path.pop(0)


def branch_model(model, lower, upper):
    """Localize the exact independent-draw identity E[p_i p_j] = E[p]^2."""
    require(MIN_MEAN_WEIGHT <= lower < upper <= MAX_MEAN_WEIGHT, "Invalid mean-weight branch interval")
    mid = (lower + upper) / 2
    rows = {
        "weight-branch-left": {"p0": 1, "const": -lower},
        "weight-branch-right": {"p0": -1, "const": upper},
        "weight-branch-secant": {"p0": lower + upper, "p0*p1": -1, "const": -lower * upper},
    }
    for i, p in enumerate((lower, mid, upper)):
        rows[f"weight-branch-tangent-{i}"] = {"p0": -2 * p, "p0*p1": 1, "const": p * p}
    for first, product in (("p0*s0", "p0*p1*s0"), ("q0", "p0*q1"), ("s0*s0", "p0*s1*s1")):
        if not {first, product} <= model["bounds"].keys():
            continue
        # Independent draws give product = p0 * first, with 0 <= first <= cap.
        # Multiplying the interval slacks gives four affine inequalities.
        cap = exact(model["bounds"][first])
        rows[f"weight-branch-{product}-lower"] = {first: -lower, product: 1}
        rows[f"weight-branch-{product}-upper"] = {first: upper, product: -1}
        rows[f"weight-branch-{product}-lower-cap"] = {
            first: -upper, product: 1, "p0": -cap, "const": upper * cap,
        }
        rows[f"weight-branch-{product}-upper-cap"] = {
            first: lower, product: -1, "p0": cap, "const": -lower * cap,
        }
    require({"p0", "p0*p1"} <= model["bounds"].keys(), "Missing independent weight moments")
    require(rows.keys().isdisjoint(model["blocks"]), "Duplicate mean-weight branch block")
    return {**model, "blocks": {**model["blocks"], **{key: [[row]] for key, row in rows.items()}}}


def check_branch_certificate(certificate, model):
    """Every branch must give a strict proof, and their closed intervals must cover the domain."""
    branches = certificate.get("branches")
    require(type(branches) is list and branches, "Expected at least one exact weight branch")
    end = MIN_MEAN_WEIGHT
    results = []
    for branch in branches:
        require(type(branch) is dict, "Expected a branch object")
        lower = exact(branch["lower"])
        upper = exact(branch["upper"])
        require(lower == end, f"Noncontiguous weight branch at {lower}, expected {end}")
        case = branch["dual"]
        require(type(case) is dict, "Expected an exact dual object")
        require(
            exact(case["v"]) == exact(certificate["v"]) and case["stage"] == certificate["stage"],
            f"Visibility or model mismatch in branch [{lower}, {upper}]",
        )
        results.append(check_certificate(case, branch_model(model, lower, upper)))
        end = upper
    require(end == MAX_MEAN_WEIGHT, f"Weight branches end at {end}, expected {MAX_MEAN_WEIGHT}")
    return results


def matrix_entries(matrix, size, parse, name):
    require(
        isinstance(matrix, list) and len(matrix) == size
        and all(isinstance(row, list) and len(row) == size for row in matrix),
        f"Wrong dual matrix dimensions for {name!r}, expected {size} by {size}",
    )
    return [[parse(value) for value in row] for row in matrix]


def is_psd(matrix):
    """Exact LDLᵀ test, including singular pivots with zero Schur columns."""
    size = len(matrix)
    schur = [row.copy() for row in matrix]
    for k in range(size):
        pivot = schur[k][k]
        if pivot < 0:
            return False
        if pivot == 0:
            if any(schur[i][k] != 0 for i in range(k + 1, size)):
                return False
            continue
        for i in range(k + 1, size):
            column = schur[i][k]
            if column == 0:
                continue
            multiplier = column / pivot
            for j in range(i, size):
                schur[j][i] -= multiplier * schur[j][k]
    return True


def add_affine(total, expression, multiplier):
    if multiplier != 0:
        for key, value in expression.items():
            total[key] = total.get(key, Fraction(0)) + multiplier * exact(value)


def evaluate(expression, moments):
    return sum((exact(value) * moments[key] if key != "const" else exact(value)
                for key, value in expression.items()), Fraction(0))


def check_primal(certificate, model):
    """Check feasibility of the model's moment relaxation in exact arithmetic."""
    require(certificate.get("format") == PRIMAL_FORMAT, "Unsupported exact primal format")
    entries = certificate.get("moments")
    require(isinstance(entries, dict) and entries.keys() == model["bounds"].keys(),
            "Primal moment IDs must match the complete model")
    moments = {key: exact(value) for key, value in entries.items()}
    for name, bound in model["bounds"].items():
        require(abs(moments[name]) <= exact(bound), f"Primal moment {name!r} exceeds its absolute bound")
    for name, expression in model["equalities"].items():
        require(evaluate(expression, moments) == 0, f"Exact equality {name!r} failed")
    for name, block in model["blocks"].items():
        matrix = [[evaluate(expression, moments) for expression in row] for row in block]
        require(is_symmetric(matrix), f"Nonsymmetric primal matrix {name!r}")
        require(is_psd(matrix), f"Primal matrix {name!r} failed exact LDLᵀ")
    return moments


def repair_spectral_hankels(moments, model):
    """Extend the first four spectral moments by rational positive quadrature."""
    hankel_id = "G-3copy-spectral-X"
    complement_id = "G-3copy-spectral-I-minus-X"
    blocks = model["blocks"]
    tail_names = [f"sym{degree}0" for degree in range(4, 20)]
    if not {hankel_id, complement_id} <= blocks.keys() or not set(tail_names) <= moments.keys():
        return
    evaluated = [
        [[evaluate(expression, moments) for expression in row] for row in blocks[key]]
        for key in (hankel_id, complement_id)
    ]
    if all(is_psd(matrix) for matrix in evaluated):
        return
    hankel, complement = evaluated
    anchors = [hankel[0][0] + complement[0][0], *hankel[0][:3]]
    nodes = tuple(map(Fraction, (0, "1/4", "1/2", 1)))
    equations = [[node ** degree for node in nodes] + [moment]
                 for degree, moment in enumerate(anchors)]
    for k in range(len(nodes)):
        pivot = equations[k][k]
        equations[k] = [value / pivot for value in equations[k]]
        for i, row in enumerate(equations):
            if i != k:
                coefficient = row[k]
                equations[i] = [value - coefficient * entry
                                for value, entry in zip(row, equations[k])]
    weights = [row[-1] for row in equations]
    if all(weight >= 0 for weight in weights):
        for degree, name in enumerate(tail_names, 4):
            moments[name] = sum(weight * node ** degree for weight, node in zip(weights, nodes))


def project_primal(numeric, model, v, stage):
    """Keep the free coordinates and solve for pivot coordinates over Q."""
    entries = numeric.get("moments")
    require(isinstance(entries, dict) and entries.keys() == model["bounds"].keys(),
            "Numeric primal moment IDs must match the complete model")
    moments = {
        key: Fraction(value) if type(value) is Decimal else exact(value)
        for key, value in entries.items()
    }
    remaining = [dict(expression) for expression in model["equalities"].values()]
    pivots = []
    while remaining:
        # Full pivoting limits magnification of input rounding before the
        # exact solve. A zero row must also have zero constant term.
        candidates = (
            (abs(value), name, i)
            for i, expression in enumerate(remaining)
            for name, value in expression.items()
            if name != "const" and value != 0
        )
        chosen = max(candidates, default=None)
        if chosen is None:
            require(all(not expression.get("const", 0) for expression in remaining),
                    "Inconsistent exact equality system")
            break
        _, name, i = chosen
        expression = remaining.pop(i)
        coefficient = exact(expression.pop(name))
        normalized = {key: exact(value) / coefficient for key, value in expression.items()}
        pivots.append((name, normalized))
        for row in remaining:
            factor = exact(row.pop(name, 0))
            add_affine(row, normalized, -factor)
    for name, expression in reversed(pivots):
        moments[name] = -evaluate(expression, moments)
    repair_spectral_hankels(moments, model)
    return {
        "format": PRIMAL_FORMAT, "v": str(v), "stage": stage,
        "moments": {key: str(value) for key, value in moments.items()},
    }


def is_symmetric(matrix):
    return all(matrix[i][j] == matrix[j][i] for i in range(len(matrix)) for j in range(i))


def dual_inputs(certificate, model):
    dual_eq = certificate.get("equalities")
    dual_psd = certificate.get("blocks")
    for values, allowed, name in (
        (dual_eq, model["equalities"], "equality"),
        (dual_psd, model["blocks"], "PSD block"),
    ):
        require(type(values) is dict, f"Expected an object for {name} multipliers")
        require(values.keys() <= allowed.keys(), f"Unknown {name} IDs: {values.keys() - allowed.keys()}")
    return dual_eq, dual_psd


def check_certificate(certificate, model):
    """Return the exact contradiction, or raise if any required check fails."""
    require(certificate.get("format") == EXACT_FORMAT, "Unsupported exact certificate format")
    dual_eq, dual_psd = dual_inputs(certificate, model)
    total = {}
    for name, multiplier in dual_eq.items():
        add_affine(total, model["equalities"][name], exact(multiplier))

    nonzero_blocks = 0
    for name, values in dual_psd.items():
        block = model["blocks"][name]
        matrix = matrix_entries(values, len(block), exact, name)
        require(is_symmetric(matrix), f"Nonsymmetric dual matrix {name!r}")
        require(is_psd(matrix), f"Dual matrix {name!r} failed exact LDLᵀ")
        if any(value != 0 for row in matrix for value in row):
            nonzero_blocks += 1
        for i, row in enumerate(block):
            for j, expression in enumerate(row):
                add_affine(total, expression, matrix[j][i])

    constant = total.pop("const", Fraction(0))
    bounds = {key: exact(value) for key, value in model["bounds"].items()}
    require(all(value >= 0 for value in bounds.values()), "Negative a priori absolute bound")
    require(total.keys() <= bounds.keys(), f"Unbounded residual moments: {total.keys() - bounds.keys()}")
    budget = sum((abs(value) * bounds[key] for key, value in total.items()), Fraction(0))
    result = Result(constant, budget, len(bounds), len(model["equalities"]), len(model["blocks"]), nonzero_blocks)
    require(
        result.margin > 0,
        f"Nonpositive net margin {result.margin} (constant {constant}, residual budget {budget})",
    )
    return result


def rationalized_dual(numeric, model, digits):
    """Round a numerical dual and diagonally repair each proposed PSD block."""
    dual_eq, dual_psd = dual_inputs(numeric, model)
    denominator = 10 ** digits

    def round_rational(value):
        return Fraction(round(value * denominator), denominator)

    def numeric_fraction(value):
        if type(value) is Decimal:
            return Fraction(value)
        if type(value) is float:
            return exact(str(value))
        return exact(value)

    equalities = {name: round_rational(numeric_fraction(value)) for name, value in dual_eq.items()}
    blocks = {}
    for name, values in dual_psd.items():
        size = len(model["blocks"][name])
        numeric_matrix = matrix_entries(values, size, numeric_fraction, name)
        matrix = [
            [round_rational((numeric_matrix[i][j] + numeric_matrix[j][i]) / 2) for j in range(size)]
            for i in range(size)
        ]
        if not any(value != 0 for row in matrix for value in row):
            continue
        if not is_psd(matrix):
            # This upper bound makes every row diagonally dominant with
            # nonnegative diagonal.
            lower = 0
            upper = max(
                round(denominator * (sum(abs(value) for j, value in enumerate(row) if j != i) - row[i]))
                for i, row in enumerate(matrix)
            )

            def shifted(ticks):
                return [
                    [value + Fraction(ticks, denominator) if i == j else value for j, value in enumerate(row)]
                    for i, row in enumerate(matrix)
                ]

            # Near-PSD inputs typically need only a few grid steps.
            upper_bound = upper
            upper = 1
            while upper < upper_bound and not is_psd(shifted(upper)):
                lower = upper
                upper *= 2
            upper = min(upper, upper_bound)
            while upper - lower > 1:
                middle = (upper + lower) // 2
                if is_psd(shifted(middle)):
                    upper = middle
                else:
                    lower = middle
            matrix = shifted(upper)
        blocks[name] = [[str(value) for value in row] for row in matrix]

    return {
        "format": EXACT_FORMAT,
        "v": str(exact(numeric["v"])),
        "stage": numeric["stage"],
        "equalities": {name: str(value) for name, value in equalities.items() if value},
        "blocks": blocks,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "certificate", nargs="?", type=Path, default=Path(__file__).resolve().with_name("certificate_v2.json")
    )
    parser.add_argument("--rationalize", metavar="OUTPUT", type=Path, help="Convert a numeric dual or primal to an exact file")
    parser.add_argument("--digits", type=int, default=12, help="Decimal rounding precision for a numeric dual")
    args = parser.parse_args()

    try:
        certificate = read_json(args.certificate)
        numeric_primal = "solve" in certificate and "moments" in certificate
        metadata = certificate["solve"] if numeric_primal else certificate
        v = exact(metadata["v"])
        stage = metadata["stage"]
        require(0 < v < 1 and type(stage) is str, "Expected 0 < v < 1 and a stage name")
        model = build_model(v, stage)
        if numeric_primal or certificate.get("format") == PRIMAL_FORMAT:
            if numeric_primal:
                require(args.rationalize is not None, "Use --rationalize to project numeric primal moments")
                certificate = project_primal(certificate, model, v, stage)
            moments = check_primal(certificate, model)
            if args.rationalize is not None:
                args.rationalize.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
            print(f"[VERIFIED] Flag-SOS relaxation {stage} is feasible at v = {v} ({float(v):.14f})")
            print(f"  {len(moments)} exact bounded moments, {len(model['equalities'])} exact equalities")
            print(f"  {len(model['blocks'])} primal PSD blocks checked by exact LDLᵀ")
            leaf, edge = "x01*x01*x01*x02", "x01*x01*x01"
            if {leaf, edge} <= moments.keys():
                defect = moments[leaf] - moments[edge] / 3
                if defect:
                    print(f"  Nonphysical Parseval defect E[x01³ x02] - E[x01³]/3 = {defect} ({float(defect):.6e})")
            high, low = "q0*q0*x01*x01", "q0*q0*x01"
            if {high, low} <= moments.keys():
                defect = moments[high] - moments[low]
                if defect > 0:
                    print(f"  Nonphysical overlap defect E[q0² x01²] - E[q0² x01] = {defect} ({float(defect):.6e})")
            high, low = "q0*q1*s0*s0", "q0*q0*q1"
            if {high, low} <= moments.keys():
                defect = moments[high] / 2 - moments[low]
                if defect > 0:
                    print(f"  Nonphysical purity defect E[q0 q1 s0²]/2 - E[q0² q1] = {defect} ({float(defect):.6e})")
            for cross, marginal, label in (
                ("p0*p1", "p0", "E[p0 p1] - E[p0]²"),
                ("s0*s0*s1*s1", "s0*s0", "E[s0² s1²] - E[s0²]²"),
            ):
                if {cross, marginal} <= moments.keys():
                    residual = moments[cross] - moments[marginal] ** 2
                    if residual:
                        print(f"  Single-tuple factorization gap {label} = {residual} ({float(residual):.6e})")
            return 0
        if certificate.get("format") == BRANCH_FORMAT:
            require(args.rationalize is None, "Rationalize each numeric branch before assembling the bundle")
            results = check_branch_certificate(certificate, model)
            result = min(results, key=lambda item: item.margin)
            print(f"[VERIFIED] Flag-SOS stage {stage} is infeasible at v = {v} ({float(v):.14f})")
            print(f"  Exact LDLᵀ and full mean-weight coverage in all {len(results)} branches")
            print(f"  Strict minimum net margin: {result.margin} ({float(result.margin):.6e})")
            return 0
        if args.rationalize is not None:
            require(1 <= args.digits <= 30, "Rounding precision must be between 1 and 30 digits")
            certificate = rationalized_dual(certificate, model, args.digits)
        result = check_certificate(certificate, model)
        if args.rationalize is not None:
            args.rationalize.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    except (ImportError, KeyError, OSError, TypeError, ValueError, ZeroDivisionError) as error:
        print(f"[FAILED] {error}", file=sys.stderr)
        return 1

    print(f"[VERIFIED] Flag-SOS stage {stage} is infeasible at v = {v} ({float(v):.14f})")
    print(f"  Model: {result.variables} variables, {result.equalities} equalities, {result.blocks} PSD blocks")
    print(f"  Exact LDLᵀ: {result.nonzero_blocks} nonzero dual blocks, all others zero")
    print(f"  Dual constant: {result.constant}")
    print(f"  A priori residual budget: {result.error_budget} ({float(result.error_budget):.6e})")
    print(f"  Strict net margin: {result.margin} ({float(result.margin):.6e})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
