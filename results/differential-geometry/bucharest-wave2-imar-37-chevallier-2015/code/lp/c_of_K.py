# c(K) = |S^{d-2}| |K| / ( int_S rho_K * max_u A_K(u) );  c(K) > 1  =>  q==1 perturbation gives a near-1/2 counterexample.
# All quantities by Monte Carlo on spheres (A_K(u) = (1/(d-1)) int_{u^perp cap S} rho^{d-1}).
import numpy as np, sys
from scipy import special
from scipy.optimize import minimize
rng = np.random.default_rng(11)
def sph(n, d):
    X = rng.standard_normal((n, d)); return X/np.linalg.norm(X, axis=1, keepdims=True)
def stats_body(rho, d, NU=40, MC=60000):
    S1 = 2*np.pi**(d/2)/special.gamma(d/2); S2 = 2*np.pi**((d-1)/2)/special.gamma((d-1)/2)
    Th = sph(2000000, d); r = rho(Th)
    vol = S1*np.mean(r**d)/d; I1 = S1*np.mean(r)
    G = rng.standard_normal((MC, d))
    def A(u):
        u = u/np.linalg.norm(u); X = G - np.outer(G@u, u); X /= np.linalg.norm(X, axis=1, keepdims=True)
        return S2*np.mean(rho(X)**(d-1))/(d-1)
    cands = [np.eye(d)[0]]
    for k in range(2, d+1):
        v = np.zeros(d); v[:k] = 1; cands.append(v)
    cands += list(sph(NU, d))
    vals = [A(u) for u in cands]
    best = np.argsort(vals)[-3:]
    mx = max(vals)
    for b in best:  # local refine
        res = minimize(lambda u: -A(u), cands[b], method='Nelder-Mead', options={'maxiter': 300, 'xatol': 1e-3, 'fatol': 1e-5})
        mx = max(mx, -res.fun)
    return S2*vol/(I1*mx), vol, I1, mx
if __name__ == '__main__':
    d = int(sys.argv[1])
    bodies = {
      'cube': lambda T: 1/np.abs(T).max(1),
      'l8': lambda T: 1/np.linalg.norm(T, 8, axis=1),
      'l4': lambda T: 1/np.linalg.norm(T, 4, axis=1),
    }
    for r in [1.2, 1.5, 2.0]:
        bodies[f'cube_cap_ball r={r}'] = (lambda r: lambda T: np.minimum(1/np.abs(T).max(1), r))(r)
    for k in [2, 3]:
        for lam in [1.0, 1.3]:
            bodies[f'B2^{k} x cube^{d-k} lam={lam}'] = (lambda k, lam: lambda T: 1/np.maximum(np.linalg.norm(T[:, :k], axis=1)/lam, np.abs(T[:, k:]).max(1)))(k, lam)
    for name, rho in bodies.items():
        c, vol, I1, mx = stats_body(rho, d)
        print(f'd={d} {name:28s} c(K)={c:.4f}  vol={vol:.3f} maxA={mx:.3f}', flush=True)
