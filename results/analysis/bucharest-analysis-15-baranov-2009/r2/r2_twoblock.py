"""N8 (heuristic): Question-3 ratio search max ||A||/rho(A) on K_Theta, Theta = b_al^N b_{-al}^N
(two zeros of growing multiplicity: Question 2 fails as N grows, Proposition 3 of round 1),
against the single block b_0^{2N} (universal constant by Theorem 6.3). Uses the round-1
alternating search (ttolib.ratio_search). Local search with sampled rho: heuristic only."""
import sys, time, numpy as np
sys.path.insert(0, '..')
from ttolib import ratio_search
for N in (2, 4, 8, 12, 16):
    for label, a in (("two blocks +-0.8", [0.8]*N + [-0.8]*N),
                     ("two blocks +-0.95", [0.95]*N + [-0.95]*N),
                     ("one block z^2N", [0.0]*(2*N))):
        t = time.time()
        best, hist, th, T = ratio_search(a, iters=6, M=4096, seed=1)
        print(f"{label:18s} N={N:2d} (dim {2*N:2d}): ratio {best:.3f}  [{time.time()-t:.0f}s]", flush=True)
