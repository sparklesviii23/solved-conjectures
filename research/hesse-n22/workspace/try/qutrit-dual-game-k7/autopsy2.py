"""How close are the optimal bases of the failing sets to explicit bases? (floating point)
distance(U, W) = min over column matchings of max_a (1 - |<u_a|w_m(a)>|^2)."""
import json
from itertools import permutations
import numpy as np
from lib56 import bases56
from rules import anchored, tilted_pairs
from game import value
def dist(U, W):
    C = abs(U.conj().T @ W)**2; return min(max(1 - C[a, p[a]] for a in range(3)) for p in permutations(range(3)))
for r in json.load(open("autopsy.json")):
    R = np.array(r["R_re"]) + 1j*np.array(r["R_im"]); Bs = np.array(r["bases_re"]) + 1j*np.array(r["bases_im"]); p = np.array(r["p"])
    libs = dict(polar=bases56(R, pairs=False), pair=bases56(R)[35:], anchored=anchored(R), tilted_pair=tilted_pairs(R)); act = np.flatnonzero(p > 1e-4)
    out = {k: np.array([min(dist(Bs[b], W) for W in L) for b in act]) for k, L in libs.items()}; w = p[act]/p[act].sum()
    print("56-basis %.5f, unrestricted %.5f, %d active bases; weighted mean distance to nearest explicit basis: " % (r["v56"], r["unrestricted"], len(act)) + ", ".join("%s %.4f (max %.4f)" % (k, float(w @ d), d.max()) for k, d in out.items()))
    near = np.array([min(out, key=lambda k: out[k][t]) for t in range(len(act))]); print("   nearest family by weight: " + ", ".join("%s %.3f" % (k, w[near == k].sum()) for k in libs))
t = 0.606303; R = np.array([[1, 0, 0], [t, np.sqrt(1 - t*t), 0], [0, 0, 1]], complex)
print("pair (overlap 0.606303) + orthogonal ray, unrestricted 0.75000: polar+pair %.5f | + tilted pairs %.5f | + anchored %.5f" % (value(R, bases56(R)), value(R, bases56(R) + tilted_pairs(R)), value(R, bases56(R) + anchored(R))))
