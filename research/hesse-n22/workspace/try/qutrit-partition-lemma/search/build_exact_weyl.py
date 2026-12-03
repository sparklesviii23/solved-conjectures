"""Generate exact-field certificate data from approximate conic solutions."""

from fractions import Fraction
from itertools import combinations
import gzip
import json
from pathlib import Path

import numpy as np

from exact_weyl import verify_weyl
from partition_sdp import PartitionSDP
from stress import weyl

FIDUCIAL = [[-389, -7592], [68431, 5890], [-70841, 2684]]
DEN = 10**13


def encode(a, traceless=False):
    diag = a.diagonal().real[:2 if traceless else 3]
    above = [x for i, j in combinations(range(3), 2) for x in (a[i,j].real, a[i,j].imag/np.sqrt(3))]
    return [round(x*DEN) for x in (*diag, *above)]


def build():
    fiducial = np.array(FIDUCIAL, dtype=float)
    rays = weyl(fiducial[:, 0] + 1j*np.sqrt(3)*fiducial[:, 1])
    c = {"denominator": DEN, "fiducial": FIDUCIAL, "fits": {}}
    fixed = PartitionSDP(tolerance=1e-10)
    adaptive = PartitionSDP(adaptive=True, tolerance=1e-10)
    for key, alpha, solver in [("1/2", .5, fixed), ("1", 1, fixed), ("2", 2, fixed),
                               ("adaptive", None, adaptive)]:
        r = solver.solve(rays, alpha, details=True)
        lower = Fraction(int(r["v"]*10**6)-1, 10**6)
        upper = Fraction(int(r["dual_v"]*10**6)+2, 10**6)
        lower_float = float(lower)
        x = r["effects"] - r["masses"][:, None, None, None] * np.eye(3)/3
        x *= lower_float/r["v"]
        # Stabilize rounding where the numerical cone has extremely small trace.
        least = np.linalg.eigvalsh(x).min(axis=(1, 2))
        slack = np.maximum(0, r["masses"]/3 - 5e-11)
        factors = np.minimum(1, slack / np.maximum(-least, 1e-30))
        x *= factors[:, None, None, None]
        c["fits"][key] = row = {
            "lower": str(lower),
            "upper": str(upper),
            "numerical": r["v"],
            "primal": [[encode(a, traceless=True) for a in block[:2]] for block in x],
            "witness": [encode(w, traceless=True) for w in r["witness"]],
            "support": [
                [encode(h + 2e-8*np.eye(3)), [round(d*DEN) for d in shifts]]
                for h, shifts in zip(r["support"], r["support_shifts"])
            ],
        }
        if key == "adaptive":
            row["weights"] = [round(max(x, 0)*DEN) for x in r["probabilities"]]
    return c


if __name__ == "__main__":
    result = build()
    print(verify_weyl(result))
    data = json.dumps(result, separators=(",", ":")).encode()
    Path(__file__).with_name("exact_weyl.json.gz").write_bytes(gzip.compress(data, mtime=0))
