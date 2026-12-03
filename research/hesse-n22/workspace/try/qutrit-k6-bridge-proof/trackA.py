"""Track A (floating point). For a nine-ray tight frame sum c_i P_i = I and a triple T, S_T = sum_{i in T} c_i P_i.
Quantities: tau(frame) = min_T lambda_max(S_T); inherited kappa = min_T kappa(I - S_T) = 1/(1 - tau) only if the same
T minimises both (kappa(I - S_T) = (1 - lambda_min(S_T))/(1 - lambda_max(S_T))); reweighted = min_Q kappa*(Q).
argv: evals (0 = diagnose only)."""
import sys, json
from itertools import combinations
import numpy as np
TR = np.array(list(combinations(range(9), 3)))
def rows(x):
    X = (x[:27] + 1j*x[27:]).reshape(9, 3); w, V = np.linalg.eigh(X.conj().T @ X)
    if w[0] < 1e-12: return None
    return X @ (V*w**-.5) @ V.conj().T
def triple_spectra(Y):
    E = Y[:, :, None]*Y[:, None, :].conj()                       # c_i P_i
    return np.linalg.eigvalsh(E[TR].sum(axis=1))                 # (84,3) ascending
def tau(Y): return triple_spectra(Y)[:, 2].min()
def inherited_kappa(Y):
    ev = triple_spectra(Y); return ((1 - ev[:, 0])/np.maximum(1 - ev[:, 2], 1e-15)).min()
def reweighted(Y):
    from kappa import kappa_star
    R = Y/np.linalg.norm(Y, axis=1)[:, None]
    return min(kappa_star(R[[i for i in range(9) if i not in T]])[0] for T in TR)
ROOT = 0.6367354                                                 # refined exactly in verify_k6_bridge.py
if __name__ == "__main__":
    W = np.exp(2j*np.pi/3); f = np.array([0, 1, -1])/np.sqrt(2); Xs = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W, W*W])
    H = np.array([np.linalg.matrix_power(Xs, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])/np.sqrt(3)
    print("Hesse: tau %.6f  inherited kappa %.6f  reweighted kappa* %.6f" % (tau(H), inherited_kappa(H), reweighted(H)))
    prev = json.load(open("../qutrit-kappa-bridge/k6/step2_k6_polish.json"))
    for r in sorted((r for r in prev if "worst" in r), key=lambda r: -r["worst"])[:4]:
        Y = rows(np.array(r["x"])); c = np.linalg.norm(Y, axis=1)**2
        print("k6 maximiser (min kappa* %.4f): tau %.4f  inherited kappa %.4f | weights min %.3f max %.3f | Gram spectrum of unit rays %s"
              % (r["worst"], tau(Y), inherited_kappa(Y), c.min(), c.max(), np.round(np.linalg.eigvalsh((Y/np.sqrt(c)[:, None]).conj() @ (Y/np.sqrt(c)[:, None]).T)[-3:], 3)))
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    if n:
        import cma
        best = (0, None); bestk = (0, None)
        for seed in range(8):
            rng = np.random.default_rng(seed); g = lambda *s: rng.normal(size=s) + 1j*rng.normal(size=s)
            X = [H + 0.05*g(9, 3), g(9, 3), g(9, 3)*np.where(rng.random((9, 1)) < 0.4, 0.2, 1.0), rng.normal(size=(9, 3)) + 0.01*g(9, 3)][seed % 4]
            for name, fun, store in (("tau", tau, "t"), ("inherited kappa", inherited_kappa, "k")):
                es = cma.CMAEvolutionStrategy(np.r_[X.real.ravel(), X.imag.ravel()], 0.15, {'seed': seed+1, 'verbose': -9, 'maxfevals': n, 'popsize': 24})
                es.optimize(lambda x: 9. if rows(x) is None else -fun(rows(x)))
                val = -es.result.fbest; Y = rows(es.result.xbest)
                print("seed %d  max over frames of min_T %-16s = %.6f   (tau there %.6f, inherited kappa %.4f)" % (seed, name, val, tau(Y), inherited_kappa(Y)), flush=True)
                if store == "t" and val > best[0]: best = (val, es.result.xbest)
                if store == "k" and val > bestk[0]: bestk = (val, es.result.xbest)
        np.save("trackA_max_tau.npy", rows(best[1])); np.save("trackA_max_inherited.npy", rows(bestk[1]))
        Y = rows(bestk[1]); print("worst inherited-kappa frame: inherited %.4f, reweighted kappa* %.4f, tau %.4f; interlacing root %.4f gives kappa <= %.4f" % (inherited_kappa(Y), reweighted(Y), tau(Y), ROOT, 1/(1-ROOT)))
        Y = rows(best[1]); c = np.linalg.norm(Y, axis=1)**2; print("worst tau frame: tau %.6f, weights %s" % (tau(Y), np.round(np.sort(c), 3).tolist()))
