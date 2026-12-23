# Direct first-order optimisation over coaxial symmetric bodies of revolution K subset L in R^d.
# Goal: max_theta f_K/f_L < 1, f = A(u)/V (central section / volume).
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import gamma, logsumexp
from numpy.polynomial.legendre import leggauss
def kap(n): return np.pi**(n/2)/gamma(n/2+1)
NZ = 500
def fvals(rho_knots, H, d, th):
    # rho piecewise linear on uniform knots over [0,H], symmetric in z
    x, w = leggauss(NZ); z = (x+1)/2*H; w = w*H/2
    r = np.maximum(np.interp(z, np.linspace(0,H,len(rho_knots)), rho_knots), 0)
    V = 2*kap(d-1)*np.sum(w*r**(d-1))
    s, c = np.sin(th)[:,None], np.cos(th)[:,None]
    g = np.maximum(r[None]**2 - (z[None]*c/s)**2, 0)**((d-2)/2)
    A = 2*kap(d-2)*np.sum(w*g, axis=1)/s[:,0]
    return A/V
def unpack(p, N):
    # p: [log r0, log H, N slope increments (softplus)]
    r0 = np.exp(p[0]); H = np.exp(p[1]); inc = np.log1p(np.exp(p[2:2+N]))
    slopes = -np.cumsum(inc)
    rho = np.r_[r0, r0 + np.cumsum(slopes)*H/N]
    return rho, H
th = np.linspace(1e-3, np.pi/2, 60)
def evaluate(p, N, d):
    rK, HK = unpack(p[:N+2], N); rL, HL = unpack(p[N+2:], N)
    fK = fvals(rK, HK, d, th); fL = fvals(rL, HL, d, th)
    # containment: rho_K(z) <= rho_L(z) on fine grid
    z = np.linspace(0, max(HK,HL), 400)
    gk = np.maximum(np.interp(z, np.linspace(0,HK,N+1), rK, right=-1),0)*(z<=HK)
    gl = np.maximum(np.interp(z, np.linspace(0,HL,N+1), rL, right=-1),0)*(z<=HL)
    viol = np.max(np.maximum(gk-gl,0))
    return np.log(fK/fL), viol
def obj(p, N, d, T=60):
    lr, viol = evaluate(p, N, d)
    return logsumexp(T*lr)/T + 50*viol
if __name__ == '__main__':
    d = int(sys.argv[1]); N = 8; rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0)
    best = (np.inf, None)
    for trial in range(12):
        p0 = np.r_[rng.normal(0,0.5), rng.normal(0,0.5), rng.normal(-1,1.5,N), rng.normal(0.3,0.5), rng.normal(0,0.5), rng.normal(-1,1.5,N)]
        res = minimize(obj, p0, args=(N,d,30), method='L-BFGS-B', options={'maxiter':400})
        res = minimize(obj, res.x, args=(N,d,200), method='L-BFGS-B', options={'maxiter':400})
        lr, viol = evaluate(res.x, N, d)
        m = lr.max()
        if viol < 1e-9 and m < best[0]: best = (m, res.x)
        print(trial, 'max log ratio', round(m,5), 'viol', viol, flush=True)
    print('BEST d', d, best[0]); np.save(f'revopt_best_d{d}.npy', best[1])
