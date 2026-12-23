"""Test of Result D: for a steep body edge (thickness ~ d^p, p < 1) no trench/body ratio can balance high modes.
Pi_n/S (see check_trench.py) must become negative for each fixed ratio when n grows; for p = 1.5 it stays positive.
Also checks e(phi) = -pi k0^2 a^2 I and the post coefficients of Result F."""
import sys
import numpy as np
from multiprocessing import Pool
from scipy.special import jvp, yvp
from check_trench import solve


def f(args):
    n, p, ratio, lev, q = args
    R, a, S = solve(n, p, .1, ratio, levels=lev, q=q)
    return (R-a)/S


if __name__ == '__main__':
    ok = True; ns, cases = [5, 20, 40, 80], [(.6, 2.), (.6, 4.), (.8, 2.), (1.5, 2.), (1.5, 4.)]
    jobs = [(n, p, x, 9, 6) for p, x in cases for n in ns]+[(80, p, x, 11, 8) for p, x in cases]
    with Pool(4) as pool: out = dict(zip(jobs, pool.map(f, jobs[::-1], chunksize=1)[::-1]))
    for p, x in cases:
        print('p=%.1f trench/body=%.0f  Pi/S for n=%s: %s   finer mesh n=80: %.5f' % (p, x, ns, ' '.join('%9.5f' % out[n, p, x, 9, 6] for n in ns), out[80, p, x, 11, 8]))
        v = [out[n, p, x, 9, 6] for n in ns]; ok &= abs(v[-1]/out[80, p, x, 11, 8]-1) < .02 and (v[-1] < 0 and all(b < a for a, b in zip(v, v[1:])) if p < 1 else min(v) > 0)
    for a in (.1, .03, .01):
        q0 = jvp(0, a)/yvp(0, a); q2 = jvp(2, a)/yvp(2, a)
        print('a=%.2f  e(phi)/(-pi a^2 I) from l=0: %.5f   from l=2, relative: %.1e' % (a, 4*q0/(-np.pi*a*a), abs(q2/q0)))
        ok &= abs(4*q0/(-np.pi*a*a)-1) < 2*a*a*(1+abs(np.log(a))) and abs(q2/q0) < a*a
    print('PASS' if ok else 'FAIL'); sys.exit(not ok)
