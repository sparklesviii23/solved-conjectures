"""FLOAT proposer for rank1_certificates.json (exactness is re-checked by verify_rank1_dual.py).
1) grid-search azimuths (0, a, b) of three coplanar rays at Bloch height 3/5 for the most negative
   Q-free rank-1 game value eps(1/15) (rank1.Rank1Lock);  2) round phases into Q(w) with |z| = 1 exactly
   (z = alpha / conj(alpha));  3) exact barycentric Pinch witness;  4) separating s and dual (H, eta) by CVXPY;
   5) exact repair of eta by LDL back-off.
Usage: python build_rank1.py [GRID]"""
import json, sys, os
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
import numpy as np
import cvxpy as cp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_rank1_dual as V  # noqa: E402
from rank1 import Rank1Lock, coplanar  # noqa: E402

S3 = np.sqrt(3.0)
def to_qw(z, den=10**9):
    z = complex(z); b = 2 * z.imag / S3; a = z.real + b / 2
    return (Fr(a).limit_denominator(den), Fr(b).limit_denominator(den))
def qw_c(x): return complex(float(x[0]) - float(x[1]) / 2, float(x[1]) * S3 / 2)
def s2(x): return [str(x[0]), str(x[1])]


def grid(G):
    L = Rank1Lock(3); best = None
    for a in np.linspace(5, 175, G):
        for b in np.linspace(a + 5, a + 175, G):
            if 360 - b >= 180: continue          # origin must lie inside the horizontal triangle
            e = L.eps(coplanar(np.radians([0, a, b])), 1 / 15)
            if np.isfinite(e) and (best is None or e < best[0]): best = (e, a, b)
    return best


def exact_rays(az):
    out = []
    for d in az:
        alpha = to_qw(np.exp(1j * np.radians(d) / 2), 10**4)            # z = alpha/conj(alpha) has phase ~ d
        z = V.mul(alpha, V.cj(alpha)); nz = V.real(z)
        num_ = V.mul(alpha, alpha)                                       # alpha/conj(alpha) = alpha^2/|alpha|^2
        z = (num_[0] / nz, num_[1] / nz)
        out.append([(Fr(0), Fr(0)), (Fr(2), Fr(0)), z])
    return out


def barycentric(rays):
    # solve sum l_k z_k = 0 (two rational coordinates of Q(w)), sum l_k = 1
    A = [[r[2][0] for r in rays], [r[2][1] for r in rays], [Fr(1)] * 3]; rhs = [Fr(0), Fr(0), Fr(1)]
    M = [row[:] + [v] for row, v in zip(A, rhs)]
    for c in range(3):
        p = next(r for r in range(c, 3) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        for r in range(3):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][3] / M[i][i] for i in range(3)]


def separate(Rf, tau):
    n = len(Rf); P = [np.outer(r, r.conj()) / np.vdot(r, r).real for r in Rf]
    s = cp.Variable(n, nonneg=True); d = cp.Variable(); cons = [cp.sum(s) == 1]; HH, EE = {}, {}
    for m in combinations_with_replacement(range(n), 3):
        H = cp.Variable((3, 3), hermitian=True); e = cp.Variable(3)
        for a in range(3):
            M = s[m[a]] * P[m[a]] - H - e[a] * np.eye(3); cons.append((M + M.H) / 2 >> 0)
        cons.append(cp.real(cp.trace(H)) + cp.sum(e) - tau * sum(s[l] for l in m) >= d); HH[m], EE[m] = H, e
    cp.Problem(cp.Maximize(d), cons).solve(solver=cp.CLARABEL)
    return d.value, s.value, {m: HH[m].value for m in HH}, {m: EE[m].value for m in EE}


if __name__ == "__main__":
    G = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    e, a, b = grid(G); print("grid best eps(1/15) = %+.6f at azimuths 0, %.2f, %.2f" % (e, a, b))
    rays = exact_rays([0, a, b]); lam = barycentric(rays); assert all(x >= 0 for x in lam)
    Rf = np.array([[qw_c(x) for x in r] for r in rays])
    d, s, Hv, Ev = separate(Rf, 1 / 15); print("SDP separation d = %+.6e  s = %s" % (d, np.round(s, 6)))
    sq = [Fr(float(x)).limit_denominator(10**6) for x in s]; tot = sum(sq); sq = [x / tot for x in sq]
    P = [V.proj(r) for r in rays]; Y = [V.mscale(si, Pi) for si, Pi in zip(sq, P)]
    mult, bump = [], Fr(0)
    for m in combinations_with_replacement(range(3), 3):
        Hf = (Hv[m] + Hv[m].conj().T) / 2; Hq = [[None] * 3 for _ in range(3)]
        for i in range(3):
            Hq[i][i] = (Fr(Hf[i, i].real).limit_denominator(10**9), Fr(0))
            for j in range(i + 1, 3):
                Hq[i][j] = to_qw(Hf[i, j]); Hq[j][i] = V.cj(Hq[i][j])
        Yf = [np.array([[qw_c(x) for x in row] for row in Yk]) for Yk in Y]; Hc = np.array([[qw_c(x) for x in r] for r in Hq])
        eta = []
        for a_ in range(3):
            lm = np.linalg.eigvalsh(Yf[m[a_]] - Hc)[0]; marg = 1e-10
            while True:
                et = Fr(lm - marg).limit_denominator(10**12)
                if V.pos_def(V.msub(V.msub(Y[m[a_]], Hq), V.eye(et))): break
                marg *= 10
            eta.append(et); bump = max(bump, V.real(V.sub(Y[m[a_]][1][1], Hq[1][1])) - et + 1)
        gap = V.tr(Hq) + sum(eta) - Fr(1, 15) * sum(sq[l] for l in m); assert gap > 0, (m, float(gap))
        mult.append(dict(labels=list(m), H=[[s2(x) for x in r] for r in Hq], eta=[str(x) for x in eta]))
    C = dict(pair=dict(a=225, b=324, c=11, d=13),
             counterexample=dict(tau="1/15", azimuths_deg=[0, float(a), float(b)], rays=[[s2(x) for x in r] for r in rays],
                                 w=[str(x) for x in lam], s=[str(x) for x in sq], multisets=mult, bump=str(bump),
                                 float_eps=float(e), float_sep=float(d)))
    json.dump(C, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rank1_certificates.json"), "w"), indent=1)
    print("wrote rank1_certificates.json")
