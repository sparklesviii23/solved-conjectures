"""Sweep Tests B and E over every N < NMAX that passes the Lemma A dimension test.
Prints, per N, the number of types, survivors and the smallest surviving rank.
Usage: python -I sweep.py NMAX   (run from this folder)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enum_dims import run
from check_types import types, check
nmax = int(sys.argv[1])
strict, _ = run(nmax)
low = None
for N in strict:
    ts = types(N)
    surv = []
    for t in ts:
        tt = {d: n for d, n in t.items() if n}
        if check(N, tt).startswith("SURV"):
            surv.append(1 + sum(tt.values()))
    m = min(surv) if surv else None
    if m is not None and (low is None or m < low[1]):
        low = (N, m)
    print("N=%d types=%d survivors=%d min_surviving_rank=%s" % (N, len(ts), len(surv), m), flush=True)
print("smallest surviving rank over all N < %d: %s" % (nmax, low))
