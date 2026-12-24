"""Results 10, 11, 12, 14, 15: light-time test of a shell, free collapse, wall shape, gas, and light beams."""
import numpy as np, sys
from scipy.integrate import quad
bad = 0; rng = np.random.default_rng(2)
# 9: constant a = mean |ln sin(th) - ln(sqrt3/2)| and the thick shell of arXiv:2405.02709 (R1=10 m, R2=20 m, M=3.334 m, time difference 7.6 ns)
a = quad(lambda u: abs(.5*np.log(1-u*u)-np.log(np.sqrt(3)/2)), 0, 1, points=[.5])[0]; print('thin shell: |dt| <= %.4f G M/c^3' % (16*a)); bad += abs(16*a-4.186) > .001
r = rng.uniform(1000, 8000, 400000)**(1/3); s = r*np.sqrt(1-rng.uniform(0, 1, 400000)**2); l = np.log(s); A = 16*abs(l-np.median(l)).mean(); M = 7.6e-9*2.998e8/A; print('uniform shell 10-20 m: |dt| <= %.3f G M/c^3, so 7.6 ns needs M >= %.3f m = %.2e kg (paper: 4.49e27 kg, ratio %.1f)' % (A, M, M*1.3466e27, 3.334/M)); bad += not 3 < 3.334/M < 12
# 9b: sharp bound for every spherical density between R1 and R2 (minimax), and the light-time formula against the field of a real solenoidal current
from scipy.optimize import minimize_scalar
th = (np.arange(200000)+.5)/200000; ls = .5*np.log(1-th*th); Fc = lambda c: abs(ls-c).mean(); q = minimize_scalar(lambda c: max(Fc(c-np.log(10)), Fc(c-np.log(20))), bounds=(1.5, 3.5), method='bounded', options={'xatol': 1e-6}); M2 = 7.6e-9*2.998e8/(16*q.fun); print('any spherical density between 10 and 20 m: |dt| <= %.3f G M/c^3, so M >= %.3f m = %.2e kg, ratio %.1f' % (16*q.fun, M2, M2*1.3466e27, 3.334/M2)); bad += not 5.06 < 16*q.fun < 9
ur, wr = np.polynomial.legendre.leggauss(60); rr = 1.5+.5*ur; ut, wt = np.polynomial.legendre.leggauss(200); RR, UT = np.meshgrid(rr, ut, indexing='ij'); W = np.outer(wr*.5, wt)*2*np.pi*RR**2; psi = lambda r: ((r-1)*(2-r))**2; dps = lambda r: (psi(r+1e-5)*(r+1e-5)-psi(r-1e-5)*(r-1e-5))/2e-5; jz = 2*psi(RR)*UT**2/RR+dps(RR)*(1-UT**2)/RR
def pot(z): return 4*(jz*W/np.sqrt(z*z+RR**2-2*z*RR*UT)).sum()
z = np.concatenate([np.linspace(0, 4, 1601), np.geomspace(4, 4000, 1200)[1:]]); I = 4*np.trapezoid([pot(k) for k in z], z); lg = 16*abs((jz*W*np.log(RR*np.sqrt(1-UT**2))).sum()); print('solenoidal current in a shell: total current %.1e, light-time difference from the field %.5f, from the formula 16|int j ln s| %.5f' % ((jz*W).sum(), abs(I), lg)); bad += abs(abs(I)/lg-1) > .01
# 10: free warp fields form a caustic before t = 2R/max|v|
w_ = 0
for trial in range(40):
    C = rng.normal(size=(3, 4)); x = rng.uniform(-1, 1, (60000, 3)); x = x[(x**2).sum(1) < .995]; 
    def V(p): r2 = (p**2).sum(1); w = np.where(r2 < 1, np.exp(1-1/np.maximum(1-r2, 1e-9)), 0); return w[:, None]*(C[:, 0]+np.stack([p[:, 1], p[:, 2], p[:, 0]], 1)*C[:, 1]+p*C[:, 2]+np.stack([-p[:, 1], p[:, 0], 0*p[:, 0]], 1)*C[:, 3])
    e = 1e-5; J = np.stack([(V(x+e*np.eye(3)[j])-V(x-e*np.eye(3)[j]))/(2*e) for j in range(3)], 2); ev = np.linalg.eigvals(J); m = np.where(abs(ev.imag) < 1e-9, ev.real, 0).min(); w_ = max(w_, (-1/m)*np.sqrt((V(x)**2).sum(1)).max()/2)
print('40 random free warp fields: caustic time / (2R/max v) is at most %.3f' % w_); bad += w_ >= 1
# 12: integrate the ray equation dx/dt = c(x) for a packet that approaches the front at x=0 from inside; E = E0 c(x0)/c(x)
from scipy.integrate import solve_ivp
for name, c, law, T in (('normal', lambda y: y, None, (10., 20.)), ('order 3', lambda y: y**3, 1.5, (1e4, 1e6)), ('order 5', lambda y: y**5, 1.25, (1e4, 1e6)), ('infinitely flat', lambda y: np.exp(-1/np.maximum(y, 1e-9)), None, (1e4, 1e6))):
    so = solve_ivp(lambda t, y: [-c(y[0])], (0, T[1]), [.5], method='LSODA', rtol=1e-10, atol=1e-14, t_eval=T); E = c(.5)/c(so.y[0]); sl = np.log(E[1]/E[0])/np.log(T[1]/T[0]); print('front %-15s: energy factor %.3e at t=%.0e, %.3e at t=%.0e, mean power %.3f%s' % (name, E[0], T[0], E[1], T[1], sl, '' if law is None else ' (law %.3f)' % law)); bad += (law is not None and abs(sl-law) > .02) or sl < 1
# 14, 15: particles and light in a steady bubble: conserved H = E + p.(b - v); E' for exits <= (1+v)/(1-v) E; matter at rest stays at rest
F = lambda r: np.exp(-r**4)
def b(q, v): r = np.sqrt((q**2).sum(1)); return np.stack([v*F(r), 0*r, 0*r], 1)
def rhs(q, p, m, v):
    E = np.sqrt(m*m+(p*p).sum(1)); r = np.sqrt((q**2).sum(1)); db = (-4*r**2*F(r)*v)[:, None]*q; vel = p/np.maximum(E, 1e-300)[:, None]+b(q, v); vel[:, 0] -= v; return vel, -p[:, :1]*db
for v in (.5, .9):
    N = 3000; u = rng.normal(size=(N, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; tgt = rng.uniform(-1, 1, (N, 3)); w = u.copy(); w[:, 0] -= v; q = tgt-w*8/np.linalg.norm(w, axis=1)[:, None]; p = u.copy(); H0 = 1-v*p[:, 0]; dt = .01
    for j in range(4000 if v < .8 else 20000):
        k1, l1 = rhs(q, p, 0., v); k2, l2 = rhs(q+dt*k1/2, p+dt*l1/2, 0., v); k3, l3 = rhs(q+dt*k2/2, p+dt*l2/2, 0., v); k4, l4 = rhs(q+dt*k3, p+dt*l3, 0., v); mv = (np.sqrt((q**2).sum(1)) < 12)[:, None]; q = q+mv*dt*(k1+2*k2+2*k3+k4)/6; p = p+mv*dt*(l1+2*l2+2*l3+l4)/6
    out = np.sqrt((q**2).sum(1)) > 3; E = np.linalg.norm(p, axis=1); err = abs(E-v*p[:, 0]-H0)[out].max(); print('bubble v=%.1f: %d of %d light rays out; energy factor %.3f to %.3f, limit %.3f; error of the conserved quantity %.1e' % (v, out.sum(), N, E[out].min(), E[out].max(), (1+v)/(1-v), err)); bad += E[out].max() > (1+v)/(1-v)+1e-6 or err > 1e-5
# cabin: flat top profile f=1 for r<1, any speed; light that enters the cabin has energy <= (1+v) E. Gas with a small temperature
S5 = lambda s: np.where(s <= 0, 1., np.where(s >= 1, 0., 1-s**3*(10-15*s+6*s*s))); dS = lambda s: np.where((s <= 0) | (s >= 1), 0., -30*s*s*(1-s)**2)
def rh2(q, p, m, v):
    E = np.sqrt(m*m+(p*p).sum(1)); r = np.sqrt((q**2).sum(1))+1e-12; vel = p/E[:, None]; vel[:, 0] += v*S5(r-1)-v; return vel, -p[:, :1]*(v*dS(r-1)/r)[:, None]*q
for m, v in ((0., .9), (0., 2.), (0., 3.), (1., .9)):
    N = 4000; u = rng.normal(size=(N, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; p = u*(1. if m == 0 else 3e-3); w = p/np.sqrt(m*m+(p*p).sum(1))[:, None]; w[:, 0] -= v; q = rng.uniform(-1, 1, (N, 3)); q -= w*(3+4/np.linalg.norm(w, axis=1))[:, None]/np.maximum(np.linalg.norm(w, axis=1), .3)[:, None]; ok = np.sqrt((q**2).sum(1)) > 2; q, p = q[ok], p[ok]; E0 = np.sqrt(m*m+(p*p).sum(1)); H0 = E0-v*p[:, 0]; best = np.zeros(len(q)); dt = .01
    for k in range(3000):
        k1, l1 = rh2(q, p, m, v); k2, l2 = rh2(q+dt*k1/2, p+dt*l1/2, m, v); k3, l3 = rh2(q+dt*k2/2, p+dt*l2/2, m, v); k4, l4 = rh2(q+dt*k3, p+dt*l3, m, v); mv = ((q**2).sum(1) < 200)[:, None]; q = q+mv*dt*(k1+2*k2+2*k3+k4)/6; p = p+mv*dt*(l1+2*l2+2*l3+l4)/6; E = np.sqrt(m*m+(p*p).sum(1)); inn = (q**2).sum(1) < .98; best = np.where(inn, np.maximum(best, E if m == 0 else (E-m)/3e-3), best)
    n = (best > 0).sum(); lim = 1+v if m == 0 else v+1.5e-3
    print('cabin, v=%.1f, %s: %d particles enter; largest cabin %s = %.4f, limit %.4f' % (v, 'light' if m == 0 else 'gas with momentum 0.003 m', n, 'energy factor' if m == 0 else 'kinetic energy / initial momentum', best.max(), lim)); bad += n < 50 or best.max() > lim*1.002 or best.max() < .85*lim
print('e:', 'FAIL' if bad else 'PASS'); sys.exit(int(bad > 0))
