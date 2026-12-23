"""Convergence of the wave field of each stored seamount with finer grids and more modes, next to a plain flank of the same height.  usage: check_design.py CASE"""
import sys, numpy as np
from design import Mountain
from flank import S
from march import march, modes
i = int(sys.argv[1]); d = np.load('mountain_%d.npz' % i); R, H, F, c = float(d['R']), float(d['H']), float(d['F']), d['c']; M = Mountain(R, H, F, nm=18); nm = 24
out = []
for n, per in ((52, 1600), (66, 2500)):
    q, c1, c2 = M.residual(c, n=n, steps=int(per * (M.x1 - M.x0)), nm=nm); out.append(abs(q[0]).reshape(4, nm).max(0))
st = int(750 * (M.x1 - M.x0)); x = np.linspace(M.x0, M.x1, 2 * st + 1); u = (x - M.x0) / (M.x1 - M.x0); dep = 1 + (H - 1) * S(u); sl = np.gradient(dep, x)
P, A, B, z = march((np.c_[dep, dep], np.c_[sl, sl]), R + M.x0, R + M.x1, np.array([1., -1.]), F, 36, st); a, da = modes(P, A, z, nm); c1p = (a[:, 0] / (R + M.x1) + da[:, 0]) / 2
k = np.arange(1, nm + 1) * np.pi / H; pl = np.hypot(a[:, 1:], da[:, 1:] / k) / (c1p * H)[:, None]; Pw = lambda q: (k / k[0] * q ** 2).sum()
q2 = q[0].reshape(4, nm); ps = Pw(np.hypot(q2[0], q2[1])) + Pw(np.hypot(q2[2], q2[3])); pp = Pw(pl[0]) + Pw(pl[1])
print('case %d R=%g H=%g F=%g: largest wave amplitude, silent flank %.1e (grid 1) %.1e (grid 2); plain flank %.1e; power ratio silent/plain %.1e; c1 %.4f %.4f' % (i, R, H, F, out[0].max(), out[1].max(), pl.max(), ps / pp, c1[0], c1[1]))
print('%s waves below 1e-7 in modes 1-18 and below 2e-6 in modes 19-24' % ('PASS' if out[1][:18].max() < 1e-7 and out[1].max() < 2e-6 else 'FAIL')); print('   by mode', ' '.join('%.0e' % v for v in out[1]))
