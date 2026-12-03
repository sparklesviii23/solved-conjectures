"""Exact LP obstruction on stored binary64 master rows.  Standard library only.

    cd /tmp && python3 -IS /abs/path/verify_obstruction.py /abs/path/obstruction.json [B]

Every stored float is read as the exact rational it denotes.  Consider the finite LP
    minimise tau  subject to  sum_c A_rc x_c + loss_r <= 0  for the stored rows r,
    tau >= 0, x_free free, x_pos >= 0.
For rational w >= 0 normalised so that sum_r w_r A_r,tau = -1 exactly, put
rho_c = sum_r w_r A_rc.  Summing the rows with weights w gives, for every feasible x,
    tau >= sum_r w_r loss_r + sum_{c free} x_c rho_c + sum_{c pos} x_c rho_c
        >= sum_r w_r loss_r - B * ( sum_{c free} |rho_c| + sum_{c pos} max(0, -rho_c) )
whenever max_c |x_c| <= B.  (The rounded dual cannot cancel the free columns exactly because
numerically dependent columns are only approximately dependent in binary64.)
The script prints the exact bound at B (default 10^4, the master LP's multiplier box) and the
largest B for which the bound still exceeds 1/12, then rejects three injected mutations.
Scope (exact): the stored row coefficients only; their physical origin is float.
"""
import json, sys
from fractions import Fraction as F


def certify(doc, mutation=''):
    kinds = doc['kinds']
    rows = [[F(v) for v in r] for r in doc['rows']]
    if mutation == 'column':
        c = kinds.index('free')
        for r in rows: r[c] = -r[c] + F(1, 1000)
    A = [r[:-1] for r in rows]; loss = [r[-1] for r in rows]
    if mutation == 'loss': loss = [l - F(1, 10) for l in loss]
    w = [F(v) if v > 0 else F(0) for v in doc['weights']]
    if mutation == 'weight': w[max(range(len(w)), key=lambda a: w[a])] *= -1
    assert all(v >= 0 for v in w), 'negative dual weight'
    tau = kinds.index('tau')
    norm = -sum(w[r] * A[r][tau] for r in range(len(w)))
    assert norm > 0
    w = [v / norm for v in w]
    leak = F(0)
    for c, k in enumerate(kinds):
        if k == 'tau': continue
        rho = sum(w[r] * A[r][c] for r in range(len(w)))
        leak += abs(rho) if k == 'free' else max(F(0), -rho)
    base = sum(w[r] * loss[r] for r in range(len(w)))
    assert base > F(1, 12), 'weighted loss not above 1/12'
    bmax = (base - F(1, 12)) / leak if leak else None
    return base, leak, bmax, sum(1 for v in w if v > 0)


def floor9(q): return (q * 10**9).numerator // (q * 10**9).denominator


def main():
    if not __debug__: raise RuntimeError('assertions required')
    doc = json.loads(open(sys.argv[1]).read())
    B = F(sys.argv[2]) if len(sys.argv) > 2 else F(10**4)
    base, leak, bmax, support = certify(doc)
    bound = base - B * leak
    assert bound > F(1, 12), 'bound at B not above 1/12'
    print('exact %s: %d stored rows, %d with positive dual weight; every multiplier vector with max|x_c| <= %s has '
          'tau >= %d/10^9 (floor) > 1/12; the bound stays above 1/12 for max|x_c| <= %s (floor)' % (
              doc['source'], len(doc['rows']), support, B, floor9(bound),
              'infinity' if bmax is None else str(bmax.numerator // bmax.denominator)), flush=True)
    rejected = 0
    for mut in ('loss', 'weight', 'column'):
        try:
            base2, leak2, bmax2, _ = certify(doc, mut)
            assert base2 - B * leak2 > F(1, 12)
        except (AssertionError, ZeroDivisionError):
            rejected += 1
        else:
            raise SystemExit('mutation accepted: ' + mut)
    print('exact mutations rejected: %d/3' % rejected, flush=True)


if __name__ == '__main__':
    main()
