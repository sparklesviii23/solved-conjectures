"""Cross-check of the meet-in-the-middle search r2_lib.row_candidates against a plain one-pass DP
written separately here, on every (type, singleton class) at the given N with rank <= R.
Instances where either search exceeds its state cap are counted as skipped.
Usage: python -I r2_validate.py R N [N ...]"""
import os, sys, time
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r2_lib as L

def plain(N, a, t, cap=300_000):
    st = {(a, a * a, a ** 3, a ** 4)}
    for b in sorted(t):
        for _ in range(t[b]):
            st = {(s1 + b * b * c, s2 + b * b * c * c, s3 + b * b * c ** 3, s4 + b * b * c ** 4)
                  for (s1, s2, s3, s4) in st for c in range(1 - a, a) if c % (a // gcd(a, b)) == 0
                  if s2 + b * b * c * c <= N}
            if len(st) > cap:
                return None
    return {(s3 // N, s4 // N) for (s1, s2, s3, s4) in st
            if s1 == 0 and s2 == N and s3 % N == 0 and s4 % N == 0 and s3 >= 0}

R = int(sys.argv[1])
agree = differ = skipped = 0
for N in map(int, sys.argv[2:]):
    for t in L.types_capped(N, R):
        for a in sorted(t):
            if t[a] != 1:
                continue
            t0 = time.time()
            try:
                m = L.row_candidates(N, a, t)
            except L.TooBig:
                skipped += 1
                continue
            t1 = time.time()
            p = plain(N, a, t)
            if p is None:
                skipped += 1
                continue
            if p == m:
                agree += 1
            else:
                differ += 1
                print("DIFFER", N, L.fmt(t), a, sorted(p), sorted(m), flush=True)
    print("N=%d cumulative agree=%d differ=%d skipped=%d" % (N, agree, differ, skipped), flush=True)
