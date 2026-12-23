"""Checks of the identities behind Theorems 2 and 3.  Each check prints PASS or FAIL."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
from scipy.special import j0, j1
from flank import Family, Z, E0
from march import march, modes


def say(ok, text): print('%s %s' % ('PASS' if ok else 'FAIL', text), flush=True)


# 1. explicit profile (2): W = e_0 on a whole cell, slopes 0 and 1 at the ends
for a in (.3, 1., 1.7):
    th = np.linspace(0, 2, 2001); zt = lambda v: Z(v - a); dz = lambda v: np.where(v < a, 0, np.where(v < a + 2, np.log1p(np.clip(v - a, 0, 2) / E0), 1.))
    W = sum((zt(th + 2 * j) + zt(th + 2 * j + 2)) * (dz(th + 2 * j + 2) - dz(th + 2 * j)) for j in range(-3, 6)); say(abs(W - E0).max() < 1e-12, 'explicit profile, a = %.1f: W = e_0 within %.0e' % (a, abs(W - E0).max()))
# 2. smooth profiles of Lemma 2 and right inverse of Lemma 3
fam = Family(); w = fam.W(-fam.zeta); say(abs(w - E0).max() < 1e-9, 'smooth profile: W = e_0 within %.0e' % abs(w - E0).max())
g = lambda v: np.cos(np.pi * v) + .3 * np.sin(2 * np.pi * v) - .2 * np.cos(3 * np.pi * v); q = 1e-5
for kap in (.3, 1.):
    d = fam.right_inverse(g, kap); D = (fam.W(-kap * fam.zeta + q * d) - fam.W(-kap * fam.zeta - q * d)) / 2 / q - g(np.linspace(0, 2, fam.M + 1)); say(np.ptp(D) < 1e-6, 'right inverse, kappa = %.1f: derivative of W minus f is constant within %.0e' % (kap, np.ptp(D)))


# 3. first-order difference between the two circular tides: (q_- - q_+)/eps tends to a field with e' = 2 F W[rho]
def run(rho, R, F, H, n=32, per=620):
    x, dep = fam.bed(rho); sel = (fam.vt > -3.2) & (fam.vt < 9); sp = CubicSpline(x[sel], dep[sel]); x0, x1 = -1., x[np.searchsorted(fam.vt, 4.)] + .02; st = int(per * (x1 - x0)); xx = np.linspace(x0, x1, 2 * st + 1)
    P, A, B, z = march((np.repeat(sp(xx)[:, None], 2, 1), np.repeat(sp(xx, 1)[:, None], 2, 1)), R + x0, R + x1, np.array([1., -1.]), F, n, st); r = R + x1
    q = (P - r) / (1 - np.array([1., -1.]) * F)[:, None]; qr = (A - 1) / (1 - np.array([1., -1.]) * F)[:, None]; return x1, z, (q[1] - q[0]) * R, (qr[1] - qr[0]) * R


H = 1.6; kap = (H - 1) / 2; F = .5; v = fam.vt; bump = np.where((v > .3) & (v < 3.3), np.exp(-1 / np.clip((v - .3) * (3.3 - v), 1e-9, None)) * .1, 0); rho = -kap * fam.zeta + bump
lam = 1 / (1 + 2 * kap); W = fam.W(rho); th = np.linspace(0, 2, fam.M + 1); W = W - np.trapezoid(W, th) / 2; W[-1] = W[0]; e = CubicSpline(th, W, bc_type='periodic').antiderivative()    # oscillating part of e/(2F)
sig = CubicSpline(v, v - 2 * rho); errs = []
for R in (50., 100., 200., 400.):
    x1, z, dq, dqr = run(rho, R, F, H); t = -H * z; lab = lambda y: (y - float(sig(6.))) * lam + 6.       # label of a surface point y on the flat part
    pred = 2 * F * (e(lab(x1 + t) % 2) + e(lab(x1 - t) % 2)); num = dq - dq.mean(); pred = pred - pred.mean(); errs.append(abs(num - pred).max() / abs(pred).max())
say(errs[-1] < .06 and all(p > 1.7 * q for p, q in zip(errs, errs[1:])), 'difference of the two circular tides times R tends to the prediction 2 F W: relative error %s for R = 50, 100, 200, 400 (first order in 1/R)' % ' '.join('%.3f' % x for x in errs))
x1, z, d0, _ = run(-kap * fam.zeta, 200., F, H); x1, z, d1, _ = run(rho, 200., F, H); say(np.ptp(d0) < .05 * np.ptp(d1), 'with W = const the wavy part of this difference is %.1e, with the disturbed profile %.1e' % (np.ptp(d0), np.ptp(d1)))

# 4. size of the leftover wave of the limit flank: proportional to 1/R
amp = []
for R in (25., 50., 100., 200.):
    x, dep = fam.bed(-kap * fam.zeta); sel = (v > -3.2) & (v < 9); sp = CubicSpline(x[sel], dep[sel]); x0, x1 = -1., x[np.searchsorted(v, 4.)] + .02; st = int(620 * (x1 - x0)); xx = np.linspace(x0, x1, 2 * st + 1)
    P, A, B, z = march((np.repeat(sp(xx)[:, None], 2, 1), np.repeat(sp(xx, 1)[:, None], 2, 1)), R + x0, R + x1, np.array([1., -1.]), F, 32, st); a, da = modes(P, A, z, 4); amp.append(np.hypot(a[:, 1], da[:, 1] * H / np.pi).max())
rate = np.log(amp[-2] / amp[-1]) / np.log(2); say(abs(rate - 1) < .05, 'limit flank at finite R: mode-1 amplitude %s for R = 25, 50, 100, 200, observed order %.2f' % (' '.join('%.1e' % x for x in amp), rate))

# 5. Theorem 2: explicit seamount without rotation, checked with the marching solver from the outside of the flank
a0, H2 = 1., np.pi / 2; r = np.linspace(0, a0, 4001); dr = r[1] - r[0]; w0 = (1 - r * r / a0 / a0) ** 10 * r; k = np.linspace(0, 60, 6001)[1:]; dk = k[1] - k[0]; g0 = np.array([(w0 * j0(q * r)).sum() * dr for q in k])
def q3(R, t):
    J = j1(k * R); Jr = k * (j0(k * R) - J / (k * R)); C = np.cos(k * t); D = -k * np.sin(k * t); c = -g0 * k * k * dk; return (c * J * C).sum(), (c * Jr * C).sum(), (c * J * D).sum()
for F2, s in ((0., 1), (0., -1), (.5, 1)):
    eta = .15 * (1 - s * F2); f = lambda R, y: (lambda u: [-eta * u[2] / (1 - s * F2 + eta * (u[1] - s * F2 * u[0] / R))])(q3(R, y[0])); R1 = a0 + H2 + .3; so = solve_ivp(f, (R1, .02), [-H2], rtol=1e-9, atol=1e-11, dense_output=True, max_step=.05)
    # march from r = 0.4 (field of the explicit solution there) outwards; the field must end as P = r
    st = 1500; rr = np.linspace(.4, R1, 2 * st + 1); dep = -so.sol(rr)[0]; sl = CubicSpline(rr, dep)(rr, 1); P, A, B, z = None, None, None, None
    import march as mm; n = 32; D0, zz = mm.cheb(n); start = np.array([q3(.4, -dep[0] * y) for y in zz]); P, A, B, z = mm.march((dep[:, None], sl[:, None]), .4, R1, np.array([float(s)]), F2, n, st, init=(.4 + eta * start[:, 0][None], 1 + eta * start[:, 1][None], eta * start[:, 2][None]))
    amp2 = np.abs(modes(P, A, z, 8)[0][0, 1:]).max(); say(amp2 < 2e-6, 'Theorem 2, F = %.1f, s = %+d: relief %.3f..%.3f of the depth, wave left outside %.1e' % (F2, s, (H2 - dep.max()) / H2, (H2 - dep.min()) / H2, amp2))
