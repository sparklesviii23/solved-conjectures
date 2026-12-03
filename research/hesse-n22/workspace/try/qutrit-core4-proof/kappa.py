"""kappa*(Q) = min over nonnegative weights of lambda_max / lambda_min of sum_a w_a P_a (floating point),
and kappa_1(Q) for unit weights. kappa* is solved as: maximise t subject to t I <= sum w_a P_a <= I."""
import numpy as np, clarabel
from scipy import sparse
from lock import svec
SI = svec(np.eye(3, dtype=complex))
def kappa_star(R):
    k = len(R); P = [np.outer(r, r.conj()) for r in R]; SP = np.array([svec(p) for p in P]).T      # (21,k)
    A = np.zeros((42 + k, k + 1)); A[:21, :k] = -SP; A[:21, k] = SI; A[21:42, :k] = SP; A[42:, :k] = -np.eye(k)
    b = np.zeros(42 + k); b[21:42] = SI
    q = np.zeros(k + 1); q[k] = -1
    st = clarabel.DefaultSettings(); st.verbose = False
    sol = clarabel.DefaultSolver(sparse.csc_matrix((k+1, k+1)), q, sparse.csc_matrix(A), b,
                                 [clarabel.PSDTriangleConeT(6), clarabel.PSDTriangleConeT(6), clarabel.NonnegativeConeT(k)], st).solve()
    t = sol.x[k]
    return (np.inf if t < 1e-9 else 1/t), np.array(sol.x[:k])
def kappa_one(R):
    ev = np.linalg.eigvalsh(sum(np.outer(r, r.conj()) for r in R))
    return np.inf if ev[0] < 1e-12 else ev[-1]/ev[0]
