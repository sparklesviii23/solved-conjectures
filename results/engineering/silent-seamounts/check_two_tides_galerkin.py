"""The two-tide seabed for constant N (case c) in the second solver (galerkin.py).  usage: check_two_tides_galerkin.py M2|S2 [number of vertical elements]"""
import sys; from galerkin import *
name = sys.argv[1]; J = int(sys.argv[2]) if len(sys.argv) > 2 else 40; f, N, w = 7.0263e-5, 1e-3, {'M2': 1.40519e-4, 'S2': 1.45444e-4}[name]
T = np.loadtxt('seabed_M2_S2_c.csv', delimiter=','); c = np.sqrt((N ** 2 - w ** 2) / (w ** 2 - f ** 2)); u = c * T[0, 1]; r, h, pl = T[:, 0] / u, T[:, 1] * c / u, T[:, 3] * c / u          # unit of length: scaled depth of the top
for s in (1, -1):
    A = solve(Bed(r, h), f / w, s, J, 1e-11, 'spl'); B = solve(Bed(r, pl), f / w, s, 24, 1e-11, 'spl'); q = A['Ptot'] / B['Ptot']; a, b = abs(A['c']), abs(B['c'])
    print('%s %s s=%+d second solver: ratio of the power silent/plain %.1e; largest amplitude silent, modes 1-8: %.0e, all modes %.1e; plain %.1e' % ('PASS' if q < 1e-5 else 'FAIL', name, s, q, a[:8].max(), a.max(), b.max()), flush=True)
