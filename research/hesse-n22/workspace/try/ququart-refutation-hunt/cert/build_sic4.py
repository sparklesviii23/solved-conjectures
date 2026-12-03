"""Generate exact-checkable SIC4 fixtures from the numerical LP and small SDPs."""

import argparse
import gzip
import json
from fractions import Fraction as Q
from pathlib import Path

import cvxpy as cp
import numpy as np

from rationalize_primal import convert
from sic4_exact import pattern_classes, verify


def generate(numerical):
    scale = 10**11
    inflation = 30_000
    problems = {}
    W = numerical["W"]

    def real_number(value):
        return str(Q(int(round(value*scale)),scale))

    def complex_number(value):
        return [real_number(value.real),real_number(value.imag)]

    def majorant(labels):
        unique, counts = np.unique(labels, return_counts=True)
        key = tuple(counts)
        k = len(key)
        if k == 1:
            A = W[unique[0]]
            t = [0]
        else:
            if key not in problems:
                args = [cp.Parameter((4,4), hermitian=True) for _ in range(k)]
                Y = cp.Variable((4,4), hermitian=True)
                shifts = cp.Variable(k)
                constraints = [Y + shifts[j]*np.eye(4) >> args[j] for j in range(k)]
                problem = cp.Problem(cp.Minimize(cp.real(cp.trace(Y))+counts@shifts),
                                     constraints + [shifts[0] == 0])
                problems[key] = (args,Y,shifts,problem)
            args,Y,shifts,problem = problems[key]
            for arg, a in zip(args,unique):
                arg.value = (W[a]+W[a].conj().T)/2
            problem.solve(solver="CLARABEL",tol_gap_abs=1e-9,tol_feas=1e-9,tol_gap_rel=1e-9,
                          max_iter=100)
            if problem.status not in ("optimal","optimal_inaccurate"):
                raise RuntimeError(problem.status)
            A,t = Y.value,shifts.value
        A = (A+A.conj().T)/2 + (inflation/scale)*np.eye(4)
        score = np.trace(A).real + counts@t
        return {"labels": labels,"matrix": [[complex_number(v) for v in row] for row in A],
                "shifts": [real_number(v) for v in t]}, score

    matches = [majorant(pat) for pat in sorted(pattern_classes())]
    cap = max(s for _,s in matches) + 1e-8
    majorants = [record for record,_ in matches]
    primal = convert([],numerical["weights"],numerical["bases"],numerical["labels"],
                     "0.825489", "0.999995371734",10**12)["primal"]
    return {"witness": [[complex_number(v) for v in row] for row in (W[0]+W[0].conj().T)/2],
            "cap": real_number(cap), "majorants": majorants,
            "lower": primal["visibility"], "upper":"0.825496",
            "scale": primal["scale"], "chart_denominator":primal["chart_denominator"],
            "strategies":primal["strategies"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    with np.load(args.source,allow_pickle=False) as fixture:
        data = generate(fixture)
    verify(data)
    args.output.write_bytes(gzip.compress(json.dumps(data,separators=(",",":")).encode(),mtime=0))
