"""Checks for NONLINEAR.md.  Prints PASS/FAIL lines.  Run: python check_nonlinear.py (about one minute).
Unit of length: top depth in the scaled coordinate t1.  Unit of time: 1/w.  Current u = U/(w L)."""
import os, sys, time
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'): os.environ.setdefault(v, '3')
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); T0 = time.time()
import numpy as np, sympy as sy
from scipy.interpolate import make_interp_spline
from scipy.special import j0, j1
from harmonic import *
from weakform import Weak
bad = 0


def ok(name, val, tol):
    global bad; good = bool(val < tol); bad += not good; print('%s  %-88s %.1e < %.0e' % ('PASS' if good else 'FAIL', name, val, tol), flush=True)


NU = 1e-3 / 1.40519e-4; FC = {0: .5, 1: .5, 2: .9, 3: .5, 4: .5}; par = Par(.5, NU)
def table(i, silent):
    T = np.loadtxt(os.path.join(here, '..', 'seabed_%d.csv' % i), delimiter=','); r0, r1 = T[0, 0], T[-1, 0]
    a, b = spline(T[:, 0], T[:, 1], T[:, 2]) if silent else (make_interp_spline(T[:, 0], T[:, 3], k=5), None); b = b or (lambda r: a(r, 1))
    return r0, r1, lambda r: (a(np.clip(r, r0, r1)), np.where((r > r0) & (r < r1), b(np.clip(r, r0, r1)), 0.))
def solveA(i, silent, steps, n, nin, npair=6, ext=0., lamb=True):
    p = Par(FC[i], NU); r0, r1, f = table(i, silent); r1 += ext; bed = f(np.linspace(r0, r1, 2 * steps + 1)); lin = linear(p, bed, r0, r1, n, nin, nin)
    return p, bed, r0, r1, lin, second(p, bed, r0, r1, lin, n, nin, nin, 0 if silent else npair, lamb)
def solveB(i, silent, ne, p, q, nm, lamb=True):
    r0, r1, f = table(i, silent); ed = np.r_[np.linspace(0, r0, max(2, int(np.ceil(r0 * ne / (r1 - r0))) + 1)), np.linspace(r0, r1, ne + 1)[1:]]
    W = Weak(Par(FC[i], NU), f, ed, p, q, nm); fst = W.first(); return fst, W.second(fst, lamb)
SM = lambda S: np.array([(abs(z['amp'][1:11]) ** 2).sum() for z in S])

# 1. the elimination, with sympy ------------------------------------------------------------------------------------------
x, y, z, T = sy.symbols('x y z T', real=True); N, f, w = sy.Rational(7), sy.Rational(1, 2), sy.Integer(1); s = 2 * w; I = sy.I
g = lambda k: sy.exp(k * x) * sy.sin((k + 1) * y) * sy.cos(z * k + k) + x * y * z * k
p2, M1, M2, M3, B = g(1), g(2), g(3), g(4) * z, g(5) * z; F2 = f / s; d = sy.diff
G1, G2 = d(p2, x) + M1, d(p2, y) + M2; k = -I * s / (s**2 - f**2); u2, v2 = k * (G1 + I * F2 * G2), k * (G2 - I * F2 * G1); w2 = I * s / (N**2 - s**2) * (d(p2, z) + M3 + I * B / s); b2 = (N**2 * w2 + B) / (I * s)
mu2 = (s**2 - f**2) / (N**2 - s**2); eqS = d(p2, x, 2) + d(p2, y, 2) - mu2 * d(p2, z, 2) + d(M1, x) + d(M2, y) + I * F2 * (d(M2, x) - d(M1, y)) - mu2 * d(M3 + I * B / s, z)
res = [-I * s * u2 - f * v2 + G1, -I * s * v2 + f * u2 + G2, -I * s * w2 + d(p2, z) - b2 + M3, d(u2, x) + d(v2, y) + d(w2, z) - k * eqS]
pt = {x: .3, y: -.7, z: -.4}; ok('elimination: momentum, buoyancy, continuity give the 2w equation (sympy)', max(abs(complex(e.subs(pt).evalf())) for e in res), 1e-12)
# exact nonlinear solution: uniform tide + plane internal wave in the moving frame
kx, ky = sy.Rational(3), sy.Rational(-2); kz = sy.sqrt((kx**2 + ky**2) * (N**2 - w**2) / (w**2 - f**2)); e = sy.Symbol('e'); a = [sy.Rational(1, 3) + I / 5, -I / 4 + sy.Rational(1, 7)]
E = sy.exp(I * (kx * x + ky * y + kz * z)); k1 = -I * w / (w**2 - f**2); uh = [k1 * (I * kx + I * f * I * ky), k1 * (I * ky - I * f * I * kx)]; wh = I * w / (N**2 - w**2) * I * kz; bh = N**2 * wh / (I * w)
Uh = [k1 * (a[0] + I * f * a[1]), k1 * (a[1] - I * f * a[0])]; X = [sy.re(I * U * sy.exp(-I * T)) for U in Uh]; ph = kx * (x - e * X[0]) + ky * (y - e * X[1]) + kz * z - T
R = lambda c: sy.re(c) * sy.cos(ph) - sy.im(c) * sy.sin(ph); Re = lambda c: sy.re(c * sy.exp(-I * T)); u, v, ww, b, p = e * Re(Uh[0]) + e * R(uh[0]), e * Re(Uh[1]) + e * R(uh[1]), e * R(wh), e * R(bh), e * (Re(a[0]) * x + Re(a[1]) * y) + e * R(sy.Integer(1))
D = lambda q: d(q, T) + u * d(q, x) + v * d(q, y) + ww * d(q, z)
ex = [D(u) - f * v + d(p, x), D(v) + f * u + d(p, y), D(ww) + d(p, z) - b, D(b) + N**2 * ww, d(u, x) + d(v, y) + d(ww, z)]; pt = {x: .3, y: .7, z: -.4, T: .9, e: .3}
ok('tide + plane wave in the moving frame solves the full nonlinear equations (sympy)', max(abs(float(sy.N(q.subs(pt)))) for q in ex), 1e-12)
adv = lambda q: sy.Rational(1, 2) * (Uh[0] * I * kx + Uh[1] * I * ky) * q * E; P2 = -sy.Rational(1, 2) * (I * Uh[0] * I * kx + I * Uh[1] * I * ky) * E
m1, m2, m3, bb = adv(uh[0]), adv(uh[1]), adv(wh), adv(bh)
eq = d(P2, x, 2) + d(P2, y, 2) - mu2 * d(P2, z, 2) + d(m1, x) + d(m2, y) + I * F2 * (d(m2, x) - d(m1, y)) - mu2 * d(m3 + I * bb / s, z)
ok('its part of order eps^2 at 2w solves the derived equation (sympy)', abs(complex(sy.N(eq.subs(pt)))), 1e-12)

# 2. sources against finite differences of real fields in Cartesian coordinates ---------------------------------------------
rng = np.random.default_rng(1); dp, al = 1.3, {1: .7 + .4j, -1: -.3 + .8j}; cf = {1: [1, .5 - .2j, .3j], -1: [1, -.4, .2 + .1j]}
def comp(s, r, xx): return [sum(q) for q in zip(*[mode_flow(par, s, np.array([[r]]), np.array([xx]), dp, n, (cf[s][0], .3) if n == 0 else cf[s][n], 'J') for n in range(3)])]
def real(X, T):
    r, th = np.hypot(X[0], X[1]), np.arctan2(X[1], X[0]); q = sum(al[s] * comp(s, r, -X[2] / par.mu1 / dp)[0][:, 0, 0] * np.exp(1j * (s * th - T)) for s in al).real; c, sn = np.cos(th), np.sin(th)
    return np.array([q[0] * c - q[1] * sn, q[0] * sn + q[1] * c, q[2], q[3]])
err = 0
for _ in range(3):
    X = np.r_[rng.uniform(.5, 1.2, 2), -rng.uniform(.2, .9) * par.mu1]; r, th = np.hypot(*X[:2]), np.arctan2(X[1], X[0]); acc = np.zeros(4, complex)
    for T1 in np.arange(8) * np.pi / 4:
        v0 = real(X, T1); acc += sum(v0[k] * (real(X + h, T1) - real(X - h, T1)) / 2e-4 for k, h in enumerate(np.eye(3) * 1e-4)) * np.exp(2j * T1) / 4
    fl = {s: comp(s, r, -X[2] / par.mu1 / dp) for s in al}; q = sum(al[a_] * al[b_] * source(a_, fl[a_], b_, fl[b_], r)[:, 0, 0] * np.exp(1j * (a_ + b_) * th) for a_, b_ in PAIRS)
    c, sn = np.cos(th), np.sin(th); err = max(err, abs(np.array([q[0] * c - q[1] * sn, q[0] * sn + q[1] * c, q[2], q[3]]) - acc).max() / abs(acc).max())
ok('sources at 2w equal finite differences of the real Cartesian fields (m = 2, 0, -2)', err, 1e-5)

# 3. steady part: M0 - f z x u_Stokes has no circulation ----------------------------------------------------------------------
def steady(a_, b_, r):
    Xa, Yb = comp(a_, r, .37), [q.conj() for q in comp(b_, r, .37)]; iX, iY = [1j * q for q in Xa], [(1j * q).conj() for q in comp(b_, r, .37)]
    M0 = .5 * (advect(a_, Xa, -b_, Yb, r) + advect(-b_, Yb, a_, Xa, r))[:, 0, 0]; uS = .5 * (advect(a_, iX, -b_, Yb, r) + advect(-b_, iY, a_, Xa, r))[:, 0, 0]
    return M0[0] + par.F * uS[1], M0[1] - par.F * uS[0], M0[3] - par.nu ** 2 * uS[2]
e0 = max(abs(steady(1, 1, r)[1].real) for r in (.7, 1.1)); h = 1e-4; r = .9; v = [steady(1, -1, q) for q in (r - h, r, r + h)]
ok('steady part, m = 0: no mean azimuthal force once the Stokes drift is removed', e0, 1e-12)
ok('steady part, m = 2: the horizontal curl vanishes; vertical balance N^2 w2 + B0 = 0', max(abs(((r + h) * v[2][1] - (r - h) * v[0][1]) / (2 * h) - 2j * v[1][0]) / r, abs(v[1][2])), 1e-6)

# 4. exact nonlinear flow u = (a r, O r, -2 a z) over the sloping bed depth = C/r^2 ----------------------------------------------
def exact(C, r, x, a1, a2):
    F, n2 = par.F, par.nu ** 2; t1 = -C / r ** 2 * x; zz = par.mu1 * t1; O1 = -1j * F * a1; be1 = 2j * n2 * a1; A1 = 1j * a1 + F * O1; B1 = be1 - 2j * a1
    O2 = (a1 * O1 + F * a2) / 2j; be2 = .5j * (a1 * be1 + 2 * n2 * a2); A2 = 2j * a2 - .5 * a1 ** 2 + .5 * O1 ** 2 + F * O2; B2 = be2 - 4j * a2 - 2 * a1 ** 2
    return (.5 * A1 * r * r + .5 * B1 * zz ** 2, A1 * r + 0 * zz, B1 * par.mu1 * zz), (.5 * A2 * r * r + .5 * B2 * zz ** 2, .5j * (4 - F * F) * a2 * r + 0 * zz, B2 * par.mu2 * zz)
r = np.linspace(3, 5, 1601); xc = cheb(16)[1]; f0, s0 = exact(9, 3., xc, .3 + .2j, .1 - .4j); f1, s1 = exact(9, 5., xc, .3 + .2j, .1 - .4j)
Y, _ = march2(par, (9 / r ** 2, -18 / r ** 3), 3., 5., [q[None] for q in f0], ([0], *[q[None] for q in s0]), [(0, 0)], 16, pairs=((0, 0),), m1=(0,))
ok('exact nonlinear flow over a sloping bed is reproduced to second order by solver A', max(abs(Y[3][0] - s1[0]).max() / abs(s1[0]).max(), abs(Y[4][0] - s1[1]).max() / abs(s1[1]).max()), 1e-5)

# 5. low topography: closed form of the text --------------------------------------------------------------------------------
def S(x): x = np.clip(x, 0, 1); q = lambda y: np.where(y > 0, np.exp(-1 / np.maximum(y, 1e-300)), 0.); return q(x) / (q(x) + q(1 - x))
gq, gw = np.polynomial.legendre.leggauss(300)
def closed(h0, H, n): K = n * np.pi * par.c / H; q = np.pi / (1j * H) * (4 - par.F ** 2) * (-1.) ** n * K ** 2 * h0(K); return np.array([.25 / (1 + par.F) ** 2 * q, -.5 / (1 - par.F ** 2) * q, .25 / (1 - par.F) ** 2 * q])
r0, r1, n = .1, 1.3, np.arange(1, 4); r = np.linspace(r0, r1, 2001); sh = lambda r: 1 - S((r - r0) / (r1 - r0)); dg = make_interp_spline(r, sh(r), k=5)(r, 1)
h0 = lambda k: sum((gw * (b_ - a_) / 2 * q * sh(q)) @ j0(np.outer(q, k)) for a_, b_ in ((0, r0), (r0, r1)) for q in [a_ + (b_ - a_) * (gq + 1) / 2])
A = []
for eta in (.01, .005, .0025): bed = (1 - eta * sh(r), -eta * dg); A.append(np.array([q['amp'][1:4] / eta for q in second(par, bed, r0, r1, linear(par, bed, r0, r1, 24, 8, 8), 24, 8, 8)]))
ok('low topography: 2w amplitudes (modes 1-3; m = 2, 0, -2; phase too) agree with the closed form', abs((A[0] - 6 * A[1] + 8 * A[2]) / 3 / closed(h0, 1., n) - 1).max(), 1e-3)

# 6. low topography that is silent at w only, and at w and 2w ------------------------------------------------------------------
rho = .6; a_ = rho * (gq + 1) / 2; wa = rho / 2 * gw * a_ * np.exp(1 - 1 / np.maximum(1 - (a_ / rho) ** 2, 1e-12)); q12, w12 = np.polynomial.legendre.leggauss(12); kq = (np.arange(150)[:, None] + (q12 + 1) / 2).ravel(); kw = np.tile(w12 / 2, 150)
for two in (0, 1):
    hh = lambda k: (j0(np.outer(k, a_)) @ wa) * np.sin(k) * (np.sin(k / par.c) if two else k); Rm = rho + 1 + two / par.c; r = np.linspace(.03, Rm, 2601); G = kw * kq * hh(kq); h = j0(np.outer(r, kq)) @ G; dh = -j1(np.outer(r, kq)) @ (G * kq); sc = abs(dh).max(); A = []
    for eta in (.02, .01): bed = (1 - eta * (h - h[-1]) / sc, -eta * dh / sc); lin = linear(par, bed, .03, Rm, 24, 8, 8); A.append((np.array([q['amp'][1:4] / eta for q in second(par, bed, .03, Rm, lin, 24, 8, 8)]), max(abs(q['wave'][:3]).max() for q in lin) / eta))
    ref = np.abs(closed(lambda k: hh(k) / sc, 1., n)).max(); ex = 2 * A[1][0] - A[0][0]
    if two: ok('low bed designed for w and 2w: the 2w amplitude per height vanishes with the height (ratio at half height)', abs(abs(A[1][0]).max() / abs(A[0][0]).max() - .5), .05)
    else: ok('low bed silent at w only: linear waves vanish faster than the height', A[1][1] / ref, 1e-3); ok('... and its 2w amplitude per height tends to the closed form, which is not zero', abs(ex - closed(lambda k: hh(k) / sc, 1., n)).max() / ref, 1e-2)

# 7. case 4: silent and ordinary seabed ------------------------------------------------------------------------------------------
p4, bed, r0, r1, lin, Ss = solveA(4, 1, 4500, 32, 12); As = SM(Ss); fl0, wk, fl1, big = energy(p4, bed, r0, r1, Ss, 32); fm = bed[0][-1] / p4.c / np.pi * np.array([(abs(q['amp'][1:]) ** 2).sum() for q in Ss])
ok('silent case 4: energy flux of the 2w waves equals the work of the sources', max(abs(wk + fl0 - fl1) / fl1), 5e-4); ok('... and equals the flux of the outgoing modes', max(abs(fm / fl1 - 1)), 1e-4)
A2 = SM(solveA(4, 1, 4000, 28, 10, lamb=False)[5]); ok('silent case 4: other grid and other form of the source (no Bernoulli pressure)', max(abs(A2 / As - 1)), 5e-3)
Bs = SM(solveB(4, 1, 90, 9, 30, 16)[1]); ok('silent case 4: solver B (weak form) gives the same power sums', max(abs(Bs / As - 1)), 2e-2)
_, _, _, _, lo, So = solveA(4, 0, 3500, 28, 10); Ao = SM(So); Lo = np.array([(abs(q['wave'][:10]) ** 2).sum() for q in lo]); fB, SB = solveB(4, 0, 60, 8, 18, 10)
ok('ordinary case 4: solver B, linear waves', max(abs(np.array([(abs(q[1]['wave']) ** 2).sum() for q in fB]) / Lo - 1)), 1e-4); ok('ordinary case 4: solver B, 2w waves', max(abs(SM(SB) / Ao - 1)), 3e-4)
Ax = SM(solveA(4, 0, 3700, 24, 8, ext=1.5)[5]); ok('ordinary case 4: result does not depend on the matching radius', max(abs(Ax / Ao - 1)), 3e-4)
ok('no trapped barotropic solution at 2w: smallest singular value of the matching matrix > 0.5', max(1 / q['smin'] for q in Ss + So), 2.)

# 8. numbers ------------------------------------------------------------------------------------------------------------------------
print('sums of |a|^2 (modes 1-10), case 4, unit tide gradient.  2w, m = 2, 0, -2: silent %s, ordinary %s;  w, s = 1, -1: ordinary %s' % (As.round(5), Ao.round(6), Lo.round(6)))
om, D, rh = 1.40519e-4, 4500., 1025.; L = D / (3 * p4.mu1); F = p4.F; pw = rh * D * om ** 3 * L ** 4
print('M2, N = 1e-3/s, depth 4.5 km: length unit %.2f km, w L = %.4f m/s; largest horizontal |u2| at 2w: %.2f u^2 (s=1), %.2f u^2 (s=-1)' % (L / 1e3, om * L, big[0] * (1 + F) ** 2, big[2] * (1 - F) ** 2))
for U in (.02, .05, .1):
    q = U / (om * L); out = []
    for al in ((q * (1 + F), 0), (0, q * (1 - F)), (q * (1 + F) / 2, q * (1 - F) / 2)):
        P1 = (al[0] ** 2 * Lo[0] + al[1] ** 2 * Lo[1]) / (1 - F * F); P2 = [2 / (4 - F * F) * (al[0] ** 4 * Z[0] + al[1] ** 4 * Z[2] + (al[0] * al[1]) ** 2 * Z[1]) for Z in (As, Ao)]
        out.append('%.3g MW, %.3g kW, %.3g kW, %.2e' % (pw * P1 / 1e6, pw * P2[0] / 1e3, pw * P2[1] / 1e3, P2[0] / P1))
    print('U = %2.0f cm/s (ordinary w; silent 2w; ordinary 2w; silent 2w / ordinary w): s=+1: %s | s=-1: %s | straight: %s' % (U * 100, *out))
print('%s, %.0f s' % ('ALL PASS' if not bad else '%d FAIL' % bad, time.time() - T0))
