"""Propose rational collision rows. The replay uses collision.py alone."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from collision import CASES, F, check_band


def fit(v, lo, hi):
    v, lo, hi = map(float, (v, lo, hi))
    ratio = 3 / (1 - v) - 2
    cap = [(2 - (1 - v) / (v * z)) / 3 for z in (lo, hi)]
    p = np.unique(np.r_[np.linspace(0, 1 / 3, 3001), np.clip(cap, 0, 1 / 3)])
    lower = np.maximum(lo, (1 - v) / (v * (2 - 3 * p)))
    upper = np.minimum.reduce([
        np.full_like(p, hi * ratio),
        (1 + 2 * v) / (1 - v + 3 * v * p),
        lo + (1 - lo) / np.maximum(p, 1e-15),
    ])
    rows = []
    values = []
    for default in (False, True):
        top = np.minimum(upper, hi) if default else upper
        good = lower <= top + 1e-13
        x = np.tile(p[good], 2)
        y = np.r_[lower[good], top[good]]
        rows.append(np.c_[x * y, x, x * 0 + default, x * 0 + (not default)])
        values.append(x * x * y)
    solution = linprog(
        [-1, -1, -1, -8],
        A_ub=np.vstack(rows), b_ub=np.hstack(values),
        bounds=[(None, None), (None, None), (None, 0), (None, 0)],
        options={"threads": 1},
    )
    assert solution.success, solution.message
    return [int(np.floor(coefficient * 10**10)) for coefficient in solution.x]


def main():
    results = {}
    for visibility, baseline, b, c in CASES:
        v, endpoint, B, C = map(F, (visibility, baseline, b, c))
        results[visibility] = []
        for step in map(F, ("1/100", "1/500", "1/2000", "1/10000", "1/100000")):
            while True:
                right = endpoint + step
                coef = fit(v, endpoint, right)
                # Try descending rational padding until a positive, exact row is found.
                for offset in (100000, 20000, 4000, 1000, 100):
                    band = [str(endpoint), str(right), [*coef[:2], coef[2]-offset, coef[3]-offset]]
                    try:
                        check_band(v, B, C, band)
                    except AssertionError:
                        continue
                    results[visibility].append(band)
                    endpoint = right
                    print(visibility, endpoint, float(endpoint), flush=True)
                    break
                else:
                    break
    Path(__file__).with_name("collision.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
