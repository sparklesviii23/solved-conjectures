"""Export an exact-replay candidate for a master's stored rows (float LP, unbounded multipliers).

Usage: python export_obstruction.py run1/A-Core-6.npz out.json
The LP min tau s.t. rows @ x + loss <= 0 is re-solved on the stored (active) rows with
tau >= 0, free multipliers unbounded and positive multipliers >= 0 (no artificial bound).
Its dual, the tight columns and an inclusion-reduced row subset are written for
verify_obstruction.py, which redoes everything in exact rational arithmetic.
"""
import json, sys
import numpy as np
from scipy.optimize import linprog


def lp(A, loss, kinds):
    bounds = [(0, None) if k == 'tau' else (None, None) if k == 'free' else (0, None) for k in kinds]
    r = linprog(np.eye(1, A.shape[1])[0], A_ub=A, b_ub=-loss, bounds=bounds, method='highs-ds')
    assert r.success, r.message
    return r


def main():
    src, dst = sys.argv[1], sys.argv[2]
    f = np.load(src)
    names = [str(n) for n in f['names']]
    bd = f['bounds']
    kinds = ['tau' if n == 'tau' else 'free' if lo < 0 else 'pos' for n, (lo, hi) in zip(names, bd)]
    rows = f['rows']; A = rows[:, :-1]; loss = rows[:, -1]
    r = lp(A, loss, kinds)
    tau = r.x[0]
    print('float unbounded refit on %d stored rows: tau %.9f' % (len(rows), tau))
    keep = list(range(len(rows)))
    w = -r.ineqlin.marginals
    # greedy inclusion reduction keeping tau > 1/12
    if tau > 1 / 12:
        for j in sorted(keep, key=lambda a: w[a]):
            trial = [a for a in keep if a != j]
            try:
                rr = lp(A[trial], loss[trial], kinds)
            except AssertionError:
                continue                      # solver failure: keep the row
            if rr.x[0] > 1 / 12 + 1e-7:
                keep = trial
        rr = lp(A[keep], loss[keep], kinds)
        print('float reduced support %d rows: tau %.9f' % (len(keep), rr.x[0]))
        w = -rr.ineqlin.marginals
        rc = A[keep].T @ w
        tight = [c for c, k in enumerate(kinds) if k in ('tau', 'free') or (k == 'pos' and rc[c] < 1e-9)]
        doc = dict(source=src, names=names, kinds=kinds, rows=rows[keep].tolist(), labels=[str(f['labels'][a]) for a in keep],
                   weights=w.tolist(), tight=tight, tau_float=float(rr.x[0]))
        open(dst, 'w').write(json.dumps(doc))
    else:
        print('float: unbounded refit is below 1/12 on the stored rows; no obstruction exported')


if __name__ == '__main__':
    main()
