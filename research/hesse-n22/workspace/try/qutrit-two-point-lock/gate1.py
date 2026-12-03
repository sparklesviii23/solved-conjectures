#!/usr/bin/env python3
"""Gate 1 (floating point): calibration of the two-point measure LP on the pure volume-polar law with isotropic costs.
Dependencies: torch, numpy, scipy.  Uses cuda when available.

Per ray j the conditional measure nu lives on the ball of C^2 (points phi, t = |phi|^2 <= 1, phase fixed by <psi_j|psi_a> >= 0), with
int rho dnu = I_2 (rho = phi phi^*).  Mean polar infidelity of ray j:
      I_j = (1/2) int int w dnu dnu,   w(phi, phi') = det Gram(phi, phi') * (1 - |<psi_j|u_j>|^2)  for the polar basis of (psi_j, psi_a, psi_b).
w depends on (t, t', z = <phi, phi'>) only (U(2) invariance).  Write p = |z|^2/(t t') in [0,1], theta = arg z.
Only first-moment information is used:  int rho_0 dnu = 0 (traceless part)  and  int t dnu = 2.
CERTIFICATE (dual LP).  A function g on (0,1] and a constant kappa with, for all (t, t', p, theta),
      (1 - p) * infid(t, t', p, theta)  <=  (g(t) + g(t')) (p - 1/2) + kappa .
With --mass 1 the right-hand side also carries  - [q(t)(3t'/2 - 1) + q(t')(3t/2 - 1)]/(t t'),  q >= 0, which integrates to
      - 2 int q dnu * (3 - mass) <= 0  because the conditional measure has total mass sum_{a != j} c_a <= 3 and int t dnu = 2.
With --psd N the right-hand side also carries - sum beta_{k,a} (t t')^(a-1) P_k(2p - 1), beta >= 0, k = 2..N: (t t')^a P_k(cos Bloch angle) is a
positive-definite kernel on the ball, so its double integral is >= 0.
Then I_j <= 2 kappa for every isotropic nu, i.e. the isotropic-cost lock of plain volume-polar holds at v = 1 - 3 kappa.
(The zero-sum term is tr(F(phi) rho_0(phi')) with the covariant choice F = g(t) t * (traceless part of the projector on phi).)
The LP imposes the inequality on a grid only: the value is a lower estimate of the true minimal kappa.
LANDMARKS.  archive (try/Dual-weighted-polar.md): sharp infimum (1+sqrt3)/4 for plain volume-polar with isotropic costs, i.e. kappa* = (3-sqrt3)/12;
            Hesse: I_j = 2(1-t_3)/3."""
import argparse, json, math, time
import numpy as np, torch
from scipy.optimize import linprog
def infid(t, tp, p, th):
    """polar infidelity of ray j in the triple with Gram [[1, a, b], [a, 1, a b + z], [b, conj, 1]], a = sqrt(1-t), b = sqrt(1-t'), z = sqrt(p t t') e^{i theta}."""
    a = torch.sqrt(torch.clamp(1 - t, min=0)); b = torch.sqrt(torch.clamp(1 - tp, min=0)); z = torch.polar(torch.sqrt(p*t*tp), th); N = t.shape[0]
    G = torch.zeros(N, 3, 3, dtype=torch.complex128, device=t.device); G[:, 0, 0] = G[:, 1, 1] = G[:, 2, 2] = 1
    G[:, 0, 1] = a; G[:, 1, 0] = a; G[:, 0, 2] = b; G[:, 2, 0] = b; G[:, 1, 2] = a*b + z; G[:, 2, 1] = (a*b + z).conj()
    lam, V = torch.linalg.eigh(G); amp = ((V[:, 0, :].abs()**2)*torch.sqrt(torch.clamp(lam, min=0))).sum(1); return 1 - amp**2
from numpy.polynomial import legendre as _L
LEG = {k: (lambda x, k=k: _L.legval(x, [0]*k + [1])) for k in range(0, 13)}
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--nt", type=int, default=41); ap.add_argument("--np", type=int, default=41); ap.add_argument("--nth", type=int, default=48)
    ap.add_argument("--out", default="gate1.json"); ap.add_argument("--phase", type=int, default=0, help="keep the phase theta and add disk-polynomial positive-definite kernels up to this order (0 = take the worst theta)"); ap.add_argument("--psd", type=int, default=0, help="highest Legendre degree of positive-definite terms (0 = none)"); ap.add_argument("--mass", type=int, default=1, help="1: also use the total-mass inequality int dnu <= 3 (terms -q(t)(3t'/2 - 1), q >= 0)"); ap.add_argument("--device", default=None); args = ap.parse_args()
    dev = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu")); print("device %s | torch %s" % (dev, torch.__version__), flush=True)
    tn = np.r_[np.geomspace(1e-3, 0.05, 6)[:-1], np.linspace(0.05, 1.0, args.nt - 5)]; pn = np.r_[np.linspace(0, 0.9, args.np - 12), 1 - np.geomspace(0.1, 1e-5, 12)]; thn = np.linspace(-np.pi, np.pi, args.nth, endpoint=False)
    K = len(tn); I, J = np.triu_indices(K); t0 = time.time()
    mk = lambda x: torch.tensor(np.ascontiguousarray(x), dtype=torch.float64, device=dev); A1 = np.meshgrid(tn[I], pn, thn, indexing="ij"); A2 = np.meshgrid(tn[J], pn, thn, indexing="ij")
    T, TP, P, TH = mk(A1[0]), mk(A2[0]), mk(A1[1]), mk(A1[2])
    shape = T.shape; vals = torch.cat([infid(T.reshape(-1)[s:s+400000], TP.reshape(-1)[s:s+400000], P.reshape(-1)[s:s+400000], TH.reshape(-1)[s:s+400000]) for s in range(0, T.numel(), 400000)]).reshape(shape)
    full = ((1 - P)*vals).cpu().numpy(); lhs = full.max(axis=2)                # [pair, p, theta]; lhs = worst theta
    print("kernel grid: %d points evaluated in %.1fs; largest (1-p) infid = %.6f" % (T.numel(), time.time() - t0, lhs.max()), flush=True)
    from scipy.special import eval_jacobi
    AEXP = (1., 1.5, 2., 3.); ti = tn[I][:, None]; tj = tn[J][:, None]; pp = pn[None, :]; nq = len(I); npn = len(pn)
    base = np.zeros((nq, npn, 2*K + 1)); qi = np.arange(nq)
    for m in range(npn):
        np.add.at(base[:, m, :], (qi, I), -(pn[m] - .5)); np.add.at(base[:, m, :], (qi, J), -(pn[m] - .5)); base[:, m, K] = -1
        if args.mass: np.add.at(base[:, m, :], (qi, K + 1 + I), (1.5*tn[J] - 1)/(tn[I]*tn[J])); np.add.at(base[:, m, :], (qi, K + 1 + J), (1.5*tn[I] - 1)/(tn[I]*tn[J]))
    zon = [((ti*tj)**(a - 1))*LEG[k](2*pp - 1) for k in range(2, args.psd + 1) for a in AEXP] if args.psd else []
    if args.phase == 0:
        A = np.concatenate([base] + [z[:, :, None] for z in zon], axis=2).reshape(nq*npn, -1); b = -lhs.reshape(-1)
    else:   # keep theta: disk-polynomial kernels Re( zhat^m P_l^{(0,m)}(2p-1) ), zhat = sqrt(p) e^{i theta}: positive definite on the unit sphere of C^2 (U(2)-zonal), times (t t')^a
        nth = len(thn); cols = [np.repeat(base[:, :, None, :], nth, axis=2)] + [np.repeat(z[:, :, None, None], nth, axis=2) for z in zon]
        for mm in range(1, args.phase + 1):
            for l in range(0, args.phase + 1):
                rad = (pp**(mm/2))*eval_jacobi(l, 0, mm, 2*pp - 1)/eval_jacobi(l, 0, mm, 1.0)
                for a in AEXP[:2]: cols.append((((ti*tj)**(a - 1))*rad)[:, :, None, None]*np.cos(mm*thn)[None, None, :, None])
        A = np.concatenate(cols, axis=3).reshape(nq*npn*nth, -1); b = -full.reshape(-1)
    npsd = A.shape[1] - (2*K + 1); rows = A
    res = linprog(np.r_[np.zeros(K), 1, np.zeros(K + npsd)], A_ub=A, b_ub=b, bounds=[(None, None)]*(K + 1) + [(0, None if args.mass else 0)]*K + [(0, None)]*npsd, method="highs")
    if res.status != 0: raise SystemExit("LP failed: " + res.message)
    kap = float(res.x[K]); g = res.x[:K]; t3 = (1 + 4*math.cos(math.pi/9))/6; star = (3 - 3**.5)/12
    print("LP (%d constraints, %d unknowns, mass constraint %s): kappa = %.6f  ->  certified visibility of isotropic-cost volume-polar: v = 1 - 3 kappa = %.6f" % (A.shape[0], A.shape[1], ("on" if args.mass else "off") + (", Legendre PSD terms up to degree %d" % args.psd if args.psd else "") + (", phase kernels up to order %d" % args.phase if args.phase else ""), kap, 1 - 3*kap))
    print("landmark: archive sharp value (1+sqrt3)/4 = %.6f, i.e. kappa* = (3-sqrt3)/12 = %.6f   | ratio kappa/kappa* = %.4f" % ((1 + 3**.5)/4, star, kap/star))
    print("landmark: Hesse needs kappa >= (1-t_3)/3 = %.6f   (%s)" % ((1 - t3)/3, "consistent" if kap >= (1 - t3)/3 - 1e-9 else "VIOLATED: bug"))
    per = len(pn)*(len(thn) if args.phase else 1); act = np.argsort(res.ineqlin.marginals)[:8]
    print("binding constraints (t, t', p%s): " % (", theta" if args.phase else "") + "; ".join("(%.3f, %.3f, %.4f%s)" % (tn[I[a // per]], tn[J[a // per]], pn[(a % per)//(len(thn) if args.phase else 1)], ", %.2f" % thn[a % len(thn)] if args.phase else "") for a in act))
    json.dump(dict(kappa=kap, v=1 - 3*kap, t_nodes=tn.tolist(), g=g.tolist(), p_nodes=pn.tolist(), device=str(dev)), open(args.out, "w")); print("wrote", args.out)
if __name__ == "__main__": main()
