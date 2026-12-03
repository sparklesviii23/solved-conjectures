#!/usr/bin/env python3
"""Gate 2a (floating point): is there a Y-oblivious, triple-local sampling law whose per-ray lock is certified by two-point information?
TRACE LEVEL ONLY (isotropic costs): the certified quantity is the mean leak of every ray, a necessary condition for the operator lock.
Dependencies: torch, numpy, scipy.  Uses cuda for the batched kernel evaluation when available; the LP is HiGHS on CPU.

LAW.  For a triple with Gram matrix G the law is a probability vector q(G) over labelled bases:
        option 0            polar basis of the triple
        option 1 + 24 a + k anchored at ray a (a = 0, 1, 2): psi_a, and in psi_a^perp the orthonormal pair at angle alpha_k = k pi/24 from the
                            projected direction of the first other ray (alpha = 0: Gram-Schmidt; other angles: bisector pair, swapped labels, ...)
     infidelity of the anchor: 0;  of the other two rays s, u:  1 - (1-x_as) cos^2(alpha),  1 - (1-x_au) sin^2(beta0 - alpha),  cos^2(beta0) = p_a.
CERTIFICATE (as in gate1.py, un-normalised).  For every triple and every role r (ray r plays "j"; t, t', p, theta are the conditional coordinates):
        t t' (1-p) sum_m q_m(G) infid_{r,m}  <=  t t' [ (g(t)+g(t'))(p - 1/2) + kappa ]  -  [ h(t)(3t'/2 - 1) + h(t')(3t/2 - 1) ]  -  sum_k beta_k PD_k ,
     g free, h >= 0 (mass bound), beta >= 0 (positive-definite kernels on the ball).  Then every ray has mean leak <= 2 kappa: v_iso = 1 - 3 kappa.
The unknown law and the certificate are solved for JOINTLY (one LP).  The law is a free vector per sampled triple, so the value is an optimistic
estimate; --rounds adds fresh adversarial triples (those on which no q satisfies the three role inequalities for the current certificate).
--polar-only reproduces gate1 on the same samples (calibration)."""
import argparse, json, math, time, itertools
import numpy as np, torch
from scipy import sparse
from scipy.optimize import linprog
from scipy.special import eval_jacobi
from numpy.polynomial import legendre as _L
NA = 24; M = 1 + 3*NA; AEXP = (1., 1.5, 2., 3.)
def unit(v): return v/torch.linalg.norm(v, dim=-1, keepdim=True)
def crandn(g, *s, dev): return torch.complex(torch.randn(*s, generator=g, device=dev, dtype=torch.float64), torch.randn(*s, generator=g, device=dev, dtype=torch.float64))
def named(dev):
    w = np.exp(2j*np.pi/3); f = np.array([0, 1, -1])/np.sqrt(2); X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, w, w*w])
    H = np.array([np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
    T = np.array([[1, 0, 0]] + [[1/np.sqrt(3), np.sqrt(2/3)*w**k, 0] for k in range(3)] + [[0, 0, 1]]); R = np.array([[1, 0, 0], [-.5, 3**.5/2, 0], [-.5, -3**.5/2, 0], [0, 0, 1]], complex)
    out = []
    for F in (H, T, R): out += [F[list(c)] for c in itertools.combinations(range(len(F)), 3)]
    return torch.tensor(np.array(out), dtype=torch.complex128, device=dev)
def sample(N, g, dev):
    z = crandn(g, N, 3, 3, dev=dev); kind = torch.randint(0, 6, (N,), generator=g, device=dev); lu = torch.exp(torch.rand(N, 1, generator=g, device=dev, dtype=torch.float64)*math.log(300) + math.log(1e-3))
    ps = unit(z); H = named(dev); pick = H[torch.randint(0, H.shape[0], (N,), generator=g, device=dev)]
    ps = torch.where((kind == 1)[:, None, None], unit(pick + lu[:, :, None]*z), ps)
    I3 = torch.eye(3, dtype=torch.complex128, device=dev).expand(N, 3, 3); ps = torch.where((kind == 2)[:, None, None], unit(I3 + lu[:, :, None]*z), ps)
    col = ps.clone(); col[:, 1] = unit(ps[:, 0] + lu*z[:, 1]); ps = torch.where((kind == 3)[:, None, None], col, ps)
    co = crandn(g, N, 2, dev=dev); cop = ps.clone(); cop[:, 2] = unit(co[:, :1]*ps[:, 0] + co[:, 1:]*ps[:, 1] + lu*z[:, 2]); ps = torch.where((kind == 4)[:, None, None], cop, ps)
    t = torch.sqrt(torch.rand(N, generator=g, device=dev, dtype=torch.float64)*0.8); fl = torch.zeros(N, 3, 3, dtype=torch.complex128, device=dev); fl[:, 0, 0] = 1; fl[:, 1, 0] = t; fl[:, 1, 1] = torch.sqrt(1 - t*t); fl[:, 2, 2] = 1
    return torch.where((kind == 5)[:, None, None], unit(fl + lu[:, :, None]*z*0.3), ps)
def features(ps):
    """returns D [N], coords [N,3,4] = (t, t', p, theta) per role, infid [N,3,M] (infidelity of the role ray under each option)."""
    N = ps.shape[0]; G = torch.einsum("npi,nqi->npq", ps.conj(), ps); x = G.real**2 + G.imag**2; lam, V = [o.to(G.device) for o in torch.linalg.eigh(G.cpu())]
    amp = ((V.abs()**2)*torch.sqrt(torch.clamp(lam, min=0))[:, None, :]).sum(2); D = torch.clamp(lam.prod(1), min=0)
    inf = torch.ones(N, 3, M, dtype=torch.float64, device=ps.device); inf[:, :, 0] = 1 - amp**2; coords = torch.zeros(N, 3, 4, dtype=torch.float64, device=ps.device)
    al = torch.arange(NA, dtype=torch.float64, device=ps.device)*math.pi/NA; ph = lambda c: torch.where(c.abs() > 1e-14, c/torch.clamp(c.abs(), min=1e-300), torch.ones_like(c))
    for r in range(3):
        s, u = [q for q in range(3) if q != r]; t = 1 - x[:, r, s]; tp = 1 - x[:, r, u]; zz = ph(G[:, r, s])*ph(G[:, r, u]).conj()*G[:, s, u] - G[:, r, s].abs()*G[:, r, u].abs()
        p = torch.clamp((zz.real**2 + zz.imag**2)/torch.clamp(t*tp, min=1e-300), 0, 1); coords[:, r] = torch.stack([t, tp, p, torch.angle(zz)], 1)
        b0 = torch.acos(torch.sqrt(p)); o = 1 + NA*r                       # options anchored at r: r has infidelity 0, s gets angle alpha, u the orthogonal direction
        inf[:, r, o:o + NA] = 0; inf[:, s, o:o + NA] = 1 - t[:, None]*torch.cos(al)[None, :]**2; inf[:, u, o:o + NA] = 1 - tp[:, None]*torch.sin(b0[:, None] - al[None, :])**2
    return D, coords, inf
def cert_cols(c, tn, psd, phase):
    """coefficient blocks of the certificate at coords c [n,4] (numpy): returns dict of arrays so that RHS = G@g + kappa*kc - Hm@h - PD@beta."""
    t, tp, p, th = c.T; K = len(tn)
    def hat(v):
        j = np.clip(np.searchsorted(tn, v) - 1, 0, K - 2); w = np.clip((v - tn[j])/(tn[j+1] - tn[j]), 0, 1); A = np.zeros((len(v), K)); A[np.arange(len(v)), j] += 1 - w; A[np.arange(len(v)), j + 1] += w; return A
    Ht, Htp = hat(t), hat(tp); tt = t*tp; Gm = tt[:, None]*(p - .5)[:, None]*(Ht + Htp); Hm = Ht*(1.5*tp - 1)[:, None] + Htp*(1.5*t - 1)[:, None]
    pd = [tt**a*_L.legval(2*p - 1, [0]*k + [1]) for k in range(2, psd + 1) for a in AEXP]
    for mm in range(1, phase + 1):
        for l in range(0, phase + 1): pd += [tt**a*(p**(mm/2))*eval_jacobi(l, 0, mm, 2*p - 1)/eval_jacobi(l, 0, mm, 1.0)*np.cos(mm*th) for a in AEXP[:2]]
    return Gm, tt, Hm, (np.stack(pd, 1) if pd else np.zeros((len(t), 0)))
def build_and_solve(D, coords, inf, tn, args, polar_only=False):
    N = D.shape[0]; K = len(tn); c = coords.reshape(-1, 4); Gm, tt, Hm, PD = cert_cols(c, tn, args.psd, args.phase); npd = PD.shape[1]
    a = (tt*(1 - c[:, 2]))[:, None]*inf.reshape(-1, M)                                   # [3N, M]
    opts = np.array([0]) if polar_only else np.arange(M); no = len(opts); nq = N*no; ncert = K + 1 + K + npd
    rows = np.repeat(np.arange(3*N), no); cols = (np.repeat(np.arange(N), 3)[:, None]*no + np.arange(no)[None, :]).reshape(-1)
    Aq = sparse.csr_matrix((a[:, opts].reshape(-1), (rows, cols)), shape=(3*N, nq)); Ac = sparse.csr_matrix(np.hstack([-Gm, -tt[:, None], Hm, PD]))
    A_ub = sparse.hstack([Aq, Ac], format="csr"); A_eq = sparse.hstack([sparse.kron(sparse.eye(N), np.ones((1, no))), sparse.csr_matrix((N, ncert))], format="csr")
    cost = np.zeros(nq + ncert); cost[nq + K] = 1; bounds = [(0, None)]*nq + [(None, None)]*(K + 1) + [(0, None)]*(K + npd)
    res = linprog(cost, A_ub=A_ub, b_ub=np.zeros(3*N), A_eq=A_eq, b_eq=np.ones(N), bounds=bounds, method="highs-ipm" if nq > 200000 else "highs", options=dict(presolve=True))
    if res.status != 0: raise SystemExit("LP failed: " + res.message)
    x = res.x; return float(x[nq + K]), x[:nq].reshape(N, no), x[nq:], opts
def violation(coords, inf, cert, tn, args):
    """for fixed certificate: per triple, the smallest achievable max over the three roles of (lhs - rhs), minimised over q in the simplex (tiny LP each)."""
    N = coords.shape[0]; K = len(tn); c = coords.reshape(-1, 4); Gm, tt, Hm, PD = cert_cols(c, tn, args.psd, args.phase)
    rhs = (Gm @ cert[:K] + cert[K]*tt - Hm @ cert[K + 1:2*K + 1] - PD @ cert[2*K + 1:]).reshape(N, 3); a = ((tt*(1 - c[:, 2]))[:, None]*inf.reshape(-1, M)).reshape(N, 3, M)
    best = (a - rhs[:, :, None]).max(1).min(1)                 # best single option (upper bound on the LP value)
    out = best.copy(); idx = np.where(best > 1e-12)[0]
    for i in idx:                                               # mixed strategies only where no single option works
        r = linprog(np.r_[np.zeros(M), 1], A_ub=np.hstack([a[i], -np.ones((3, 1))]), b_ub=rhs[i], A_eq=np.r_[np.ones(M), 0][None, :], b_eq=[1], bounds=[(0, None)]*M + [(None, None)], method="highs")
        out[i] = r.x[-1] if r.status == 0 else best[i]
    return out
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--samples", type=int, default=20000); ap.add_argument("--rounds", type=int, default=6); ap.add_argument("--fresh", type=int, default=200000); ap.add_argument("--add", type=int, default=4000)
    ap.add_argument("--nt", type=int, default=41); ap.add_argument("--psd", type=int, default=6); ap.add_argument("--phase", type=int, default=3); ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", default="gate2.json"); ap.add_argument("--device", default=None); ap.add_argument("--polar-only", action="store_true"); args = ap.parse_args()
    dev = torch.device(args.device or ("cuda" if torch.cuda.is_available() else "cpu")); g = torch.Generator(device=dev).manual_seed(args.seed)
    print("device %s | torch %s | %d options per triple%s" % (dev, torch.__version__, M, " (polar only)" if args.polar_only else ""), flush=True)
    tn = np.r_[0., np.geomspace(1e-3, 0.05, 6)[:-1], np.linspace(0.05, 1.0, args.nt - 6)]
    ps = torch.cat([named(dev), sample(args.samples, g, dev)]); D, co, inf = [v.cpu().numpy() for v in features(ps)]; keep = D > 1e-12; D, co, inf = D[keep], co[keep], inf[keep]
    log = dict(args=vars(args), rounds=[]); t3 = (1 + 4*math.cos(math.pi/9))/6
    for rnd in range(args.rounds + 1):
        t0 = time.time(); kap, q, cert, opts = build_and_solve(D, co, inf, tn, args, args.polar_only); ts = time.time() - t0
        use = q.sum(0)/q.sum(); wpol = use[0]; wanch = 1 - wpol
        line = "round %d | pool %6d triples | kappa = %.6f  v_iso = 1 - 3 kappa = %.6f | law mass: polar %.3f, anchored %.3f | LP %.0fs" % (rnd, len(co), kap, 1 - 3*kap, wpol, wanch, ts)
        t0 = time.time(); fr = sample(args.fresh, g, dev); Df, cf, inff = [v.cpu().numpy() for v in features(fr)]; kf = Df > 1e-12; cf, inff = cf[kf], inff[kf]
        if args.polar_only: inff = np.concatenate([inff[:, :, :1], np.ones_like(inff[:, :, 1:])*9], 2)
        vio = violation(cf, inff, cert, tn, args); bad = vio > 1e-9; order = np.argsort(-vio)[:args.add]
        print(line + " | fresh %d triples: %d violate the certificate (%.2f%%), worst excess %.2e | %.0fs" % (len(vio), int(bad.sum()), 100*bad.mean(), vio.max(), time.time() - t0), flush=True)
        log["rounds"].append(dict(round=rnd, pool=int(len(co)), kappa=kap, v_iso=1 - 3*kap, polar_mass=float(wpol), fresh_violations=int(bad.sum()), fresh=int(len(vio)), worst=float(vio.max()), cert=cert.tolist(), t_nodes=tn.tolist())); json.dump(log, open(args.out, "w"))
        if not bad.any() or rnd == args.rounds: break
        sel = order[vio[order] > 1e-9]; co = np.concatenate([co, cf[sel]]); inf = np.concatenate([inf, inff[sel] if not args.polar_only else np.concatenate([inff[sel][:, :, :1], np.ones((len(sel), 3, M - 1))], 2)]); D = np.r_[D, Df[kf][sel]]
    print("landmarks: 3/4 needs kappa <= 1/12 = %.6f | Hesse polar (1-t_3)/3 = %.6f | archive isotropic-cost results: plain volume-polar %.6f (sharp), weighted polar 0.757 (certified)" % (1/12, (1 - t3)/3, (1 + 3**.5)/4))
    print("wrote", args.out)
if __name__ == "__main__": main()
