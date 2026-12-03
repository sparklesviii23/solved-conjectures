"""Build the archived sharp Hesse witness for the independent numerical audit."""

import argparse
import json
from pathlib import Path

import numpy as np

from adversarial import audit


def run():
    roots = sorted(r.real for r in np.roots([8,0,-24,0,18,0,-3]) if r.real > 0)
    d,m,h = roots
    u = (h+m)/(3-d)
    P = np.zeros((10,4,4),complex)
    for z in range(3):
        for x in range(3):
            v = np.roll(np.array([0,1,-1])*np.exp(2j*np.pi*z*np.arange(3)/3),x)/np.sqrt(2)
            P[x+3*z,:3,:3] = np.outer(v,v.conj())
    W = P.copy()
    W[:9] += -17/25*np.eye(4) + d*np.diag([0,0,0,1])
    result = audit(W, sweeps=80, hops=12, binary_fixture=True)
    result["tested_cap"] = 3*(-17/25) + d + (3-d)*u*u
    result["score_minus_cap"] = result["score"] - result["tested_cap"]
    basis = result.pop("basis")
    result["labels"] = result["labels"].tolist()
    result["basis_unitarity_residual"] = abs(basis.conj().T @ basis-np.eye(4)).max()
    result["rigorous"] = False
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary_fixture", type=Path)
    args = parser.parse_args()
    result = run()
    args.binary_fixture.write_text(json.dumps(result.pop("binary_fixture")))
    print(json.dumps(result,indent=2))
