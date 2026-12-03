"""Track B experiments (floating point).
Exp 1: lowest six-label lock value over six-ray Parseval frames (kappa* = 1).
Exp 2: polar pullback. For a six-ray set with optimal weights w, S = sum w_i P_i, whiten psi~_i = S^{-1/2} psi_i/|.|.
       Library on the whitened frame: polar bases of its 20 triples. Pull back U = polar(S^{+1/2} U~) or polar(S^{-1/2} U~),
       then optimise mixture weights and labels (leakage program over the pulled-back bases, all relabellings).
       Compared with: the same program on the polar bases of the original triples, and the unrestricted lock.
Exp 3: angle distortion. For unit x, y at angle theta and positive S with condition number kappa, the angle phi between
       S^{1/2} x and S^{1/2} y satisfies tan(phi/2) <= sqrt(kappa) tan(theta/2); sampled check and the consequence."""
import sys, json
from itertools import combinations
import numpy as np, cvxpy as cp
from lock import Lock, hesse
from kappa import kappa_star
TR6 = list(combinations(range(6), 3))
def polar(X): u, _, w = np.linalg.svd(X); return u @ w
def iso(G): w, V = np.linalg.eigh(G.conj().T @ G); return G @ (V*w**-.5) @ V.conj().T
def unit(X): return X/np.linalg.norm(X, axis=1)[:, None]
def library_value(R, bases):
    """Leakage program over a fixed list of bases with free weights and relabelling. Returns the best v."""
    n = len(R); Q = np.array(bases).transpose(0, 2, 1).reshape(-1, 3); m = len(Q); nb = len(bases)
    a11 = np.zeros((n, m)); a22 = a11.copy(); re = a11.copy(); im = a11.copy()
    for i in range(n):
        q, _ = np.linalg.qr(np.c_[R[i], np.eye(3)]); c = Q @ q[:, 1:].conj()
        a11[i] = abs(c[:, 0])**2; a22[i] = abs(c[:, 1])**2; z = c[:, 0]*c[:, 1].conj(); re[i] = z.real; im[i] = z.imag
    x = cp.Variable((m, n), nonneg=True); p = cp.Variable(nb, nonneg=True); tau = cp.Parameter(nonneg=True)
    cons = [cp.sum(p) == 1, cp.sum(x, axis=1) == np.kron(np.eye(nb), np.ones((3, 1))) @ p]
    for i in range(n):
        xi = x[:, i]; t = cp.sum(xi); d1 = tau*t - a11[i] @ xi; d2 = tau*t - a22[i] @ xi
        cons.append(cp.SOC(d1 + d2, cp.hstack([2*(re[i] @ xi), 2*(im[i] @ xi), d1 - d2])))
    prob = cp.Problem(cp.Minimize(0), cons); lo, hi = 0.0, 1.0
    for _ in range(13):
        v = (lo + hi)/2; tau.value = (1 - v)/3
        try: prob.solve(solver=cp.CLARABEL)
        except Exception: pass
        if prob.status in ("optimal", "optimal_inaccurate"): lo = v
        else: hi = v
    return lo
def pull_test(R):
    ks, w = kappa_star(R); S = sum(wi*np.outer(r, r.conj()) for wi, r in zip(w, R)); ev, V = np.linalg.eigh(S)
    Sh = (V*np.sqrt(ev)) @ V.conj().T; Smh = (V/np.sqrt(ev)) @ V.conj().T
    Rw = unit((Smh @ R.T).T)                                       # whitened rays
    Bw = [polar(Rw[list(T)].T) for T in TR6 if abs(np.linalg.det(Rw[list(T)])) > 1e-6]
    direct = [polar(R[list(T)].T) for T in TR6 if abs(np.linalg.det(R[list(T)])) > 1e-6]
    L = Lock(6)
    return dict(kappa=float(ks), lock=float(L.best(R, lo=0.3, hi=1, steps=13)[0]), lock_whitened=float(L.best(Rw, lo=0.3, hi=1, steps=13)[0]),
                whitened_library=float(library_value(Rw, Bw)), direct_polar=float(library_value(R, direct)),
                pull_plus=float(library_value(R, [polar(Sh @ U) for U in Bw])), pull_minus=float(library_value(R, [polar(Smh @ U) for U in Bw])))
def exp1_run(seed):
    L = Lock(6); rng = np.random.default_rng(seed); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
    W = np.exp(2j*np.pi/3); tet = np.array([[1, 0, 0], [1/np.sqrt(3), np.sqrt(2/3), 0], [1/np.sqrt(3), np.sqrt(2/3)*W, 0], [1/np.sqrt(3), np.sqrt(2/3)*W*W, 0]])
    X = [g(6, 3), np.vstack([tet*np.sqrt(.5), [[0, 0, 1]], [[0, 0, .05]]]) + 0.05*g(6, 3), hesse()[[3, 4, 5, 6, 7, 8]] + 0.1*g(6, 3), g(6, 3)*np.array([1, 1, 1, 1, .3, .3])[:, None]][seed % 4]
    def f(x):
        Y = iso((x[:18] + 1j*x[18:]).reshape(6, 3)); n = np.linalg.norm(Y, axis=1)
        return 9. if n.min() < 1e-4 else L.best(Y/n[:, None], lo=0.5, hi=1.0, steps=12)[0]
    import cma
    es = cma.CMAEvolutionStrategy(np.r_[X.real.ravel(), X.imag.ravel()], 0.15, {'seed': seed+1, 'verbose': -9, 'maxfevals': int(sys.argv[2]), 'popsize': 14}); es.optimize(f)
    Y = iso((es.result.xbest[:18] + 1j*es.result.xbest[18:]).reshape(6, 3)); return float(es.result.fbest), np.round(np.sort(np.linalg.norm(Y, axis=1)**2), 3).tolist()

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "exp1":
        import cma
        from multiprocessing import Pool
        with Pool(8) as p: out = p.map(exp1_run, range(8))
        for v, c in sorted(out): print("six-ray Parseval frame: min six-label lock value %.5f  weights %s" % (v, c), flush=True)
    elif mode == "exp2":
        rows = []; rng = np.random.default_rng(5); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
        named = [("Hesse line complement", hesse()[[3, 4, 5, 6, 7, 8]])]
        for f in ("../qutrit-kappa-bridge/k6/step1_k6_star_long.json",):
            for r in sorted((r for r in json.load(open(f)) if r["v"] is not None), key=lambda r: r["v"])[:3]:
                x = np.array(r["x"]); named.append(("minimiser cap %.1f (%.4f)" % (r["kappa"], r["v"]), unit((x[:18] + 1j*x[18:]).reshape(6, 3))))
        for name, R in named:
            t = pull_test(R); t["name"] = name; rows.append(t); print(name, {k: round(v, 4) for k, v in t.items() if k != "name"}, flush=True)
        n = int(sys.argv[2]); k = 0
        while k < n:
            R = unit(iso(g(6, 3)) + rng.uniform(0.1, 0.6)*g(6, 3)); ks = kappa_star(R)[0]
            if not 1.5 <= ks <= 2.76: continue
            t = pull_test(R); t["name"] = "random"; rows.append(t); k += 1
        a = lambda key: np.array([r[key] for r in rows if r["name"] == "random"])
        print("random six-ray sets with kappa* in [1.5, 2.76]: %d" % n)
        for key in ("lock", "direct_polar", "pull_plus", "pull_minus", "whitened_library", "lock_whitened"):
            print("   %-18s min %.4f  median %.4f  share >= 3/4: %.2f" % (key, a(key).min(), np.median(a(key)), (a(key) >= 0.75).mean()))
        print("   pull_plus - direct_polar: mean %+.4f, min %+.4f ; pull_minus - direct_polar: mean %+.4f" % ((a("pull_plus") - a("direct_polar")).mean(), (a("pull_plus") - a("direct_polar")).min(), (a("pull_minus") - a("direct_polar")).mean()))
        json.dump(rows, open("pullback_exp2.json", "w"))
    else:
        rng = np.random.default_rng(1); worst = 0
        for _ in range(200000):
            kap = rng.uniform(1, 3); ev = np.r_[1, rng.uniform(1, kap), kap]; Q, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)))
            Sh = (Q*np.sqrt(ev)) @ Q.conj().T; x = rng.normal(size=3) + 1j*rng.normal(size=3); y = x + rng.uniform(0, 1.5)*(rng.normal(size=3) + 1j*rng.normal(size=3))
            x /= np.linalg.norm(x); y /= np.linalg.norm(y); th = np.arccos(min(1, abs(np.vdot(x, y)))); a, b = Sh @ x, Sh @ y
            ph = np.arccos(min(1, abs(np.vdot(a, b))/np.linalg.norm(a)/np.linalg.norm(b)))
            worst = max(worst, np.tan(ph/2)/(np.sqrt(kap)*np.tan(th/2) + 1e-300))
        print("largest sampled tan(phi/2) / (sqrt(kappa) tan(theta/2)) over 200000 samples: %.6f (bound says <= 1)" % worst)
        for kap, base in ((2.2, 0.798), (2.753, 0.798)):
            s_need = 1/6; th = np.arcsin(np.sqrt(1 - (1 - 1.5*0)))  # placeholder not used
            # leakage allowed at 3/4 is s <= 1/6 when unbiased; whitened single-column leakage s~ maps to at most
            # sin^2 phi with tan(phi/2) = sqrt(kappa) tan(theta~/2)
            phi = np.arcsin(np.sqrt(1/6)); th_t = 2*np.arctan(np.tan(phi/2)/np.sqrt(kap)); s_t = np.sin(th_t)**2
            print("kappa %.3f: worst-case distortion keeps s <= 1/6 only if whitened s~ <= %.4f, i.e. whitened value >= %.4f" % (kap, s_t, 1 - 1.5*s_t))
