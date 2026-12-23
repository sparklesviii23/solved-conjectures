"""Writes the seabeds as tables: r, depth, slope (silent), depth (plain flank: a smooth step of the same height and width)."""
import numpy as np
from scipy.interpolate import CubicSpline
from design import Mountain
from flank import S
for i in range(5):
    d = np.load('mountain_%d.npz' % i); M = Mountain(float(d['R']), float(d['H']), float(d['F']), nm=int(d['nm'])); x, dep = M.curve(d['c']); sp = CubicSpline(x, dep)
    r = np.linspace(M.x0, M.x1, 4001); plain = 1 + (M.H - 1) * S((r - M.x0) / (M.x1 - M.x0))
    np.savetxt('seabed_%d.csv' % i, np.c_[r + M.R, sp(r), sp(r, 1), plain], delimiter=',', fmt='%.14e', header='F=%g; flat top depth 1 for r<=%.6f; sea floor depth %g for r>=%.6f; columns r,depth,slope,plain_depth' % (M.F, M.R + M.x0, M.H, M.R + M.x1))
