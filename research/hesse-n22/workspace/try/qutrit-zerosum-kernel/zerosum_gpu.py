#!/usr/bin/env python3
"""Zero-sum kernel (Cohn-Elkies style) search for the Parseval-Gurvits inequality.  Floating point throughout; nothing here is a proof.
Dependencies: torch, numpy, scipy.  float64 / complex128.  Uses cuda when available, else cpu.

TARGET.  For every Parseval frame sum_i c_i P_i = I_3 and Y_i >= 0, Y_i P_i = 0 (mu_i = tr Y_i):
        sum over ORDERED (i, j, k), diagonals included, of  c_i c_j c_k  M(i, j, k; Y)  <=  0,
        M = D_ijk ( UB(i, j, k; Y) - (1/12)(mu_i + mu_j + mu_k) ),   UB = Core-4 or G1+   (M = 0 on diagonals since D = 0).
ZERO-SUM TERMS.  Phi_l(1, 2, 3; Y) with  sum_{ordered i,j,k} c_i c_j c_k Phi_l = 0  on every Parseval frame (any n).  All are of the form
        Sym[ f(a, b; Y_a, Y_b) * tr( F(a, b; Y_a, Y_b) (P_c - I/3) ) ]      (the index c is summed out with sum_c c_c (P_c - I/3) = 0),
        Sym = average over the 6 role assignments (a, b, c) of (1, 2, 3).
PD TERMS. Theta_m(1, 2, 3; Y) with  sum_{ordered} c c c Theta_m >= 0  on every frame: (non-negative function of one ray) x (CP^2 zonal
          positive-definite kernel of the other two), or a positive-definite kernel of two rays that is of degree 1 in Y.  Coefficients beta_m >= 0.
KERNEL.   K = M + sum_l alpha_l Phi_l + sum_m beta_m Theta_m.  If K <= 0 for EVERY triple of rays and EVERY Y (rays may coincide), the target follows.
LOOP.     LP (HiGHS) for alpha on a pool of points  ->  adversarial oracle (stratified sampling, Adam ascent, diagonal checks)  ->  add violators.

Modes:  --verify   zero-sum identities on frames + torch/numpy agreement         --gate    LP on the initial pool only
        (default)  cutting-plane loop;  a JSON checkpoint is written after every round."""
import argparse, json, math, time, itertools, sys
import numpy as np
import torch
from scipy.optimize import linprog
TAU = 1/12
DEG = 1e-6          # triples with D <= DEG: the polar basis is ill-conditioned; UB is replaced by min(L_a) >= UB there (conservative)
PERMS = list(itertools.permutations(range(3)))
USER = ["tr(Y_a P_b) - mu_a/3", "Re tr(Y_a P_b P_c) - mu_a/9", "(1-x_ab)(tr(Y_a P_c) - mu_a/3)", "x_ab (tr(Y_a P_c) - mu_a/3)", "E (mu_a + mu_b)", "(D - 2/9) mu_a",
        "E tr(Y_a P_b)", "(Re tr(P_a P_b P_c) - x_ab/3) mu_a", "E lmax(Y_a)"]                      # E := D - (1 - x_ab)/3
# systematic family:  x_ab^k * scalar(a, b; Y) * <Op0(a, b), P_c - I/3>   and   x_ab^k * <Op1(a, b; Y), P_c - I/3>,   k = 0..XDEG (--xdeg, default 2)
SCAL = ["mu_a", "mu_b", "tr(Y_a P_b)", "tr(Y_b P_a)", "lmax(Y_a)", "lmax(Y_b)", "|Y_a psi_b|", "|Y_b psi_a|"]
OP0 = [("P_a", range(8)), ("{P_a,P_b}", (0, 2, 4, 6)), ("i[P_a,P_b]", (2, 6))]       # i[P_a,P_b] with mu_a or lmax(Y_a) symmetrises to 0
OP1 = ["Y_a", "{Y_a,P_b}", "i[Y_a,P_b]", "P_a P_b Y_a + h.c.", "i(P_a P_b Y_a - h.c.)"]
XDEG = int(sys.argv[sys.argv.index("--xdeg") + 1]) if "--xdeg" in sys.argv else 2          # highest power of x_ab in the systematic family
NAMES = ["%d  %s" % (k + 1, u) for k, u in enumerate(USER)]
for k in range(XDEG + 1):
    for op, idx in OP0: NAMES += ["%d  x_ab^%d %s <%s, P_c - I/3>" % (len(NAMES) + 1 + j, k, SCAL[i], op) for j, i in enumerate(idx)]
    NAMES += ["%d  x_ab^%d <%s, P_c - I/3>" % (len(NAMES) + 1 + j, k, op) for j, op in enumerate(OP1)]
NZ = len(NAMES)                                                                              # zero-sum columns (alpha free)
# ---- positive-definite (Delsarte) terms: columns with coefficient beta >= 0.  Z_m = CP^2 zonal polynomial P_m^(1,0)(2x - 1)/(m + 1), Z_m(1) = 1.
#      sum_{i,j} c_i c_j w_i w_j Z_m(x_ij) >= 0 for ANY weights (Z_m is a positive-definite kernel on rays), hence each term below has
#      sum over ordered (i,j,k) of c_i c_j c_k Theta >= 0 on every frame, and  K = M + alpha.Phi + beta.Theta <= 0 pointwise  still proves the target.
PDEG = int(sys.argv[sys.argv.index("--psd") + 1]) if "--psd" in sys.argv else 6             # highest zonal degree; 0 switches the PSD terms off
def zonal_coeffs(m):
    """coefficients (low to high) of sum_s C(m+1, m-s) C(m, s) (x-1)^s x^(m-s) / (m+1), exact integers before the division."""
    co = [0]*(m + 1)
    for sdeg in range(m + 1):
        f = math.comb(m + 1, m - sdeg)*math.comb(m, sdeg)
        for j in range(sdeg + 1): co[m - sdeg + j] += f*math.comb(sdeg, j)*(-1)**(sdeg - j)
    return [c/(m + 1) for c in co]
ZC = [zonal_coeffs(m) for m in range(PDEG + 1)] if PDEG > 0 else []
THIRD = ["mu_c", "lmax(Y_c)", "lmin(Y_c)"]; PAIRW = ["sqrt(mu_a mu_b)", "tr(sqrt(Y_a) sqrt(Y_b))", "sqrt(lmax(Y_a) lmax(Y_b))"]
PNAMES = ["%s Z_%d(x_ab)" % (w, m) for m in range(2, PDEG + 1) for w in THIRD] + ["%s Z_%d(x_ab)" % (w, m) for m in range(0, PDEG + 1) for w in PAIRW]
NAMES += ["%d  [beta >= 0] %s" % (NZ + 1 + k, nm) for k, nm in enumerate(PNAMES)]
NPSD = len(PNAMES); NPHI = NZ + NPSD
def zval(co, x):
    out = co[-1] + 0*x
    for c in reversed(co[:-1]): out = out*x + c
    return out
# ----------------------------------------------------------------------------------------------------------------- torch evaluator
def herm(A): return A.conj().transpose(-1, -2)
def plane(Pi, Yp, Yq, eps):
    """min over orthonormal pairs (u, v) spanning the rank-2 projector Pi of <u|Yp|u> + <v|Yq|v> = tr(Pi(Yp+Yq))/2 - spread(Pi(Yp-Yq)Pi)/2."""
    S = torch.einsum("nij,nji->n", Pi, Yp + Yq).real; M = Pi @ (Yp - Yq) @ Pi; t = torch.einsum("nii->n", M).real
    M0 = M - 0.5*t[:, None, None]*Pi; t2 = (M0.real**2 + M0.imag**2).sum((-1, -2))          # spread^2 = 2 tr(M0^2), M0 = traceless part on the plane (no cancellation)
    return 0.5*S - 0.5*torch.sqrt(2*t2 + eps)
def features(psi, Y, mode="core4", eps=0.0):
    """psi [N,3,3] complex (psi[n,a] = unit ray a), Y [N,3,3,3] Hermitian PSD with Y[n,a] psi[n,a] = 0.
    Returns main [N] (= D (UB - tau mu_T)), Phi [N, NPHI], muT [N], D [N].   eps > 0 smooths the square roots (for gradients only)."""
    N = psi.shape[0]; dt = psi.dtype; I3 = torch.eye(3, dtype=dt, device=psi.device)
    ov = torch.einsum("npi,nqi->npq", psi.conj(), psi)                       # ov[p,q] = <p|q>
    x = (ov.real**2 + ov.imag**2); P = torch.einsum("nai,naj->naij", psi, psi.conj())
    t3 = (ov[:, 0, 1]*ov[:, 1, 2]*ov[:, 2, 0]).real; D = 1 - x[:, 0, 1] - x[:, 0, 2] - x[:, 1, 2] + 2*t3
    mu = torch.einsum("naii->na", Y).real; ym = torch.einsum("npi,naij,nqj->napq", psi.conj(), Y, psi)       # ym[a,p,q] = <p|Y_a|q>
    yp = torch.einsum("napp->nap", ym).real                                                                   # yp[a,b] = tr(Y_a P_b)
    Y0 = Y - 0.5*mu[..., None, None]*(I3 - P); lam = 0.5*(mu + torch.sqrt(2*(Y0.real**2 + Y0.imag**2).sum((-1, -2)) + eps))   # lmax of a rank <= 2 matrix on psi_a^perp
    nrm = torch.sqrt(torch.einsum("naij,nbj->nabi", Y, psi).abs().pow(2).sum(-1) + eps)                  # nrm[a,b] = |Y_a psi_b|
    if NPSD:      # sqrt(Y) = (Y + s K)/sqrt(mu + 2 s), s = sqrt(lmax lmin)  (2x2 formula on psi^perp);  tq[a,b] = tr(sqrt(Y_a) sqrt(Y_b))
        lmin = torch.clamp(mu - lam, min=0); sd = torch.sqrt(lam*lmin + eps); rt = torch.sqrt(torch.clamp(mu + 2*sd, min=1e-300)); rmu = torch.sqrt(mu + eps); rla = torch.sqrt(lam + eps)
        yy = torch.einsum("naij,nbji->nab", Y, Y).real; ykb = mu[:, :, None] - yp                                  # tr(Y_a K_b)
        tq = (yy + sd[:, None, :]*ykb + sd[:, :, None]*ykb.transpose(1, 2) + sd[:, :, None]*sd[:, None, :]*(1 + x))/(rt[:, :, None]*rt[:, None, :])
    tc = ov[:, 0, 1]*ov[:, 1, 2]*ov[:, 2, 0]; third = 1/3; Phi = torch.zeros(N, NPHI, dtype=mu.dtype, device=psi.device)
    for a, b, c in PERMS:
        xab = x[:, a, b]; E = D - (1 - xab)*third; sgn = 1.0 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1.0
        gPa = x[:, a, c] - third; gS = 2*t3 - 2*third*xab; gA = -2*sgn*tc.imag                             # <P_a>, <{P_a,P_b}>, <i[P_a,P_b]> against P_c - I/3
        yab = (ym[:, a, c, b]*ov[:, b, c]); ppy = ov[:, c, a]*ov[:, a, b]*ym[:, a, b, c]
        terms = [yp[:, a, b] - mu[:, a]*third, yab.real - mu[:, a]/9, (1 - xab)*(yp[:, a, c] - mu[:, a]*third), xab*(yp[:, a, c] - mu[:, a]*third), E*(mu[:, a] + mu[:, b]),
                 (D - 2/9)*mu[:, a], E*yp[:, a, b], (t3 - xab*third)*mu[:, a], E*lam[:, a]]
        sc = [mu[:, a], mu[:, b], yp[:, a, b], yp[:, b, a], lam[:, a], lam[:, b], nrm[:, a, b], nrm[:, b, a]]
        o1 = [yp[:, a, c] - mu[:, a]*third, 2*yab.real - 2*third*yp[:, a, b], -2*yab.imag, 2*ppy.real, -2*ppy.imag]
        xp = torch.ones_like(xab)
        for k in range(XDEG + 1):
            terms += [xp*sc[i]*gPa for i in range(8)] + [xp*sc[i]*gS for i in (0, 2, 4, 6)] + [xp*sc[i]*gA for i in (2, 6)] + [xp*o for o in o1]; xp = xp*xab
        if NPSD:
            c_ = c; zs = [zval(co, xab) for co in ZC]
            for m in range(2, PDEG + 1): terms += [mu[:, c_]*zs[m], lam[:, c_]*zs[m], lmin[:, c_]*zs[m]]
            for m in range(0, PDEG + 1): terms += [rmu[:, a]*rmu[:, b]*zs[m], tq[:, a, b]*zs[m], rla[:, a]*rla[:, b]*zs[m]]
        Phi = Phi + torch.stack(terms, 1)/6
    # ---- main term.  The polar basis exists only for D > 0; degenerate triples are replaced by an orthonormal one before the polar step (D multiplies it).
    ok = D > DEG; ps = torch.where(ok[:, None, None], psi, I3.expand(N, 3, 3)); Ks = I3 - torch.einsum("nai,naj->naij", ps, ps.conj())
    G = torch.einsum("npi,nqi->npq", ps.conj(), ps); lg = torch.clamp(torch.linalg.eigvalsh(G), min=1e-300); s = torch.sqrt(lg)
    e1 = s.sum(1); e2 = s[:, 0]*s[:, 1] + s[:, 0]*s[:, 2] + s[:, 1]*s[:, 2]; e3 = s[:, 0]*s[:, 1]*s[:, 2]
    Gi = torch.linalg.solve(e1[:, None, None]*G + e3[:, None, None]*I3, G + e2[:, None, None]*I3)        # G^{-1/2} = (e1 G + e3)^{-1}(G + e2)
    U = torch.einsum("nbi,nba->nai", ps, Gi)                                                              # U[n,a] = polar vector labelled a
    Q = torch.einsum("nai,naj->naij", U, U.conj()); lossU = torch.einsum("naij,naji->na", Q, Y).real
    Ps = torch.einsum("nai,naj->naij", ps, ps.conj()); cand = []
    oth = {0: (1, 2), 1: (0, 2), 2: (0, 1)}
    Kt = I3 - P; Ls = [plane(Kt[:, a], Y[:, oth[a][0]], Y[:, oth[a][1]], eps) for a in range(3)]            # true rays (not the safe copy)
    if mode == "core4": cand = [lossU.sum(1)] + Ls
    else:
        for p, q in ((0, 1), (0, 2), (1, 2)): o = 3 - p - q; cand.append(lossU[:, o] + plane(Q[:, p] + Q[:, q], Y[:, p], Y[:, q], eps))
        xs = (torch.einsum("npi,nqi->npq", ps.conj(), ps).abs()**2)
        for a in range(3):
            b, c = oth[a]; Eb = Ks[:, a] @ Ps[:, b] @ Ks[:, a]/(1 - xs[:, a, b])[:, None, None]; Ec = Ks[:, a] @ Ps[:, c] @ Ks[:, a]/(1 - xs[:, a, c])[:, None, None]
            A = Eb - Ec; rho = torch.sqrt(torch.clamp(torch.einsum("nij,nji->n", A, A).real/2, min=1e-300)); Qb = 0.5*(Ks[:, a] + A/rho[:, None, None]); Qc = Ks[:, a] - Qb
            cand += [Ls[a], torch.einsum("nij,nji->n", Qc, Y[:, c]).real + plane(Ps[:, a] + Qb, Y[:, a], Y[:, b], eps),
                     torch.einsum("nij,nji->n", Qb, Y[:, b]).real + plane(Ps[:, a] + Qc, Y[:, a], Y[:, c], eps)]
    # for D <= DEG only the basis-free L branches are used (they need no polar basis).  min L >= UB, so this kernel dominates the true one.
    ub = torch.where(ok, torch.stack(cand, 1).min(1).values, torch.stack(Ls, 1).min(1).values)
    muT = mu.sum(1); return D*(ub - TAU*muT), Phi, muT, D
# ----------------------------------------------------------------------------------------------------------------- numpy reference (independent)
def features_np(psi, Y, mode="core4"):
    """one point: psi (3,3), Y (3,3,3).  Independent of the torch code: explicit bases, SVD polar, eigen-decompositions."""
    P = [np.outer(psi[a], psi[a].conj()) for a in range(3)]; I = np.eye(3); K = [I - p for p in P]; mu = [np.trace(Y[a]).real for a in range(3)]
    x = lambda a, b: np.trace(P[a] @ P[b]).real; D = abs(np.linalg.det(psi.T))**2; lam = [np.linalg.eigvalsh(Y[a])[-1] for a in range(3)]
    t3 = np.trace(P[0] @ P[1] @ P[2]).real; Phi = np.zeros(NPHI); con = lambda F, c: np.trace(F @ (P[c] - I/3)).real
    for a, b, c in PERMS:
        E = D - (1 - x(a, b))/3; ypab = np.trace(Y[a] @ P[b]).real; ypba = np.trace(Y[b] @ P[a]).real; ypac = np.trace(Y[a] @ P[c]).real
        t = [ypab - mu[a]/3, np.trace(Y[a] @ P[b] @ P[c]).real - mu[a]/9, (1 - x(a, b))*(ypac - mu[a]/3), x(a, b)*(ypac - mu[a]/3), E*(mu[a] + mu[b]),
             (D - 2/9)*mu[a], E*ypab, (t3 - x(a, b)/3)*mu[a], E*lam[a]]
        sc = [mu[a], mu[b], ypab, ypba, lam[a], lam[b], np.linalg.norm(Y[a] @ psi[b]), np.linalg.norm(Y[b] @ psi[a])]
        ops0 = [P[a], P[a] @ P[b] + P[b] @ P[a], 1j*(P[a] @ P[b] - P[b] @ P[a])]; PPY = P[a] @ P[b] @ Y[a]
        ops1 = [Y[a], Y[a] @ P[b] + P[b] @ Y[a], 1j*(Y[a] @ P[b] - P[b] @ Y[a]), PPY + PPY.conj().T, 1j*(PPY - PPY.conj().T)]
        for k in range(XDEG + 1):
            xk = x(a, b)**k; t += [xk*sc[i]*con(ops0[0], c) for i in range(8)] + [xk*sc[i]*con(ops0[1], c) for i in (0, 2, 4, 6)] + [xk*sc[i]*con(ops0[2], c) for i in (2, 6)]
            t += [xk*con(o, c) for o in ops1]
        if NPSD:
            from scipy.special import eval_jacobi
            Zm = [eval_jacobi(m, 1, 0, 2*x(a, b) - 1)/(m + 1) for m in range(PDEG + 1)]; lmn = [max(mu[q] - lam[q], 0.) for q in range(3)]
            def msq(A): w, V = np.linalg.eigh(A); return (V*np.sqrt(np.clip(w, 0, None))) @ V.conj().T
            tqab = np.trace(msq(Y[a]) @ msq(Y[b])).real
            for m in range(2, PDEG + 1): t += [mu[c]*Zm[m], lam[c]*Zm[m], lmn[c]*Zm[m]]
            for m in range(0, PDEG + 1): t += [np.sqrt(mu[a]*mu[b])*Zm[m], tqab*Zm[m], np.sqrt(lam[a]*lam[b])*Zm[m]]
        Phi += np.array(t)/6
    def loss(U): return sum((U[:, a].conj() @ Y[a] @ U[:, a]).real for a in range(3))
    def givens(U, p, q):
        W = U[:, [p, q]]; w, V = np.linalg.eigh(W.conj().T @ (Y[p] - Y[q]) @ W); U2 = U.copy(); U2[:, p] = W @ V[:, 0]; U2[:, q] = W @ V[:, 1]; return loss(U2)
    def perp(v): q, _ = np.linalg.qr(np.c_[v, np.eye(3)]); return q[:, 1:]
    if D <= DEG: ub = min(givens(np.c_[psi[a], perp(psi[a])][:, np.argsort([a] + [p for p in range(3) if p != a])], *[p for p in range(3) if p != a]) for a in range(3))
    else:
        u, _, vh = np.linalg.svd(psi.T); U0 = u @ vh; vals = []
        def anchored(a):
            b, c = [p for p in range(3) if p != a]; V = perp(psi[a]); cc = V.conj().T @ np.c_[psi[b], psi[c]]; cc = cc/np.linalg.norm(cc, axis=0)
            w, E = np.linalg.eigh(cc.conj().T @ cc); Lw = V @ cc @ (E*w**-.5) @ E.conj().T; U = np.zeros((3, 3), complex); U[:, a] = psi[a]; U[:, b] = Lw[:, 0]; U[:, c] = Lw[:, 1]; return U
        if mode == "core4": vals = [loss(U0)] + [givens(anchored(a), *[p for p in range(3) if p != a]) for a in range(3)]
        else: vals = [givens(U, p, q) for U in [U0] + [anchored(a) for a in range(3)] for p, q in ((0, 1), (0, 2), (1, 2))]
        ub = min(vals)
    return D*(ub - TAU*sum(mu)), Phi, sum(mu), D
# ----------------------------------------------------------------------------------------------------------------- sampling
def unit(v): return v/torch.linalg.norm(v, dim=-1, keepdim=True)
def crandn(g, *shape, dev): return torch.complex(torch.randn(*shape, generator=g, device=dev, dtype=torch.float64), torch.randn(*shape, generator=g, device=dev, dtype=torch.float64))
def hesse_rays(dev):
    w = np.exp(2j*np.pi/3); f = np.array([0, 1, -1])/np.sqrt(2); X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, w, w*w])
    return torch.tensor(np.array([np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)]), dtype=torch.complex128, device=dev)
def tet_rays(dev):
    w = np.exp(2j*np.pi/3); r = [[1, 0, 0]] + [[1/np.sqrt(3), np.sqrt(2/3)*w**k, 0] for k in range(3)] + [[0, 0, 1]]; return torch.tensor(np.array(r), dtype=torch.complex128, device=dev)
def trine_rays(dev): return torch.tensor(np.array([[1, 0, 0], [-.5, 3**.5/2, 0], [-.5, -3**.5/2, 0], [0, 0, 1]]), dtype=torch.complex128, device=dev)
STRATA = ["random", "hesse", "flag", "collinear", "ortho", "coplanar", "pairdiag", "triplediag"]
def sample_rays(kind, N, g, dev):
    z = crandn(g, N, 3, 3, dev=dev); lu = lambda lo, hi: torch.exp(torch.rand(N, 1, 1, generator=g, device=dev, dtype=torch.float64)*(math.log(hi) - math.log(lo)) + math.log(lo))
    if kind == "random": return unit(z)
    if kind == "hesse":
        H = hesse_rays(dev); idx = torch.stack([torch.randperm(9, generator=g, device=dev)[:3] for _ in range(min(N, 512))]); idx = idx[torch.randint(0, idx.shape[0], (N,), generator=g, device=dev)]
        return unit(H[idx] + lu(1e-4, 0.3)*z*(torch.rand(N, 1, 1, generator=g, device=dev) < 0.7))
    if kind == "flag":
        t = torch.sqrt(torch.rand(N, generator=g, device=dev, dtype=torch.float64)*0.7 + 0.02); ps = torch.zeros(N, 3, 3, dtype=torch.complex128, device=dev)
        ps[:, 0, 0] = 1; ps[:, 1, 0] = t; ps[:, 1, 1] = torch.sqrt(1 - t*t); ps[:, 2, 2] = 1
        return unit(ps + lu(1e-4, 0.2)*z*(torch.rand(N, 1, 1, generator=g, device=dev) < 0.6))
    if kind == "collinear":
        ps = unit(z); ps[:, 1] = unit(ps[:, 0] + lu(1e-4, 0.4)[:, 0]*z[:, 1]); m = torch.rand(N, generator=g, device=dev) < 0.4; ps[m, 2] = unit(ps[m, 0] + lu(1e-4, 0.4)[m, 0]*z[m, 2]); return ps
    if kind == "ortho": return unit(torch.eye(3, dtype=torch.complex128, device=dev).expand(N, 3, 3) + lu(1e-3, 0.5)*z)
    if kind == "coplanar":
        ps = unit(z); co = crandn(g, N, 2, dev=dev); ps[:, 2] = unit(co[:, :1]*ps[:, 0] + co[:, 1:]*ps[:, 1] + lu(1e-4, 0.2)[:, 0]*z[:, 2]); return ps
    ps = unit(z); ps[:, 1] = ps[:, 0]
    if kind == "triplediag": ps[:, 2] = ps[:, 0]
    return ps
def sample_Y(psi, g, tie=0):
    """random Y_a >= 0 on psi_a^perp: isotropic / rank one / generic / aligned with another ray's projection; random relative sizes, some zero.
    tie = 1: Y_2 = Y_1 (requires psi_2 = psi_1), tie = 2: all equal."""
    N = psi.shape[0]; dev = psi.device; I3 = torch.eye(3, dtype=torch.complex128, device=dev); K = I3 - torch.einsum("nai,naj->naij", psi, psi.conj())
    B = crandn(g, N, 3, 3, 2, dev=dev); kind = torch.randint(0, 4, (N, 3), generator=g, device=dev)
    B[..., 1] = B[..., 1]*(kind != 1)[..., None]                                    # rank one
    al = psi[:, [1, 2, 0]]; B[..., 0] = torch.where((kind == 3)[..., None], al, B[..., 0]); B[..., 1] = B[..., 1]*(kind != 3)[..., None]
    Y = K @ (B @ herm(B)) @ K; Y = torch.where((kind == 0)[..., None, None], K, Y)
    trY = torch.einsum("naii->na", Y).real; Y = torch.where((trY < 1e-4)[..., None, None], K, Y)       # e.g. aligned with a coincident ray: use K instead
    Y = Y/torch.einsum("naii->na", Y).real[..., None, None]
    wts = torch.rand(N, 3, generator=g, device=dev, dtype=torch.float64)**2*(torch.rand(N, 3, generator=g, device=dev) < 0.8); wts[:, 0] += 1e-3
    Y = Y*wts[..., None, None]
    if tie >= 1: Y[:, 1] = Y[:, 0]
    if tie == 2: Y[:, 2] = Y[:, 0]
    return Y/torch.einsum("naii->n", Y).real[:, None, None, None]
def kval(psi, Y, alpha, mode, eps=0.0):
    main, Phi, muT, D = features(psi, Y, mode, eps); return (main + Phi @ alpha)/muT, main/muT, Phi/muT[:, None]
# ----------------------------------------------------------------------------------------------------------------- Adam ascent
def ascend(psi0, Y0, alpha, mode, steps, tie, lr=0.02):
    """maximise K_alpha/mu_T from the given starts.  tie = 0 free, 1 keeps psi_2 = psi_1, 2 keeps all rays equal (Y's stay independent)."""
    w, V = torch.linalg.eigh(Y0); B0 = V[..., 1:]*torch.sqrt(torch.clamp(w[..., 1:], min=0))[..., None, :]
    pr = torch.view_as_real(psi0.clone()).requires_grad_(True); br = torch.view_as_real(B0.clone() + 1e-3).requires_grad_(True); opt = torch.optim.Adam([pr, br], lr=lr)
    I3 = torch.eye(3, dtype=psi0.dtype, device=psi0.device)
    def build():
        ps = unit(torch.view_as_complex(pr))
        if tie >= 1: ps = torch.stack([ps[:, 0], ps[:, 0], ps[:, 0] if tie == 2 else ps[:, 2]], 1)
        B = torch.view_as_complex(br); K = I3 - torch.einsum("nai,naj->naij", ps, ps.conj()); Y = K @ (B @ herm(B)) @ K
        return ps, Y/torch.clamp(torch.einsum("naii->n", Y).real, min=1e-300)[:, None, None, None]
    best = torch.full((psi0.shape[0],), -1e9, dtype=torch.float64, device=psi0.device); bp = psi0.clone(); bY = Y0.clone()
    for it in range(steps + 1):
        ps, Y = build()
        if it % 10 == 0 or it == steps:
            with torch.no_grad():
                v = kval(ps, Y, alpha, mode)[0]; v = torch.nan_to_num(v, nan=-1e9); up = v > best; best = torch.where(up, v, best); bp[up] = ps.detach()[up]; bY[up] = Y.detach()[up]
        if it == steps: break
        obj = kval(ps, Y, alpha, mode, eps=1e-18)[0]; obj = torch.nan_to_num(obj, nan=0.0); opt.zero_grad(); (-obj.sum()).backward()
        for p in (pr, br): p.grad.nan_to_num_(0.0)
        opt.step()
    return best, bp, bY
# ----------------------------------------------------------------------------------------------------------------- frames, named points, checks
def parseval(G):
    w, V = np.linalg.eigh(G.conj().T @ G); F = G @ (V*w**-.5) @ V.conj().T; c = np.linalg.norm(F, axis=1)**2; return c, F/np.sqrt(c)[:, None]
def named_frames(dev):
    return [("Hesse", np.full(9, 1/3), hesse_rays(dev).cpu().numpy()), ("flagged tetrahedron", np.array([.5, .5, .5, .5, 1.]), tet_rays(dev).cpu().numpy()),
            ("flagged trine", np.array([2/3, 2/3, 2/3, 1.]), trine_rays(dev).cpu().numpy())]
def verify(dev, mode):
    rng = np.random.default_rng(0); g = torch.Generator(device=dev).manual_seed(0); frames = named_frames(dev); psdmin = 0.; zmin = 0.
    c1, R1 = parseval(rng.normal(size=(5, 3)) + 1j*rng.normal(size=(5, 3))); frames.append(("split ray (P_1 = P_2), n = 6", np.r_[c1[0]*0.3, c1[0]*0.7, c1[1:]], np.vstack([R1[:1], R1[:1], R1[1:]])))
    for n in (4, 5, 7, 9): frames.append(("random n = %d" % n, *parseval(rng.normal(size=(n, 3)) + 1j*rng.normal(size=(n, 3)))))
    print("zero-sum check: | sum over ALL ordered (i,j,k) of c_i c_j c_k Phi_l | / max(sum |.|, 1e-3), random Y on every ray (and Parseval defect)"); worst = np.zeros(NPHI)
    for name, c, R in frames:
        n = len(c); psi_all = torch.tensor(R, dtype=torch.complex128, device=dev); Yall = sample_Y(psi_all[:, None, :].expand(n, 3, 3).contiguous(), g)[:, 0]*torch.rand(n, 1, 1, generator=g, device=dev, dtype=torch.float64)
        idx = torch.tensor(list(itertools.product(range(n), repeat=3)), device=dev); cc = torch.tensor(c, device=dev, dtype=torch.float64); wt = cc[idx[:, 0]]*cc[idx[:, 1]]*cc[idx[:, 2]]
        main, Phi, muT, D = features(psi_all[idx], Yall[idx], mode); sm = (wt[:, None]*Phi).sum(0); den = torch.clamp((wt[:, None]*Phi.abs()).sum(0), min=1e-3)
        rel = (sm.abs()/den).cpu().numpy(); rel[NZ:] = 0; worst = np.maximum(worst, rel); neg = (sm/den).cpu().numpy()[NZ:]; psdmin = min(psdmin, neg.min()) if NPSD else 0.
        xx = (psi_all.conj() @ psi_all.T).abs()**2; zsum = [float((cc[:, None]*cc[None, :]*zval(co, xx)).sum()) for co in ZC]; zmin = min([zmin] + zsum[1:])
        print("      sum_ij c_i c_j Z_m(x_ij), m = 0..%d: %s" % (PDEG, " ".join("%+.2e" % v for v in zsum)))
        defect = np.linalg.norm(sum(ci*np.outer(r, r.conj()) for ci, r in zip(c, R)) - np.eye(3))
        print("   %-22s n = %d | Parseval defect %.1e | max_l relative zero-sum residual %.1e | sum c c c M / (6 sum c mu) = %+.6f  (target <= 0)" % (name, n, defect, rel.max(), float((wt*main).sum()/(6*(cc*torch.einsum('nii->n', Yall).real).sum()))))
    for l in range(NZ): print("      Phi_%-52s worst residual %.1e" % (NAMES[l], worst[l]))
    print("PSD terms: %d columns; smallest normalised frame sum of a Theta column %+.1e; smallest sum_ij c c Z_m (m >= 1) %+.1e  (both must be >= -1e-13)" % (NPSD, psdmin, zmin))
    # torch / numpy agreement
    dmax = np.zeros(2); dsq = 0.
    for md in ("core4", "g1plus"):
        tot = 0.
        for kind in STRATA:
            ps = sample_rays(kind, 40, g, dev); Y = sample_Y(ps, g); m, Ph, mt, D = features(ps, Y, md)
            for q in range(40):
                mn, Pn, mtn, Dn = features_np(ps[q].cpu().numpy(), Y[q].cpu().numpy(), md); tot = max(tot, abs(mn - m[q].item()), abs(Dn - D[q].item())); df = np.abs(Pn - Ph[q].cpu().numpy())
                sqc = np.array(["tr(sqrt" in nm for nm in NAMES]); dmax[1] = max(dmax[1], df[~sqc].max()); dsq = max(dsq, df[sqc].max() if sqc.any() else 0.)
        print("torch vs numpy, mode %-6s: max |main_torch - main_numpy| over %d points (all strata) = %.2e" % (md, 40*len(STRATA), tot)); dmax[0] = max(dmax[0], tot)
    print("torch vs numpy: max |Phi_torch - Phi_numpy| = %.2e over all columns except tr(sqrt(Y_a) sqrt(Y_b)); those columns: %.2e (the matrix square root is not Lipschitz at rank-deficient Y)" % (dmax[1], dsq))
    return float(worst.max()), float(dmax.max())
def diagonal_table(dev, g):
    print("diagonal behaviour of each Phi_l (values divided by mu_T; range over 20000 random points)")
    for kind, tie, lab in (("pairdiag", 1, "P1 = P2, Y1 = Y2"), ("pairdiag", 0, "P1 = P2, Y free"), ("triplediag", 2, "P1 = P2 = P3, Y equal"), ("triplediag", 0, "P1 = P2 = P3, Y free")):
        ps = sample_rays(kind, 20000, g, dev); Y = sample_Y(ps, g, tie); main, Phi, muT, D = features(ps, Y); Ph = (Phi/muT[:, None]).cpu().numpy()
        print("   %-24s |main| max %.1e | " % (lab, float(main.abs().max())) + " ".join("%d:[%+.3f,%+.3f]" % (l + 1, Ph[:, l].min(), Ph[:, l].max()) for l in range(NPHI)))
def initial_pool(dev, g, mode, ndiverse=200):
    """named frames (all triples, several Y each), diverse triples, pair- and triple-diagonal points.  Returns rows (main/muT, Phi/muT), labels, points."""
    P, Yl, lab = [], [], []
    for name, c, R in named_frames(dev):
        R = torch.tensor(R, dtype=torch.complex128, device=dev); tr = torch.tensor(list(itertools.combinations(range(len(c)), 3)), device=dev)
        for rep in range(6): ps = R[tr]; P.append(ps); Yl.append(sample_Y(ps, g)); lab += [name]*len(tr)
        I3 = torch.eye(3, dtype=torch.complex128, device=dev); K = I3 - torch.einsum("nai,naj->naij", R[tr], R[tr].conj()); P.append(R[tr]); Yl.append(K/6); lab += [name + " (isotropic Y)"]*len(tr)
    for kind in STRATA[:6]:
        n = ndiverse//6 + 1
        for rep in range(4): ps = sample_rays(kind, n, g, dev); P.append(ps); Yl.append(sample_Y(ps, g)); lab += [kind]*n
    for kind, tie in (("pairdiag", 1), ("pairdiag", 0), ("triplediag", 2), ("triplediag", 0)):
        ps = sample_rays(kind, 150, g, dev); P.append(ps); Yl.append(sample_Y(ps, g, tie)); lab += ["%s (%s)" % (kind, "Y tied" if tie else "Y free")]*150
    return torch.cat(P), torch.cat(Yl), lab
# ----------------------------------------------------------------------------------------------------------------- LP
def solve_lp(M, Phi, bound):
    """min t  s.t.  M_p + Phi_p . alpha <= t,  |alpha_l| <= bound (in column-scaled units).  Returns alpha, t, dual weights."""
    sc = np.maximum(np.abs(Phi).max(0), 1e-12); A = np.c_[Phi/sc, -np.ones(len(M))]; c = np.zeros(NPHI + 1); c[-1] = 1
    res = linprog(c, A_ub=A, b_ub=-M, bounds=[(-bound, bound)]*NZ + [(0, bound)]*NPSD + [(None, None)], method="highs")
    if res.status != 0: raise RuntimeError("LP failed: " + res.message)
    return res.x[:NPHI]/sc, float(res.x[-1]), -np.asarray(res.ineqlin.marginals), float(np.abs(res.x[:NPHI]).max())
# ----------------------------------------------------------------------------------------------------------------- oracle
def oracle(alpha, mode, args, g, dev, rnd):
    """returns list of (value, psi, Y, label) for the worst points found and summary statistics."""
    a = torch.tensor(alpha, dtype=torch.float64, device=dev); cands = []; stats = {}
    per = max(args.samples//6, 1); t0 = time.time()
    for kind in STRATA[:6]:
        vs, pts = [], []
        for s0 in range(0, per, args.chunk):
            m = min(args.chunk, per - s0); ps = sample_rays(kind, m, g, dev); Y = sample_Y(ps, g); v = torch.nan_to_num(kval(ps, Y, a, mode)[0], nan=-1e9)
            k = min(args.starts//6 + 1, m); top = torch.topk(v, k); vs.append(top.values); pts.append((ps[top.indices], Y[top.indices]))
        v = torch.cat(vs); ps = torch.cat([p[0] for p in pts]); Y = torch.cat([p[1] for p in pts]); k = min(args.starts//6 + 1, len(v)); top = torch.topk(v, k)
        stats["sample " + kind] = float(top.values[0]); cands.append((kind, 0, ps[top.indices], Y[top.indices]))
    nd = max(args.diag//4, 1)
    for kind, tie, lab in (("pairdiag", 1, "pairdiag (Y tied)"), ("pairdiag", 0, "pairdiag (Y free)"), ("triplediag", 2, "triplediag (Y tied)"), ("triplediag", 0, "triplediag (Y free)")):
        ps = sample_rays(kind, nd, g, dev); Y = sample_Y(ps, g, tie); v = torch.nan_to_num(kval(ps, Y, a, mode)[0], nan=-1e9); k = min(max(args.starts//16, 4), nd); top = torch.topk(v, k)
        stats["sample " + lab] = float(top.values[0]); cands.append((lab, 1 if kind == "pairdiag" else 2, ps[top.indices], Y[top.indices]))
    stats["t_sample"] = time.time() - t0; t0 = time.time(); out = []
    for lab, tie, ps, Y in cands:
        if args.steps > 0: best, bp, bY = ascend(ps, Y, a, mode, args.steps, tie)
        else: best, bp, bY = kval(ps, Y, a, mode)[0], ps, Y
        stats["adam " + lab] = float(best.max()); k = min(args.keep, len(best)); top = torch.topk(best, k)
        for j in top.indices.tolist(): out.append((float(best[j]), bp[j], bY[j], lab + (" + Adam" if args.steps > 0 else "")))
    stats["t_adam"] = time.time() - t0; out.sort(key=lambda t: -t[0]); return out, stats
def rows_of(psi, Y, mode):
    main, Phi, muT, D = features(psi, Y, mode); return (main/muT).cpu().numpy(), (Phi/muT[:, None]).cpu().numpy()
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", default="core4", choices=["core4", "g1plus"]); ap.add_argument("--samples", type=int, default=500000); ap.add_argument("--starts", type=int, default=4096)
    ap.add_argument("--steps", type=int, default=300); ap.add_argument("--rounds", type=int, default=25); ap.add_argument("--diag", type=int, default=100000); ap.add_argument("--keep", type=int, default=5, help="violators kept per stratum per round (10 strata -> 50)")
    ap.add_argument("--out", default="zerosum_results.json"); ap.add_argument("--bound", type=float, default=1e3, help="box bound on the scaled alpha"); ap.add_argument("--chunk", type=int, default=100000)
    ap.add_argument("--seed", type=int, default=0); ap.add_argument("--psd", type=int, default=6, help="highest CP^2 zonal degree of the positive-definite terms (beta >= 0); 0 = zero-sum terms only"); ap.add_argument("--xdeg", type=int, default=2, help="highest power of x_ab in the systematic zero-sum family (22 terms per power)"); ap.add_argument("--save-pool", action="store_true", help="also write the pool rows (main term and all columns) to <out>_pool.npz every round"); ap.add_argument("--verify", action="store_true"); ap.add_argument("--gate", action="store_true"); ap.add_argument("--device", default=None)
    args = ap.parse_args(); dev = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu")); g = torch.Generator(device=dev).manual_seed(args.seed)
    print("device %s | torch %s | mode %s | %d zero-sum terms (alpha free) + %d positive-definite terms (beta >= 0)" % (dev, torch.__version__, args.mode, NZ, NPSD), flush=True)
    if args.verify:
        zs, ag = verify(dev, args.mode); diagonal_table(dev, g); print("VERIFY: worst zero-sum residual %.1e, worst torch/numpy difference %.1e" % (zs, ag)); return
    psi, Y, lab = initial_pool(dev, g, args.mode); M, Phi = rows_of(psi, Y, args.mode); pts = [None]*len(M)
    log = dict(mode=args.mode, names=NAMES, args=vars(args), rounds=[])
    for rnd in range(args.rounds + 1):
        alpha, t, dual, amax = solve_lp(M, Phi, args.bound); act = np.argsort(-dual)[:8]
        line = "round %2d | pool %6d | LP max over pool t = %+.6f (%s) | max scaled |alpha| = %.3g (bound %.0e)" % (rnd, len(M), t, "FEASIBLE on pool" if t <= 1e-9 else "INFEASIBLE on pool", amax, args.bound)
        entry = dict(round=rnd, pool=len(M), t_pool=t, alpha=alpha.tolist(), beta_active=[(NAMES[NZ + k], float(alpha[NZ + k])) for k in range(NPSD) if alpha[NZ + k] > 1e-12], obstruction=[dict(label=lab[i], weight=float(dual[i]), main=float(M[i])) for i in act if dual[i] > 1e-9])
        if args.gate or rnd == args.rounds:
            print(line, flush=True); print("   binding pool points (LP dual weight, label, main term): " + "; ".join("%.3f %s %+.4f" % (dual[i], lab[i], M[i]) for i in act if dual[i] > 1e-9))
            log["rounds"].append(entry); json.dump(log, open(args.out, "w")); break
        viol, stats = oracle(alpha, args.mode, args, g, dev, rnd); vmax = viol[0][0]
        print(line + " | oracle max K/mu_T = %+.6f at '%s' | sample %.1fs adam %.1fs" % (vmax, viol[0][3], stats["t_sample"], stats["t_adam"]), flush=True)
        new = [v for v in viol if v[0] > 1e-9][:args.keep*10]
        entry.update(max_gpu_viol=vmax, stats=stats, worst=[dict(value=v[0], label=v[3], psi_re=v[1].real.tolist(), psi_im=v[1].imag.tolist(), Y_re=v[2].real.tolist(), Y_im=v[2].imag.tolist()) for v in new[:10]])
        log["rounds"].append(entry); json.dump(log, open(args.out, "w"))
        if args.save_pool: np.savez(args.out.replace(".json", "") + "_pool.npz", M=M, Phi=Phi, NZ=NZ, NPSD=NPSD)
        if not new: print("no violator found this round: alpha passes the oracle (floating point; not a proof)", flush=True); break
        ps = torch.stack([v[1] for v in new]); Yn = torch.stack([v[2] for v in new]); Mn, Pn = rows_of(ps, Yn, args.mode); M = np.r_[M, Mn]; Phi = np.r_[Phi, Pn]; lab += [v[3] for v in new]
    print("checkpoint written to %s" % args.out)
if __name__ == "__main__": main()
