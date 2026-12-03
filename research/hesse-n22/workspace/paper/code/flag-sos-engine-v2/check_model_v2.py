#!/usr/bin/env python3
"""Evaluate the exact model's equalities and PSD blocks on archived contacts."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from pathlib import Path
import json
from math import isqrt
import numpy as np
from model_v2 import STAGES, build_model
from tuple_checks import qutrit_tuples, symmetric_cubes


def numeric_symmetric_powers(weights, rays):
    tensor_rays = symmetric_cubes(rays)
    tensor_frame = np.einsum('i,ia,ib->ab', weights, tensor_rays, tensor_rays.conj())
    eigs = np.linalg.eigvalsh(tensor_frame)
    return {f'sym{degree}': np.full(len(weights), np.sum(eigs**degree))
            for degree in range(4, 20)}


def rational_symmetric_powers(weights, projectors):
    """Symmetric cube in the basis of unnormalized symmetric tensor sums."""
    indices = list(combinations_with_replacement(range(3), 3))
    column_indices = [sorted(set(permutations(triple))) for triple in indices]
    matrix = np.array([
        [sum(w*P[a,i]*P[b,j]*P[c,k] for w, P in zip(weights, projectors)
             for i, j, k in column) for column in column_indices]
        for a, b, c in indices
    ], dtype=object)
    result = {}
    power = matrix.copy()
    for degree in range(2, 20):
        power = power @ matrix
        if degree >= 4:
            result[f'sym{degree}'] = np.full(len(weights), np.trace(power), dtype=object)
    return result


def trace_arrays(weights, rays, costs, include_sym3=False):
    P = np.einsum("ia,ib->iab", rays, rays.conj())
    G = rays.conj() @ rays.T
    tr = lambda x: np.trace(x, axis1=-2, axis2=-1).real
    pair = lambda A, B: np.einsum("iab,jba->ij", A, B).real
    triple = lambda A, B, C: np.einsum("iab,jbc,kca->ijk", A, B, C).real
    L = P[:,None,None,:,:] + P[None,:,None,:,:] + P[None,None,:,:,:]
    eye = np.eye(3)
    poly = 2.595681*eye - 2.434773*L + .756177*(L@L)
    squared = poly @ poly
    residual = L @ squared @ squared - 2*squared
    eigs, vectors = np.linalg.eigh(L)
    eigs = np.sqrt(np.maximum(0, eigs))
    adj_eigs = np.stack([eigs[...,1]*eigs[...,2], eigs[...,0]*eigs[...,2],
                         eigs[...,0]*eigs[...,1]], axis=-1)
    adj = (vectors*adj_eigs[...,None,:]) @ vectors.conj().swapaxes(-2, -1)
    traces = tr(costs)
    purities = tr(costs @ costs)
    return {
        **(numeric_symmetric_powers(weights, rays) if include_sym3 else {}),
        "pc": tr(costs[:,None,None,:,:] @ adj @ P[:,None,None,:,:] @ adj),
        "pu": tr(costs[:,None,None,:,:] @ poly @ P[:,None,None,:,:] @ poly),
        "pr": 1+tr(P[:,None,None,:,:] @ residual),
        "p": weights / 3,
        "s": traces,
        "q": purities,
        "g": np.sqrt(np.maximum(0, 2 * purities - traces**2)),
        "a": pair(P, costs),
        "x": abs(G)**2,
        "e": pair(P, costs @ costs),
        "z": pair(costs, costs),
        "b": triple(P, P, P),
        "im": abs(np.einsum("iab,jbc,kca->ijk", P, P, P).imag),
        "bppa": triple(P, P, costs),
        "bpaa": triple(costs, costs, P),
        "baaa": triple(costs, costs, costs),
    }


def exact_rare_stress_arrays(eps, include_sym3=False):
    """Evaluate both rare-label fixtures in a rational similarity basis.

    In the two-dimensional block, D=diag(sqrt(p(1-p)),1) conjugates the
    symmetric off-diagonal magnitude sqrt(p(1-p)) to entries 1 and p(1-p).
    Every trace of a matrix-word is invariant under the common conjugation.
    """
    F = Fraction
    h = (1-eps)/(2-eps)
    k = 1-h
    eye = np.eye(3, dtype=int).astype(object)
    P = np.array([[[1,0,0],[0,0,0],[0,0,0]],
                  [[h,1,0],[h*k,k,0],[0,0,0]],
                  [[h,-1,0],[-h*k,k,0],[0,0,0]],
                  [[0,0,0],[0,0,0],[0,0,1]]], dtype=object)
    weights = np.array([eps, (2-eps)/2, (2-eps)/2, F(1)], dtype=object)
    scale = 3/(eps+(3-eps)*eps**2)
    costs = (eye-P)*(scale*eps**2/2)
    costs[0] = np.diag([0,scale,0])

    def tr(x):
        return np.trace(x, axis1=-2, axis2=-1)

    def pair(a, b):
        return tr(a[:,None] @ b[None,:])

    def triple(a, b, c):
        return tr(a[:,None,None] @ b[None,:,None] @ c[None,None,:])

    L = P[:,None,None] + P[None,:,None] + P[None,None,:]
    poly = F('2.595681')*eye - F('2.434773')*L + F('.756177')*(L@L)
    squared = poly @ poly
    residual = L @ squared @ squared - 2*squared
    return {
        **(rational_symmetric_powers(weights, P) if include_sym3 else {}),
        "pu": tr(costs[:,None,None] @ poly @ P[:,None,None] @ poly),
        "pr": 1+tr(P[:,None,None] @ residual),
        "p": weights / 3,
        "s": tr(costs),
        "q": tr(costs @ costs),
        "g": np.array([scale, 0, 0, 0], dtype=object),
        "im": np.full((4,4,4), Fraction(0), dtype=object),
        "a": pair(P, costs),
        "x": pair(P, P),
        "e": pair(P, costs @ costs),
        "z": pair(costs, costs),
        "b": triple(P, P, P),
        "bppa": triple(P, P, costs),
        "bpaa": triple(costs, costs, P),
        "baaa": triple(costs, costs, costs),
    }


def rare_polar_interval(arrays):
    """Rational bounds on the exact polar cost contraction in each rare triple."""
    F = Fraction
    lower = np.full((4, 4, 4), F(0), dtype=object)
    upper = lower.copy()
    denominator = 10**65
    for i in (0, 1, 2):
        plane_cost = arrays['s'][i] if i == 0 else arrays['s'][i] / 2
        for j in (0, 1, 2):
            if i == j:
                continue
            det = 1 - arrays['x'][i, j]
            root_low = F(isqrt(det.numerator * denominator**2 // det.denominator), denominator)
            root_high = root_low if root_low**2 == det else root_low + F(1, denominator)
            for other in ((i, j, 3), (i, 3, j)):
                lower[other] = plane_cost * det * (1 - root_high) / 2
                upper[other] = plane_cost * det * (1 - root_low) / 2
    return lower, upper


def evaluate_moments(model, arrays, exact=False):
    p = arrays["p"]
    out = {"const": Fraction(1) if exact else 1.0}
    for name, monomial in model["monomials"].items():
        nlabels = 1 + max(i for _, *indices in monomial for i in indices)
        axes = np.ogrid[tuple(slice(len(p)) for _ in range(nlabels))]
        integrand = np.ones((len(p),)*nlabels, dtype=object if exact else float)
        for kind, *indices in monomial:
            integrand *= arrays[kind][tuple(axes[i] for i in indices)]
        for axis in reversed(range(nlabels)):
            integrand = np.tensordot(integrand, p, axes=(axis,0))
        out[name] = integrand.item() if exact else float(integrand)
    return out


def evaluate(model, arrays, exact=False):
    polar_atom = next((name for name, monomial in model['monomials'].items()
                       if monomial == (('pc', 0, 1, 2),)), None)
    polar_upper = None
    if exact and polar_atom is not None:
        assert all(not any(kind == 'pc' for kind, *_ in monomial) or name == polar_atom
                   for name, monomial in model['monomials'].items())
        lower, upper = rare_polar_interval(arrays)
        arrays = dict(arrays, pc=lower)
        p = arrays['p']
        polar_upper = sum(p[i]*p[j]*p[k]*upper[i,j,k]
                          for i in range(len(p)) for j in range(len(p)) for k in range(len(p)))
    x = evaluate_moments(model, arrays, exact)

    def value(expr, lower=True):
        return sum((c if exact else float(c)) *
                   (polar_upper if polar_upper is not None and name == polar_atom and (c < 0) == lower else x[name])
                   for name, c in expr.items())

    eq = {name: float(max(abs(value(expr)), abs(value(expr, lower=False))))
          for name, expr in model["equalities"].items()}
    minima = {}
    for name, block in model["blocks"].items():
        if exact and polar_atom is not None and any(polar_atom in entry for row in block for entry in row):
            assert len(block) == 1, (name, 'polar interval used in a matrix-valued block')
        matrix = [[value(entry) for entry in row] for row in block]
        if exact:
            from verify_flag_sos_v2 import is_psd
            if is_psd(matrix):
                minima[name] = 0.0  # Certified lower bound on the minimum eigenvalue.
                continue
            assert name in model['failure_blocks'], (name, 'non-PSD structural matrix')
        minima[name] = float(np.linalg.eigvalsh(np.asarray(matrix, dtype=float))[0])
    return eq, minima


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--stage', default='combined-full', choices=STAGES)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    stage = args.stage
    default_output = 'model_soundness.json' if stage == 'combined-full' else f'model_soundness_{stage.replace("-", "_")}.json'
    output = args.output or Path(__file__).with_name(default_output)
    main_model = build_model(Fraction(".793129"), stage)
    trials = {
        "Hesse_SIC_feasible_v0.6815": Fraction(".6815"),
        "Hesse_SIC_aniso_a0.5": Fraction(".75"),
    }
    case_results = []
    for name, weights, rays, costs in qutrit_tuples():
        v = trials.get(name, Fraction(".793129"))
        model = main_model if name not in trials else build_model(v, stage)
        rare = name.startswith('rare_label_eps')
        sym3 = any(name.startswith('sym4') for name in model['monomials'])
        if rare:
            arrays = exact_rare_stress_arrays(Fraction(name.removeprefix('rare_label_eps')), sym3)
        else:
            arrays = trace_arrays(weights, rays, costs, sym3)
        eq, minima = evaluate(model, arrays, exact=rare)
        worst_eq = max(eq, key=eq.get)
        worst_psd = min((x for x in minima if x not in model["failure_blocks"]), key=minima.get)
        failing = {block: value for block, value in minima.items()
                   if block in model["failure_blocks"] and value < -1e-11}
        case_results.append({
            "name": name, "v": str(v), "arithmetic": "rational" if rare else "floating point", "worst_equality": [worst_eq, eq[worst_eq]],
            "worst_structural_psd": [worst_psd, minima[worst_psd]], "negative_failure_tests": failing,
        })
    worst_eq = max(case_results, key=lambda row: row["worst_equality"][1])
    worst_psd = min(case_results, key=lambda row: row["worst_structural_psd"][1])
    print(stage, "on", len(case_results), "tuples")
    print("Worst equality", worst_eq["name"], worst_eq["worst_equality"])
    print("Worst structural PSD", worst_psd["name"], worst_psd["worst_structural_psd"])
    for result in case_results[-4:]:
        print(result)
    output.write_text(json.dumps(case_results, indent=2) + "\n")
    assert worst_eq["worst_equality"][1] < 1e-12
    assert worst_psd["worst_structural_psd"][1] >= -1e-11
    assert not next(row for row in case_results if row["name"] == "Hesse_SIC_iso")["negative_failure_tests"]


if __name__ == "__main__":
    main()
