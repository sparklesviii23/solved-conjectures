"""Stripped cores of G1+ on Parseval frames (floating point).  Uses pg.py (copy from ../qutrit-parseval-gurvits/).
Branches of a triple T = (i, j, k), positions s = 0, 1, 2 (each is lin.y - |M y|, concave in Y; plain branches have M = None):
   P          polar basis, no Givens (this is F1)
   P01 P02 P12  polar basis + exact Givens in one column plane (these three are G1)
   A0 A1 A2   anchored basis at position s (u_s = psi_s, Lowdin pair of the other two projected to psi_s^perp), no Givens
   A{s}{pq}   anchored basis at s + exact Givens in column plane (p, q)
   L0 L1 L2   basis-free:  L_s = (1/2) tr(P_s^perp (Y_b + Y_c)) - (1/2)(lmax - lmin)(P_s^perp (Y_b - Y_c) P_s^perp)
              (equal to A{s}{pq} with {p, q} the two positions other than s; built here from ANY basis of psi_s^perp, no Lowdin)
A kind is a list of cuts; a cut is {branch: coefficient}; bound(T, Y) = min over cuts of sum coef * branch.
   Core-3  min(L0, L1, L2)            Core-4  min(P, L0, L1, L2)          Core-6  min(P01, P02, P12, L0, L1, L2)
   Core-9  min over A{s}{pq}          G1+     Core-9 and P01, P02, P12    F1, F4, G1 as before
   Lin-13  min(P, 12 fixed bases M{s}{k} that contain psi_s)   (no square root anywhere: every branch linear in Y)
   Lin-7n / Lin-7s  P and the 6 natural / 6 swapped assignments;  Lin-12 without P;  Lin-16 = Lin-13 and the three anchored Lowdin bases
   Aa:g  one cut (1 - sum beta) P + sum beta_a L_a with beta_a = g s_a (rescaled if the sum exceeds 1);  Ab:c0  beta_a = s_a/(c0 + sum s)
   Ac:g  beta_a = g sig_a;  Ad:c0  beta_a = sig_a/(c0 + sum sig);  Af:c0:k  beta_a = s_a/(c0 + k sum s);  Ae  single-triple saddle weights
   S:theta        one cut  theta P + (1-theta)/3 (L0 + L1 + L2)           (no min at all)
   SD:a:b         same with theta = clip(a + b D_T, 0, 1)
   S3:theta       min over s of  theta P + (1-theta) L_s
r(frame, kind) = max_Y sum_T w_T bound(T, Y) with sum_i c_i tr Y_i = 1 : one SOCP.  v_crit = 1 - 3 r."""
import numpy as np, clarabel
from scipy import sparse
from pg import *
PL = ((0, 1), (0, 2), (1, 2))
def branches(R, T, Vall, need):
    Vs = Vall[list(T)]; out = {}; st = None
    def giv(U): return dict(zip(("01", "02", "12"), rows_for(Vs, U, True)))
    if any(b[0] == "P" for b in need):
        U = polar(R[list(T)].T); out["P"] = rows_for(Vs, U, False)[0]
        for k, v in giv(U).items(): out["P" + k] = v
    if any(b[0] == "L" for b in need):
        for s in range(3):
            U = np.zeros((3, 3), complex); o = [p for p in range(3) if p != s]; U[:, s] = R[T[s]]; U[:, o] = Vs[s]; out["L%d" % s] = giv(U)["%d%d" % tuple(o)]
    if any(b[0] == "M" for b in need):
        # fixed bases containing psi_s: e = normalised P_s^perp psi_x (x = b or c), e' = the other direction of psi_s^perp.
        # M{s}0: b <- e_b, c <- e_b'   M{s}1: b <- e_b', c <- e_b   M{s}2: c <- e_c, b <- e_c'   M{s}3: c <- e_c', b <- e_c      (b, c = positions s+1, s+2 mod 3)
        for s in range(3):
            pb, pc = (s+1) % 3, (s+2) % 3; psi = R[T[s]]
            for k, (x, y) in enumerate(((pb, pc), (pb, pc), (pc, pb), (pc, pb))):
                e = R[T[x]] - psi*np.vdot(psi, R[T[x]]); ne = np.linalg.norm(e)
                if ne < 1e-9: continue
                e = e/ne; e2 = np.cross(psi.conj(), e.conj()); U = np.zeros((3, 3), complex); U[:, s] = psi
                if k % 2 == 0: U[:, x] = e; U[:, y] = e2
                else: U[:, x] = e2; U[:, y] = e
                out["M%d%d" % (s, k)] = rows_for(Vs, U, False)[0]
    if any(b[0] == "A" for b in need):
        for s in range(3):
            i, j, k = T[s], T[(s+1) % 3], T[(s+2) % 3]; cc = Vs[s].conj().T @ np.c_[R[j], R[k]]
            if abs(np.linalg.det(cc)) < 1e-10: continue
            Pq = Vs[s] @ lowdin(cc/np.linalg.norm(cc, axis=0)); U = np.zeros((3, 3), complex); U[:, s] = R[i]; U[:, (s+1) % 3] = Pq[:, 0]; U[:, (s+2) % 3] = Pq[:, 1]
            out["A%d" % s] = rows_for(Vs, U, False)[0]
            for kk, v in giv(U).items(): out["A%d%s" % (s, kk)] = v
    return out
A9 = ["A%d%s" % (s, p) for s in range(3) for p in ("01", "02", "12")]
def geom(R, T):
    """s_a = 1 - |<psi_a|u_a^polar>|^2 (polar leakage), sig_a = sum of the two squared overlaps of ray a inside the triple."""
    X = R[list(T)]; U = polar(X.T); s = np.array([1 - abs(np.vdot(X[a], U[:, a]))**2 for a in range(3)]); G = abs(X.conj() @ X.T)**2; return s, G.sum(1) - 1
_SADDLE = {}
def saddle_weights(R, T):
    """(alpha, beta_0..2): dual weights of the single-triple game max_Y min(P, L0, L1, L2)/mu_T (depends only on the Gram matrix of the triple)."""
    X = R[list(T)]; r, y, info = solve2(np.ones(3), X, "Core-4", want_dual=True)
    if y is None: return np.array([1., 0, 0, 0])
    d = info[0]["dual"]; w = np.maximum(np.array([d[k] for k in range(4)]), 0); return w/w.sum()
def cuts_for(kind, D, R=None, T=None):
    u = lambda names: [{b: 1.} for b in names]
    if kind == "F1": return u(["P"])
    if kind == "F4": return u(["P", "A0", "A1", "A2"])
    if kind == "G1": return u(["P01", "P02", "P12"])
    if kind == "G1+": return u(["P01", "P02", "P12"] + A9)
    if kind == "Core-3": return u(["L0", "L1", "L2"])
    if kind == "Core-4": return u(["P", "L0", "L1", "L2"])
    if kind == "Core-6": return u(["P01", "P02", "P12", "L0", "L1", "L2"])
    if kind == "Core-9": return u(A9)
    if kind == "Lin-13": return u(["P"] + ["M%d%d" % (s, k) for s in range(3) for k in range(4)])
    if kind == "Lin-7n": return u(["P"] + ["M%d%d" % (s, k) for s in range(3) for k in (0, 2)])
    if kind == "Lin-7s": return u(["P"] + ["M%d%d" % (s, k) for s in range(3) for k in (1, 3)])
    if kind == "Lin-15": return u(["A0", "A1", "A2"] + ["M%d%d" % (s, k) for s in range(3) for k in range(4)])
    if kind == "Lin-12": return u(["M%d%d" % (s, k) for s in range(3) for k in range(4)])
    if kind == "Lin-16": return u(["P", "A0", "A1", "A2"] + ["M%d%d" % (s, k) for s in range(3) for k in range(4)])
    if kind == "Core-4+G": return u(["P01", "P02", "P12", "P", "L0", "L1", "L2"])
    p = kind.split(":")
    if p[0] in ("Aa", "Ab", "Ac", "Ad", "Ae", "Af"):
        s, sg = geom(R, T); par = float(p[1]) if len(p) > 1 else 0.
        if p[0] == "Aa": be = par*s
        elif p[0] == "Ab": be = s/(par + s.sum())
        elif p[0] == "Ac": be = par*sg
        elif p[0] == "Ad": be = sg/(par + sg.sum())
        elif p[0] == "Af": be = s/(par + float(p[2])*s.sum())
        else: w = saddle_weights(R, T); return [{"P": w[0], "L0": w[1], "L1": w[2], "L2": w[3]}]
        if be.sum() > 1: be = be/be.sum()
        return [{"P": 1 - be.sum(), "L0": be[0], "L1": be[1], "L2": be[2]}]
    if p[0] in ("S", "SD"):
        th = float(p[1]) if p[0] == "S" else min(1., max(0., float(p[1]) + float(p[2])*D)); return [{"P": th, "L0": (1-th)/3, "L1": (1-th)/3, "L2": (1-th)/3}]
    if p[0] == "S3": th = float(p[1]); return [{"P": th, "L%d" % s: 1-th} for s in range(3)]
    raise ValueError(kind)
def solve2(c, R, kind, support=None, tol=None, want_dual=False):
    """returns (r, y) or (r, y, info) with info[q] = {cut index: dual weight / w_T} and branch values at the optimum."""
    n = len(c); Ts, wt, D = gurvits(c, R); nT = len(Ts); Vall = np.array([perp_basis(r) for r in R]); act = [q for q in range(nT) if wt[q] > 1e-14]
    cuts = {q: cuts_for(kind, D[q], R, Ts[q]) for q in act}; br = {}
    for q in act:
        need = sorted({b for cu in cuts[q] for b in cu}); allb = branches(R, Ts[q], Vall, need); cuts[q] = [cu for cu in cuts[q] if all(b in allb for b in cu)]; br[q] = allb
    aux = {}; N = 4*n + nT
    for q in act:
        for cu in cuts[q]:
            if len(cu) > 1:
                for b in cu:
                    if (q, b) not in aux and br[q][b][1] is not None: aux[(q, b)] = N; N += 1
    ri, ci, vi = [], [], []; b_ = []; cones = []; r0 = 0
    def add(r, cc, v): ri.append(r); ci.append(cc); vi.append(v)
    for i in range(n): add(0, 4*i, -2*c[i])
    b_.append(-1.); r0 = 1; neq = 1
    for q in range(nT):
        if wt[q] <= 1e-14: add(r0, 4*n + q, 1.); b_.append(0.); r0 += 1; neq += 1
    if support is not None:
        for i in range(n):
            if i not in support:
                for m in range(4): add(r0, 4*i + m, 1.); b_.append(0.); r0 += 1; neq += 1
    cones.append(clarabel.ZeroConeT(neq))
    lin_rows = []; soc_rows = []; tag = []
    def addlin(row, q, lin, coef):
        for s in range(3):
            for m in range(4):
                if lin[s, m] != 0: add(row, 4*Ts[q][s] + m, -coef*lin[s, m])
    for q in act:
        for ic, cu in enumerate(cuts[q]):
            if len(cu) == 1 and br[q][next(iter(cu))][1] is not None: soc_rows.append((q, ic, br[q][next(iter(cu))], 4*n + q))
            else: lin_rows.append((q, ic, cu))
    for (q, b), col in aux.items(): soc_rows.append((q, None, br[q][b], col))
    lin_pos = {}
    for q, ic, cu in lin_rows:                                   # s = sum coef (lin_b.y or t_b) - z >= 0
        for b, co in cu.items():
            if (q, b) in aux: add(r0, aux[(q, b)], -co)
            else: addlin(r0, q, br[q][b][0], co)
        add(r0, 4*n + q, 1.); b_.append(0.); lin_pos[(q, ic)] = r0; r0 += 1
    if lin_rows: cones.append(clarabel.NonnegativeConeT(len(lin_rows)))
    for i in range(n):
        for m in range(4): add(r0 + m, 4*i + m, -1.)
        b_ += [0.]*4; r0 += 4; cones.append(clarabel.SecondOrderConeT(4))
    for q, ic, (lin, M), col in soc_rows:                         # s = (lin.y - t ; M y) in SOC
        addlin(r0, q, lin, 1.)
        for s in range(3):
            for m in range(4):
                for k in range(3):
                    if M[k, s, m] != 0: add(r0 + 1 + k, 4*Ts[q][s] + m, -M[k, s, m])
        add(r0, col, 1.); b_ += [0.]*4
        if ic is not None: lin_pos[(q, ic)] = r0
        r0 += 4; cones.append(clarabel.SecondOrderConeT(4))
    A = sparse.csc_matrix((vi, (ri, ci)), shape=(r0, N)); qv = np.zeros(N); qv[4*n:4*n + nT] = -np.asarray(wt)
    st = clarabel.DefaultSettings(); st.verbose = False
    if tol: st.tol_gap_abs = st.tol_gap_rel = st.tol_feas = tol
    sol = clarabel.DefaultSolver(sparse.csc_matrix((N, N)), qv, A, np.array(b_), cones, st).solve()
    if str(sol.status) not in ("Solved", "AlmostSolved"): return (np.nan, None, None) if want_dual else (np.nan, None)
    x = np.array(sol.x); y = x[:4*n].reshape(n, 4); r = float(wt @ x[4*n:4*n + nT])
    if not want_dual: return r, y
    z = np.array(sol.z); info = {}
    for q in act:
        vals = {b: bval(br[q][b], y[list(Ts[q])]) for b in br[q]}
        info[q] = dict(T=Ts[q], D=D[q], w=wt[q], dual={ic: z[lin_pos[(q, ic)]]/wt[q] for ic in range(len(cuts[q]))}, cuts=cuts[q], vals=vals, bound=min(sum(co*vals[b] for b, co in cu.items()) for cu in cuts[q]))
    return r, y, info
def bval(row, yT):
    lin, M = row; v = float(np.sum(lin*yT))
    return v if M is None else v - float(np.linalg.norm(np.einsum("ksm,sm->k", M, yT)))
def rv(c, R, kind, **kw): return solve2(c, R, kind, **kw)[0]
