# Exact-quadrature caps for coaxial symmetric bodies of revolution in R^d at fixed alpha (not first order).
# X = {(y,z): |y| <= rho(z)}, u = (sin th e1, cos th). cap(t) = int kappa_{d-1} rho^{d-1} F_{d-1}((t - z cos)/(rho sin)) dz
import numpy as np, sys
from scipy.special import betainc, gamma
from scipy.optimize import minimize
from numpy.polynomial.legendre import leggauss
def Ffrac(n, s):
    s = np.clip(s, -1, 1); half = 0.5*betainc((n+1)/2, 0.5, 1-s**2)
    return np.where(s >= 0, half, 1-half)
NZ = 400; xg, wg = leggauss(NZ)
def body(knots, H):
    z = (xg+1)/2*H; w = wg*H/2
    r = np.maximum(np.interp(z, np.linspace(0,H,len(knots)), knots), 0)
    return np.r_[-z[::-1], z], np.r_[w[::-1], w], np.r_[r[::-1], r]
def caps(zb, wb, rb, d, th, t):
    # th (n,), t (n,) -> fraction above
    s, c = np.sin(th)[:,None], np.cos(th)[:,None]
    sec = rb**(d-1)
    arg = (t[:,None] - zb[None]*c)/np.maximum(rb[None]*s, 1e-300)
    fr = np.where(rb[None] > 0, Ffrac(d-1, arg), 0)
    return (wb*sec*fr).sum(1)/np.sum(wb*sec)
def level(zb, wb, rb, d, th, alpha, it=50):
    lo = np.full(len(th), -np.abs(zb).max()-rb.max()); hi = -lo
    for _ in range(it):
        mid = (lo+hi)/2; f = caps(zb,wb,rb,d,th,mid)
        lo = np.where(f > alpha, mid, lo); hi = np.where(f > alpha, hi, mid)
    return (lo+hi)/2
def unpack(p, N):
    r0 = np.exp(p[0]); H = np.exp(p[1]); inc = np.log1p(np.exp(p[2:2+N]))
    return np.r_[r0, r0 - np.cumsum(np.cumsum(inc))*H/N], H
TH = np.linspace(0, np.pi/2, 50)
def margin(p, N, d, alpha, th=TH):
    rK, HK = unpack(p[:N+2], N); rL, HL = unpack(p[N+2:], N)
    z = np.linspace(0, max(HK,HL), 300)
    gk = np.maximum(np.interp(z, np.linspace(0,HK,N+1), rK, right=-1),0)*(z<=HK)
    gl = np.maximum(np.interp(z, np.linspace(0,HL,N+1), rL, right=-1),0)*(z<=HL)
    viol = np.max(np.maximum(gk-gl,0))
    K = body(rK, HK); L = body(rL, HL)
    tL = level(*L, d, th, alpha); beta = caps(*K, d, th, tL)
    return (beta/alpha - 1).min(), viol, beta
if __name__ == '__main__':
    d, alpha, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); N = 6; rng = np.random.default_rng(seed)
    best = -9
    for trial in range(int(sys.argv[4])):
        p = np.r_[rng.normal(0,.5), rng.normal(0,.5), rng.normal(-2,1.5,N), rng.normal(.3,.5), rng.normal(0,.5), rng.normal(-2,1.5,N)]
        f = lambda q: (lambda m: -m[0] + 20*m[1])(margin(q,N,d,alpha))
        s = f(p); sig = .3
        for it in range(1500):
            q = p + sig*rng.normal(size=p.size)*(rng.random(p.size)<.3); sq = f(q)
            if sq < s: p, s = q, sq; sig *= 1.2
            else: sig *= .99
            sig = min(max(sig,.003),1)
        m, v, _ = margin(p, N, d, alpha, np.linspace(0,np.pi/2,400))
        print(trial, 'min beta/alpha-1', round(m,6), 'viol', v, flush=True)
        if v < 1e-9 and m > best: best = m; np.save(f'revcap_best_{d}_{alpha}.npy', p)
    print('BEST', best)
