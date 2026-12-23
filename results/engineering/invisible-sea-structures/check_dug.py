"""Dug beds. Theorem 1(c): a circular pit is transparent to the mode n only if k0 R > j_{n,1}. Theorem 3(a): the transparent radii form an infinite sequence, with the distance pi/(k0-k_t) in the limit. A ring moat shows that holes must be counted in the area."""
import numpy as np; from scipy.special import jn_zeros; from scipy.optimize import brentq; from rings import solve, roots
ok = True; near = []; found = 0; conv = 0
for K, t in ((.01, 4.), (.01, 30.), (.01, 300.), (.3, 3.), (1.5, 2.)):
    k0 = roots(K, 1., 0)[0]
    for n in (0, 1, 2):
        j = jn_zeros(n, 1)[0]; x = np.linspace(.3, 3*j+4, 160); f = lambda y: float(solve([(y/k0, t)], 1., K, n, M=14)); p = np.arctan([f(y) for y in x]); p = p[0]+np.r_[0, np.cumsum((np.diff(p)+np.pi/2) % np.pi-np.pi/2)]
        i = np.where(p < -np.pi)[0]
        if len(i):
            y = brentq(f, x[i[0]-1], x[i[0]]); old = y                                         # a deep pit needs many vertical modes: refine until M = 2 t
            for M in sorted({40, 80, int(t), int(2*t)}):
                if M >= 40: fm = lambda y: float(solve([(y/k0, t)], 1., K, n, M=M)); old, y = y, brentq(fm, y-.02, y+.15)
            found += 1; conv = max(conv, abs(y-old)/y); ok &= y > j; near += [y/j] if t == 300. and n else []; print(f'  K h = {K}, pit depth {t}, n = {n}: first transparent k0 R = {y:.4f} > j = {j:.4f}, change at the last refinement {abs(y-old):.0e}')
        else: ok &= p.min() > -np.pi; print(f'  K h = {K}, pit depth {t}, n = {n}: none up to k0 R = {x[-1]:.1f} (smallest phase / 180 deg: {p.min()/np.pi:.3f})')
print('PASS' if ok and found == 12 and max(near) < 1.1 and conv < 1e-3 else 'FAIL', f'{found} transparent pits, all above the bound; a deep pit comes near it:', np.round(near, 4))
K, t = .01, 4.; k0, kt = roots(K, 1., 0)[0], roots(K, t, 0)[0]; ok = True
for n in (0, 1, 3):
    x = np.linspace(1., 60., 500); f = lambda y: float(solve([(y/k0, t)], 1., K, n, M=30)); p = np.arctan([f(y) for y in x]); p = p[0]+np.r_[0, np.cumsum((np.diff(p)+np.pi/2) % np.pi-np.pi/2)]
    y = [brentq(f, x[i], x[i+1]) for m in range(1, 9) for i in np.where((p[:-1] > -np.pi*m) & (p[1:] <= -np.pi*m))[0][:1]]; d = np.diff(y)[-1]; ok &= len(y) == 8 and abs(d*(1-kt/k0)/np.pi-1) < .01
    print(f'  pit depth {t}, n = {n}: transparent k0 R =', np.round(y, 3), f'last distance {d:.4f}, theory {np.pi/(1-kt/k0):.4f}')
print('PASS' if ok else 'FAIL', 'sequence of transparent pits (Theorem 3a)')
K = .01*np.tanh(.01); w = 60.; f = lambda R, M=60: float(solve([(R-w, 1.), (R, 400.)], 1., K, 1, M=M)); g = np.linspace(385, 410, 26); v = np.array([f(R) for R in g]); i = [i for i in range(25) if v[i]*v[i+1] < 0 and abs(v[i])+abs(v[i+1]) < 5]
R = brentq(f, g[i[0]], g[i[0]+1]); f2 = lambda R: f(R, 400); R = brentq(f2, R-.5, R+4., xtol=1e-6); k = roots(K, 1., 0)[0]; lam = 2*np.pi/k; dug, full = np.pi*(R**2-(R-w)**2)/lam**2, np.pi*R**2/lam**2; e = abs(f2(R))
print('PASS' if e < 1e-6 and dug < .46 < full and abs(f(R, 250)) < .005 else 'FAIL', f'ring moat, transparent to n = 1 at outer radius {R:.3f}: dug area {dug:.3f}, area with the hole {full:.3f} square wavelengths, |tan(phase)| with 400 and 250 modes {e:.0e} {abs(f(R, 250)):.0e}')
