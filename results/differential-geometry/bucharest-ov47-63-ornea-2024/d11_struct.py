# Replay: python3 -I d11_struct.py m starts seed
# For random solvable unimodular LCK Hermitian algebras (as in d11_search.py) report the block data
# of part3_round2.md section 2: D11, |v| (v = m-part of [e0,e1]), |N00| (m-block of ad_e1),
# tr(J0 N00), |N00^-|, and whether e1 lies in [h,h] (rank test), h = ker theta.
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L
import d11_search as S

m = S.m; J = S.J
def frame(th):
    e0 = th/np.linalg.norm(th); e1 = J@e0
    P = np.eye(m) - np.outer(e0, e0) - np.outer(e1, e1)
    # orthonormal J-adapted basis of m-block
    B = []
    for v in np.eye(m):
        w = P@v
        for b in B: w = w - (b@w)*b
        if np.linalg.norm(w) < 1e-6: continue
        w = w/np.linalg.norm(w); Jw = J@w
        for b in B: Jw = Jw - (b@Jw)*b
        B += [w, Jw/np.linalg.norm(Jw)]
        if len(B) == m-2: break
    return e0, e1, np.array(B).T
if __name__ == '__main__':
    rng = np.random.default_rng(S.seed)
    for s in range(S.N):
        x0 = rng.normal(size=S.nC + m)
        sol = least_squares(S.resid, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        if np.linalg.norm(S.resid(sol.x)) > 1e-9: continue
        C, th = S.unpack(sol.x)
        e0, e1, Bm = frame(th)
        D11 = L.br(C, e0, e1)@e1
        v = Bm.T@L.br(C, e0, e1)
        A1 = L.ad(C, e1); N00 = Bm.T@A1@Bm; J0 = Bm.T@J@Bm
        Nm = (N00 + J0@N00@J0)/2
        # [h,h]: h = span(e1, Bm)
        H = np.column_stack([e1, Bm]); brs = []
        for i in range(H.shape[1]):
            for j in range(i+1, H.shape[1]): brs.append(L.br(C, H[:, i], H[:, j]))
        Bh = np.array(brs).T
        r1 = np.linalg.matrix_rank(Bh, 1e-7); r2 = np.linalg.matrix_rank(np.column_stack([Bh, e1]), 1e-7)
        print('start %2d D11 %+.4f |v| %.2e |N00| %.2e trJN00 %+.4f |N00^-| %.2e  e1 in [h,h]: %s  dim[h,h]=%d' % (
            s, D11, np.linalg.norm(v), np.linalg.norm(N00), np.trace(J0@N00), np.linalg.norm(Nm), r1 == r2, r1))
