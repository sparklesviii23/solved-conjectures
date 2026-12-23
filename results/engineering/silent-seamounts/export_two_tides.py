"""Writes the two-tide seabeds as tables: r, depth, slope (silent), depth (plain flank), lengths in km."""
from build_two_tides import *
for case in 'ce':
    F = flank(case); c = np.load('two_tides_%s.npy' % case); d, g = F.table(np.vstack([c, 0 * c]), 2000); r = np.linspace(F.r0, F.r1, d.shape[0])
    np.savetxt('seabed_M2_S2_%s.csv' % case, np.c_[r, d[:, 0], g[:, 0], d[:, 1]], delimiter=',', fmt='%.10e', header='f=%g 1/s; %s; flat top depth %g for r<=%g; sea floor depth %g for r>=%g; columns r_km,depth_km,slope,plain_depth_km' % (f, {'c': 'N=1e-3 1/s', 'e': 'N=3e-3 exp(z/2 km) 1/s'}[case], F.top, F.r0, F.floor, F.r1))
