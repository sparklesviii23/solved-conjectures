"""Cross-check of r2_rows.rows (class-level meet in the middle, explicit rows) against
r2_lib.row_candidates + r2_lib.decomposable (object-level meet in the middle): the sets of
admissible (n, E) must agree.  Usage: python -I r2_validate2.py R N [N ...]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r2_lib as L
from r2_rows import rows
R = int(sys.argv[1])
agree = differ = skipped = 0
for N in map(int, sys.argv[2:]):
    for t in L.types_capped(N, R):
        for a in sorted(t):
            if t[a] != 1:
                continue
            try:
                m = {nE for nE in L.row_candidates(N, a, t) if L.decomposable(a, t, *nE)}
                comp, rs = rows(N, t, a)
            except L.TooBig:
                skipped += 1
                continue
            r = {(n, E) for n, E, _ in rs}
            if (r == m) if comp else (r <= m and bool(r) == bool(m)):
                agree += 1
            else:
                differ += 1
                print("DIFFER", N, L.fmt(t), a, sorted(m), sorted(r), flush=True)
    print("N=%d cumulative agree=%d differ=%d skipped=%d" % (N, agree, differ, skipped), flush=True)
