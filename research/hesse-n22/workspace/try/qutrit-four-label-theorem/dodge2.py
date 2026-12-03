import numpy as np
from itertools import combinations
from lock import Lock
from sample4 import invariants
R = np.load("dodging_cone.npy"); L4 = Lock(4)
vals = sorted(((L4.best(R[list(Q)], lo=0, hi=1, steps=14)[0], Q) for Q in combinations(range(9), 4)), reverse=True)
print("four-subsets passing 3/4 in the true SDP:", sum(v >= 0.75 for v, _ in vals), "of 126")
for v, Q in vals[:4]: print("  value %.5f subset %s invariants %s" % (v, Q, {k: round(x, 3) for k, x in invariants(R[list(Q)]).items()}))
G = abs(R.conj() @ R.T); np.set_printoptions(precision=2, suppress=True, linewidth=150); print(G)
