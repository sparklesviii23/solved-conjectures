"""The stored seamounts in the second solver (galerkin.py).  usage: check_galerkin.py CASE [number of vertical elements]"""
import sys; from galerkin import *
from scipy.interpolate import CubicSpline
from radiate import outgoing
i = int(sys.argv[1]); J = int(sys.argv[2]) if len(sys.argv) > 2 else 56 if i in (0, 4) else 44; F, r, h, sl, pl, ro = load(i); H = h[-1]; good = True
for k, m in enumerate((1, -1)):
    A = solve(Bed(r, h), F, m, J, 1e-11, 'spl'); B = solve(Bed(r, pl), F, m, 24, 1e-11, 'spl'); st = int(560 * (r[-1] - r[0])); x = np.linspace(r[0], r[-1], 2 * st + 1); sp = CubicSpline(r, pl)
    p = outgoing(sp(x), sp(x, 1), r[0], r[-1], F, H, n=30, nin=8, nm=14)[k][1] * H / np.pi; q = A['Ptot'] / B['Ptot']; d = abs(p / B['Ptot'] - 1); ok = q < 1e-6 and d < 1e-3; c = abs(A['c'])
    print('%s case %d s=%+d second solver: power silent %.1e, plain %.5e (first solver %.5e), ratio silent/plain %.0e; largest amplitude in modes 1-15 %.0e, in all modes %.0e' % ('PASS' if ok else 'FAIL', i, m, A['Ptot'], B['Ptot'], p, q, c[:15].max(), c.max()), flush=True)
