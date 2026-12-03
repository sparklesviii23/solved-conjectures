"""Part 2 (floating point): does the inequality hold triple by triple, or ray by ray without sharing Y across triples?
(i)  triple-wise: R(T) <= 1/12 for every weighted triple?  (each triple with its own worst Y)
(ii) ray-wise decoupled sufficient condition: sum_{T ni i} w(T) R(T) <= c_i / 12 for every i  (it implies the inequality, since UB <= R(T) mu_T)
(iii) the actual coupled value r (one Y shared by all triples)."""
import numpy as np
from pg import *
from single import RT
rng = np.random.default_rng(0)
for name, c, R in named():
    Ts, wt, D = gurvits(c, R)
    for kind in ("G1+", "EX"):
        RTs = np.array([RT(R[list(T)], kind, rng) if wt[q] > 1e-14 else 0. for q, T in enumerate(Ts)]); live = wt > 1e-14
        ray = [sum(wt[q]*RTs[q] for q, T in enumerate(Ts) if i in T)/c[i] for i in range(len(c))]
        r = r_value(c, R, kind)[0] if kind != "EX" else r_exact(c, R, rng)[0]
        print("%-28s %-3s | weighted triples %d, D_T %.3f..%.3f | R(T) %.4f..%.4f (alone-pass needs <= 0.0833: %d of %d pass) | ray-wise decoupled max_i %.4f | coupled r %.4f" % (name, kind, live.sum(), D[live].min(), D[live].max(), RTs[live].min(), RTs[live].max(), (RTs[live] <= 1/12 + 1e-9).sum(), live.sum(), max(ray), r), flush=True)
