"""After the counterexample: adaptive-weight value at that frame, and how low the squared law goes (float)."""
import sys, numpy as np, cma
from common import *
from partition_sdp import PartitionSDP
R = np.load("candidate_three_pair.npy")
ad = PartitionSDP(adaptive=True).solve(R, details=True)
print("candidate: alpha 1,2,3,4:", [round(value(R, a), 6) for a in (1, 2, 3, 4)], "| adaptive partition weights:", round(float(ad["v"]), 6), "| t3", round(T3, 6))
def f(x):
    Q = retract((x[:27] + 1j*x[27:]).reshape(9, 3), it=400)
    if Q is None: return 2.
    v = value(Q, 2.0); return v if np.isfinite(v) else 2.
es = cma.CMAEvolutionStrategy(np.r_[R.real.ravel(), R.imag.ravel()], 0.03, {'seed': 5, 'verbose': -9, 'maxfevals': int(sys.argv[1]), 'popsize': 20})
k = 0
while not es.stop():
    X = es.ask(); es.tell(X, [f(x) for x in X]); k += 1
    if k % 25 == 0: print("  evals", es.countevals, "best", round(es.result.fbest, 6), flush=True)
Q = retract((es.result.xbest[:27] + 1j*es.result.xbest[27:]).reshape(9, 3)); np.save("d2_low_frame.npy", Q)
G = abs(Q.conj() @ Q.T); np.fill_diagonal(G, 0)
print("lowest squared-law value found", es.result.fbest, "| same frame alpha=1:", value(Q, 1.0), "adaptive:", float(PartitionSDP(adaptive=True).solve(Q, details=True)["v"]), "max pair overlap", G.max())
