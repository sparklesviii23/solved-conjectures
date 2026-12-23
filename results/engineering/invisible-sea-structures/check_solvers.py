"""The solvers agree with each other: rings (mode matching) against finite elements, circle (multipoles) against a boundary integral equation, and against published values."""
import numpy as np; from rings import solve; from fem import Fem; from circle import multipole, bem
rng = np.random.default_rng(1); ok = True; worst = 0
for i in range(6):
    r = np.cumsum(rng.uniform(.5, 1., rng.integers(1, 4))); ri = [(float(a), float(b)) for a, b in zip(r, rng.uniform(.2, 1.8, len(r)))]; K = float(rng.uniform(.5, 2.5)); n = int(rng.integers(0, 4))
    m = [np.arctan(float(solve(ri, 1., K, n, M=M))) for M in (40, 80)]; ex = m[1]+(m[1]-m[0])/1.5; f = np.arctan(Fem(ri, 1., K, n).tan()); e = abs((ex-f+np.pi/2)%np.pi-np.pi/2); worst = max(worst, e)
    print('  rings', [(round(a, 2), round(b, 2)) for a, b in ri], 'K', round(K, 2), 'n', n, 'phase', round(f, 6), 'difference', f'{e:.1e}')
print('PASS' if worst < 3e-3 else 'FAIL', 'mode matching and finite elements agree', f'{worst:.1e}')
s = Fem([(1., .1)], 1., 2., 1, p=5, lev=3); i, j = s.index(), s.index(True); print('PASS' if i == j else 'FAIL', 'number of negative directions: factorization', i, 'eigenvalues', j)
d = max(max(abs(multipole(K, a)-bem(K, a)[1]), abs(bem(K, a)[0])) for K, a in ((.3, .5), (1., .8), (3., .95), (2., .99))); print('PASS' if d < 1e-9 else 'FAIL', 'circle: two methods agree, and R = 0', f'{d:.1e}')
p = [np.angle(multipole(1.5*k, 1/1.5)) for k in (.57, 1.38)]; print('PASS' if abs(p[0]-.93) < .006 and abs(p[1]-.72) < .006 else 'FAIL', 'circle: phases 0.93 and 0.72 of Linton (2011)', np.round(p, 3))
