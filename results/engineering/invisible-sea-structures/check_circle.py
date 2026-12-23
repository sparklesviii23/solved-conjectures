"""Theorem 4: radii for which a submerged circle in deep water is exactly invisible (T = 1), and the threshold K s = 1/8. Unit: depth of the centre = 1. Argument: 'radii' or 'threshold'."""
import sys, numpy as np; from scipy.optimize import brentq; from scipy.integrate import solve_ivp; from circle import bem, multipole
if sys.argv[1] == 'radii':
    ok = True; tot = 0
    for K, gm, ng, want in ((1., 2e-3, 24, 1), (2., 2e-3, 24, 1), (4., 1.6e-3, 34, 2), (8., 3e-3, 40, 2)):
        g = np.geomspace(.5, gm, ng); p = np.unwrap([np.angle(bem(K, 1-x)[1]) for x in g]); out = []
        for j in range(1, 3):
            i = np.where((p[:-1] < 2*np.pi*j) & (p[1:] >= 2*np.pi*j))[0]
            if len(i): i = i[0]; out.append(np.exp(brentq(lambda x: np.angle(bem(K, 1-np.exp(x))[1]), np.log(g[i+1]), np.log(g[i]), xtol=1e-13)))
        for x in out:
            R, T = bem(K, 1-x); m = abs(multipole(K, 1-x)-1) if x > .008 else 0; ok &= max(abs(R), abs(T-1), m) < 1e-8
            print(f'  K s = {K}: radius/depth {1-x:.9f}, |R| {abs(R):.0e}, |T-1| {abs(T-1):.0e}'+(f', multipoles |T-1| {m:.0e}' if x > .008 else ''), flush=True)
        ok &= len(out) == want
    print('PASS' if ok else 'FAIL', 'exactly invisible circles, first and second radius of the sequence')
else:
    ok = True
    for K in (.05, .1, .125, 1., 2., 4.):
        g = np.geomspace(1e-2, 6e-4, 8); p = np.unwrap([np.angle(bem(K, 1-x)[1]) for x in g]); sl = np.diff(p)/np.diff(np.log(1/g)); th = np.sqrt(max(2*K-.25, 0)); ok &= abs(sl[-1]-th) < .15 if K > .125 else 0 < sl[-1] < sl[0] < .1 and p[-1] < 1
        print(f'  K s = {K}: phase per unit of ln(1/gap) {sl[0]:.3f} ... {sl[-1]:.3f}, limit in theory {th:.3f}, last phase {p[-1]:.3f}', flush=True)
    print('PASS' if ok else 'FAIL', 'phase of the circle: growth rate sqrt(2Ks-1/4) for K s > 1/8, small phase for K s <= 1/8')
    ok = True                                                    # negative directions of int q |w'|^2 - K |w|^2, w even, zero at x = a: zeros of the solution of (q w')' + K w = 0 (Pruefer angle)
    def count(K, gap):
        a = 1-gap; q = lambda x: gap+a*(1-np.sqrt(1-(x/a)**2)); f = lambda t, th: [(np.cos(th[0])**2/q(np.exp(t))+K*np.sin(th[0])**2)*np.exp(t)]; t0 = np.log(gap*1e-3); return int(solve_ivp(f, (t0, np.log(a*(1-1e-12))), [np.pi/2], rtol=1e-9, atol=1e-10, method='LSODA').y[0, -1]//np.pi)
    for K in (.05, .1, .125, .5, 1., 2.):
        n = [count(K, 10.**-e) for e in (2, 4, 6, 8, 10)]; ok &= n == sorted(n) and (n[-1] == 0 if K <= .125 else n[-1] >= 3); print(f'  K s = {K}: number of negative directions for the gaps 1e-2 ... 1e-10:', n)
    print('PASS' if ok else 'FAIL', 'the number of negative directions grows without limit only for K s > 1/8')
