"""Full radiation problem (inner modes, outgoing waves) for one stored seamount and for the plain flank, or the response to small changes.
usage: check_radiation.py CASE | changes"""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from radiate import outgoing
def power(T, col, F, H, n, st, nin, nm, warp=lambda r, d: d):
    sp = CubicSpline(T[:, 0], warp(T[:, 0], T[:, col])); x = np.linspace(T[0, 0], T[-1, 0], 2 * st + 1); r = outgoing(sp(x), sp(x, 1), T[0, 0], T[-1, 0], F, H, n=n, nin=nin, nm=nm); return np.array([r[0][1], r[1][1]]), r
if sys.argv[1] != 'changes':
    i = int(sys.argv[1]); T = np.loadtxt('seabed_%d.csv' % i, delimiter=','); hd = open('seabed_%d.csv' % i).readline(); F = float(hd.split('F=')[1].split(';')[0]); H = float(hd.split('floor depth ')[1].split(' ')[0]); W = T[-1, 0] - T[0, 0]
    b, r = power(T, 1, F, H, 66, int(2600 * W), 16, 30); p, _ = power(T, 3, F, H, 30, int(560 * W), 8, 14); d = np.array([(np.abs(q[0][:18]) ** 2).sum() for q in r])
    print('%s case %d (F=%g, H=%g): power in modes 1-30, silent %.1e %.1e, plain %.1e %.1e, ratio %.1e; in the cancelled modes 1-18 ratio %.0e; waves over the flat top %.0e' % ('PASS' if (b / p).max() < 1e-6 and (d / p).max() < 1e-9 else 'FAIL', i, F, H, *b, *p, (b / p).max(), (d / p).max(), max(abs(q[2][1:]).max() for q in r)))
    sys.exit()
T = np.loadtxt('seabed_1.csv', delimiter=','); W = T[-1, 0] - T[0, 0]; a = (30, int(560 * W), 8, 14); b0 = power(T, 1, .5, 1.6, *a)[0].sum(); pl = power(T, 3, .5, 1.6, *a)[0].sum()
b1 = power(T, 1, .5, 1.6, *a, warp=lambda r, d: d - .016 * np.exp(-((r - 4.5) / .5) ** 2))[0].sum()
print('%s the solver sees small changes: a bump of 1%% of the depth on the flank raises the power from %.0e to %.0e' % ('PASS' if b1 > 1e3 * b0 else 'FAIL', b0, b1))
q = {}
for sc in (.956, .99, 1.01):                       # all scaled depths times sc: another frequency.  0.956 is S2 instead of M2 at latitude 29 degrees
    sp = CubicSpline(T[:, 0], T[:, 1] * sc); x = np.linspace(T[0, 0], T[-1, 0], 2 * a[1] + 1); r = outgoing(sp(x), sp(x, 1), T[0, 0], T[-1, 0], .5, 1.6 * sc, h=sc, n=30, nin=8, nm=14); q[sc] = r[0][1] + r[1][1]
print('%s other frequency: power relative to the plain flank %s for the depth scales 0.956 (S2), 0.99, 1.01' % ('PASS' if q[.956] > 1e3 * b0 and q[.956] < .1 * pl else 'FAIL', ' '.join('%.0e' % (v / pl) for v in q.values())))
f = {F: power(T, 1, F, 1.6, *a)[0].sum() / power(T, 3, F, 1.6, *a)[0].sum() for F in (0., .25, .75, .9)}
print('%s other rotation rate at the same scaled depth (design value F = 0.5): silent/plain power %s for F = 0, 0.25, 0.75, 0.9' % ('PASS' if max(f.values()) < 1e-5 else 'FAIL', ' '.join('%.0e' % v for v in f.values())))
