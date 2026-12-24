"""(F_5^2:Q8) x C3 (order 600): the criterion fails, because sigma x id
(sigma: v -> 2v) is outer and fixes every admissible type.
Usage: python -I obs_product200.py"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obs_core import *
from obs_groups import *
P, _ = mat_group(q8_in_sl2(5), 5)
G = direct_product(P, cyclic(3), "F5^2:Q8 x C3")
t = time.time()
v, w, info, TD = decide(G)
Om = [x for x in range(len(TD.types)) if TD.admissible[x]]
triv = sum(1 for p in TD.perms if all(p[x] == x for x in Om))
print(G.name, "verdict:", v, info, "automorphisms acting trivially on admissible types:", triv, "of", len(TD.auts), "(|Inn| = %d)" % (G.n // len(TD.Z)), round(time.time() - t, 1), "s")
