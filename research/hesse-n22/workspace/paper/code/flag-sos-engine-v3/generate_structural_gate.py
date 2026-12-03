"""Export branch moments of the 200 archived contacts for isolated replay."""

from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
V2 = HERE.with_name("flag-sos-engine-v2")
sys.path.insert(0, str(V2))

from check_model_v2 import evaluate_moments, exact_rare_stress_arrays, trace_arrays
from model_v3 import base_model, box_rows, global_box, trace_ratio
from structural_gate import FORMAT, HESSE, HESSE_VISIBILITY, required_moments, verify_gate
from tuple_checks import qutrit_tuples


def rational(value):
    return F(value) if isinstance(value, (F, int)) else F(float(value))


def gate_arrays(name, weights, rays, costs):
    if name.startswith("rare_label_eps"):
        return exact_rare_stress_arrays(F(name.removeprefix("rare_label_eps")))
    p = list(map(rational, weights))
    p = [w / sum(p) for w in p]
    projectors = np.einsum("ia,ib->iab", rays, rays.conj())
    tr = lambda matrix: np.trace(matrix, axis1=-2, axis2=-1).real
    traces = list(map(rational, tr(costs)))
    norm = sum(w*s for w,s in zip(p,traces))
    s = [x/norm for x in traces]
    q = [min(x*x, max(x*x/2, rational(y)/norm**2)) for x,y in zip(s, tr(costs @ costs))]
    g = [min(x, rational(np.sqrt(float(2*y-x*x)))) for x,y in zip(s,q)]
    arrays = {"p": p, "s": s, "q": q, "g": g}
    overlap = lambda A, B: np.einsum("iab,jba->ij", A, B).real
    for atom, arr, power in (("a", overlap(projectors,costs), 1),
                             ("x", overlap(projectors,projectors), 0),
                             ("z", overlap(costs,costs), 2)):
        arrays[atom] = [[rational(x)/norm**power for x in row] for row in arr]
    if name == HESSE:
        n = len(p)
        arrays.update(p=[F(1,n)]*n, s=[F(1)]*n, q=[F(1,2)]*n, g=[F(0)]*n)
    return {kind: np.asarray(array, dtype=object) for kind,array in arrays.items()}


def enclosing_visibility(name, arrays):
    trials = {"Hesse_SIC_feasible_v0.6815": F(".6815"), "Hesse_SIC_aniso_a0.5": F(".75")}
    v = trials.get(name, HESSE_VISIBILITY)
    ratio = max(arrays["s"])/min(arrays["s"])
    if ratio <= trace_ratio(v):
        return v
    # The corpus includes contacts that are already excluded at the benchmark
    # by the trace-ratio test. Choose a rational trial where their envelopes apply.
    scale = 10
    while ratio > 3*scale - 2:
        scale *= 10
    return 1 - F(1, scale)


def avg(monomial, arrays):
    """Contract every factor against independent labels, with rational arithmetic."""
    weights = arrays["p"]
    nlabels = 1 + max(i for _, *inds in monomial for i in inds)
    answer = F(0)
    for labels in product(range(len(weights)), repeat=nlabels):
        term = F(1)
        for i in labels:
            term *= weights[i]
        for kind, *inds in monomial:
            term *= arrays[kind][tuple(labels[i] for i in inds)]
        answer += term
    return answer


def containing_box(domain, values):
    box = []
    for (lo,hi), value in zip(domain,values):
        if not lo <= value <= hi:
            raise ValueError(f"physical mean {value} outside its interval {(lo, hi)}")
        for _ in range(3):
            mid = (lo+hi)/2
            if value <= mid:
                hi = mid
            else:
                lo = mid
        box.append((lo,hi))
    return box


def test_case(name, weights, rays, costs):
    arrays = gate_arrays(name, weights, rays, costs)
    v = enclosing_visibility(name, arrays)
    model = base_model(v, "full")
    means = [sum(coeff*avg(model["monomials"][key], arrays) for key,coeff in a.items())
             for a, _ in model["coordinates"].values()]
    box = containing_box(global_box(v), means)
    eq, blocks = box_rows(v, "full", box, model)
    required = required_moments(eq, blocks)
    moments = {}
    if name == HESSE:
        full = trace_arrays(weights, rays, costs, include_sym3=True)
        moments = {key: rational(value) for key,value in evaluate_moments(model,full).items()
                   if key != "const"}
    for key in required:
        moments[key] = avg(model["monomials"][key], arrays)
    raw_atoms = {
        kind: [str(value) for value in array] if array.ndim == 1 else
              [[str(value) for value in row] for row in array]
        for kind,array in arrays.items() if kind in {"p", "s", "q", "g", "a", "x", "z"}
    }
    return {"name": name, "v": str(v), "box": [[str(a),str(b)] for a,b in box],
            "moments": {key: str(value) for key,value in sorted(moments.items())},
            "raw_atoms": raw_atoms}


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "structural_gate.json"
    cases = [test_case(*row) for row in qutrit_tuples()]
    document = {"format": FORMAT, "cases": cases}
    print(json.dumps(verify_gate(document), indent=2))
    temp = output.with_suffix(".tmp")
    temp.write_text(json.dumps(document, separators=(",", ":"))+"\n")
    temp.replace(output)


if __name__ == "__main__":
    main()
