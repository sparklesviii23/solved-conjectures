"""FLOAT: the Q-free rank-1 lock.

For unit rays v_i and visibility v (tau = (1-v)/3), find a mixture N of labelled orthonormal bases with
    tau tr(N_i) - <v_i|N_i|v_i>  >= eps   for every label i.
By minimax (compact convex strategy sets), eps >= 0  <=>  for EVERY cost weight s on the simplex some labelled
basis has payoff  sum_a s_{l_a}(tau - |<u_a, v_{l_a}>|^2) >= 0, i.e. the Q-free rank-1 dual theorem at that v.
The mixture parametrisation (ternary blocks, (1,2) pair blocks, single blocks) is the archived Lock class.
"""
import os, sys
import numpy as np
from scipy import sparse
import clarabel

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "qutrit-four-ray-bridge"))
from lock import Lock, B as BASIS  # noqa: E402

OK = ("Solved", "AlmostSolved")


class Rank1Lock(Lock):
    def prepare(self, R):
        R = np.asarray(R, complex); R = R / np.linalg.norm(R, axis=1, keepdims=True)
        n = self.n; self.R = R; Pv, T = [], []
        e0 = np.zeros(9); e0[0] = np.sqrt(3)
        for i in range(n):
            Li = self.L[9 * i:9 * i + 9]
            vb = np.array([np.real(R[i].conj() @ BASIS[k] @ R[i]) for k in range(9)])
            Pv.append(sparse.csr_matrix(vb[None, :]) @ Li); T.append(sparse.csr_matrix(e0[None, :]) @ Li)
        self.Pv = sparse.vstack(Pv).tocsr(); self.T = sparse.vstack(T).tocsr()
        self.ecol = sparse.csr_matrix((np.ones(n), (np.arange(n), np.full(n, self.ie))), shape=(n, self.N))

    def solve(self, tau):
        n = self.n
        lab = -(tau * self.T - self.Pv) + self.ecol
        A = sparse.vstack([self.fixed_psd[:1], self.fixed_psd[1:], lab]).tocsc()
        A.sum_duplicates(); A.eliminate_zeros(); A.sort_indices()
        b = np.zeros(A.shape[0]); b[0] = 1
        cones = [clarabel.ZeroConeT(1)] + [clarabel.PSDTriangleConeT(6) for _ in range(self.nblocks)] + \
                [clarabel.NonnegativeConeT(n), clarabel.NonnegativeConeT(n)]
        st = clarabel.DefaultSettings(); st.verbose = False
        return clarabel.DefaultSolver(sparse.csc_matrix((self.N, self.N)), self.q, A, b, cones, st).solve()

    def eps(self, R, tau):
        self.prepare(R); s = self.solve(tau)
        return float(s.x[self.ie]) if str(s.status) in OK else np.nan

    def vis(self, R, lo=0.5, hi=1.0, steps=40):
        self.prepare(R)
        for _ in range(steps):
            v = (lo + hi) / 2; s = self.solve((1 - v) / 3)
            if str(s.status) in OK and s.x[self.ie] >= -1e-10: lo = v
            else: hi = v
        return lo


def pinch(R):
    """min_w lambda_max(sum w_i P_i) (float, small SDP via clarabel)."""
    import cvxpy as cp
    R = np.asarray(R, complex); R = R / np.linalg.norm(R, axis=1, keepdims=True)
    w = cp.Variable(len(R), nonneg=True); t = cp.Variable()
    V = sum(w[i] * np.outer(R[i], R[i].conj()) for i in range(len(R)))
    p = cp.Problem(cp.Minimize(t), [cp.sum(w) == 1, t * np.eye(3) - V >> 0]); p.solve(solver=cp.CLARABEL)
    return p.value, w.value


def coplanar(phis, h=0.6):
    """Rays in span(e1,e2) whose Bloch vectors sit at height h with azimuths phis."""
    c, s = np.sqrt((1 + h) / 2), np.sqrt((1 - h) / 2)
    return np.array([[0, c, s * np.exp(1j * p)] for p in phis])


if __name__ == "__main__":
    W = np.exp(2j * np.pi / 3)
    tests = {
        "lights (equilateral, h=3/5)": coplanar([0, 2 * np.pi / 3, 4 * np.pi / 3]),
        "two rays |<v1,v2>|^2=9/25": np.array([[1, 0, 0], [0.6, 0.8, 0]]),
        "coplanar h=3/5 azimuths 0,100,230 deg": coplanar(np.radians([0, 100, 230])),
        "coplanar h=3/5 azimuths 0,95,190 deg": coplanar(np.radians([0, 95, 190])),
        "coplanar h=0.55 azimuths 0,100,230 deg": coplanar(np.radians([0, 100, 230]), 0.55),
    }
    for name, R in tests.items():
        L = Rank1Lock(len(R)); pv, w = pinch(R)
        print("%-42s pinch lmax=%.6f  eps(1/15)=%+.6f eps(1/12)=%+.6f  rank-1 vis=%.6f" % (
            name, pv, L.eps(R, 1 / 15), L.eps(R, 1 / 12), L.vis(R)))
