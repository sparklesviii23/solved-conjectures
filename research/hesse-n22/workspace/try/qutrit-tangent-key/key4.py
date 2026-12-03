"""Four-label key (floating point). For a nine-ray cone, margin(S) is the optimal eps in the lock SDP at v = 3/4
restricted to the labels in S. F_k(cone) = max over k-subsets of margin(S). F_k >= 0 means k labels suffice."""
import time, json
from itertools import combinations
import numpy as np
from lock import Lock, hesse
_L = {}
def margin(R, S, v=0.75):
    k = len(S)
    if k not in _L: _L[k] = Lock(k)
    L = _L[k]; L.prepare(R[list(S)]); sol = L.solve((1 - v)/3)
    return sol.x[L.ie] if str(sol.status) in ("Solved", "AlmostSolved") else -1.0
def F(R, k=4, v=0.75):
    best = (-9, None)
    for S in combinations(range(len(R)), k):
        m = margin(R, S, v)
        if m > best[0]: best = (m, S)
    return best
if __name__ == "__main__":
    from keyA import frames
    for name, R in frames().items():
        t = time.time(); m3 = F(R, 3); m4 = F(R, 4); 
        print("%-20s best triple margin %+.5f %s | best 4-subset margin %+.5f %s  (%.1fs)" % (name, m3[0], m3[1], m4[0], m4[1], time.time()-t), flush=True)
    H = hesse(); vals = sorted({round(margin(H, S), 6) for S in combinations(range(9), 4)})
    print("Hesse: distinct 4-subset margins at 3/4:", vals)
