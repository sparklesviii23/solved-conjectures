"""Stage 3 (floating point): a cone that avoids the simple regions G_3 and G_4 yet passes the true lock."""
from itertools import combinations
import numpy as np
from lock import Lock
from sample4 import invariants
T0 = (np.sqrt(88) - 1)/24
e0 = np.array([0, 0, 1.+0j]); tri = [np.array([np.cos(a), np.sin(a), 0]) + 0j for a in (0, np.pi/3, 2*np.pi/3)]
R = np.array([e0, e0, e0] + [t for t in tri for _ in (0, 1)])
P = R[:, :, None]*R[:, None, :].conj(); print("frame operator = 3I:", np.allclose(P.sum(0), 3*np.eye(3)))
G = abs(R.conj() @ R.T)
in3 = [T for T in combinations(range(9), 3) if max(G[a, b] for a, b in combinations(T, 2)) <= T0]
in4 = [Q for Q in combinations(range(9), 4) if invariants(R[list(Q)])["tmax"] <= 0.55 and invariants(R[list(Q)])["dmin"] >= 0.2]
print("triples in G_3:", len(in3), "| four-subsets with tmax <= 0.55 and dmin >= 0.2:", len(in4))
L3, L4 = Lock(3), Lock(4)
best3 = max((L3.best(R[list(T)], lo=0, hi=1, steps=16)[0], T) for T in combinations(range(9), 3) if len({tuple(np.round(R[i], 6)) for i in T}) == 3)
best4 = max((L4.best(R[list(Q)], lo=0, hi=1, steps=16)[0], Q) for Q in combinations(range(9), 4) if len({tuple(np.round(R[i], 6)) for i in Q}) == 4)
print("best true three-label value %.5f on %s" % best3); print("best true four-label value %.5f on %s" % best4)
print("its invariants:", {k: round(v, 4) for k, v in invariants(R[list(best4[1])]).items()})
