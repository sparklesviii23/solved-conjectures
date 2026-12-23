"""Examples and formulas of PROOF-GENERAL.md: python check_shapes.py steep|hill|small"""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import RectBivariateSpline, CubicSpline
from scipy.special import j0, j1
def report(ok, *a): print('PASS' if ok else 'FAIL', *a, flush=True)


def steep():                # Theorem 5 (c): thin ring wave, no rotation, H = 1; the seabed is steeper than the rays
    H, R0, dl, h = 1., 3., .2, .0005; r = np.arange(1.4, 4.8, h); x = (r - R0) / dl; bump = lambda x: np.where(abs(x) < 1, np.exp(1 - 1 / np.maximum(1 - x * x, 1e-9)), 0)
    for amp in (.12, .45, .55):
        u0 = np.sqrt(r) * amp * dl * bump(x); V = .75 / r ** 2; lap = lambda u: np.r_[0, u[2:] - 2 * u[1:-1] + u[:-2], 0]; keep = 5; T, U = [0.], [u0[::keep]]
        a = u0; b = u0 + .5 * lap(u0) - .5 * h * h * V * u0
        for k in range(1, int(1.35 / h)):
            if k % keep == 0: T.append(k * h); U.append(b[::keep])
            a, b = b, np.r_[0, b[2:] + b[:-2], 0] - a - h * h * V * b
        R = r[::keep]; q = RectBivariateSpline(np.array(T), R, np.array(U) / np.sqrt(R), kx=5, ky=5); f = lambda r, y: [q(-y[0], r, dx=1)[0, 0] / (1 + q(-y[0], r, dy=1)[0, 0])]        # tau' = -P_t/P_r, t = -T
        s = solve_ivp(f, (4.7, 1.5), [-H], rtol=1e-9, atol=1e-11, max_step=.004); sl = np.array([f(a, [b])[0] for a, b in zip(s.t, s.y[0])]); den = min(1 + q(-b, a, dy=1)[0, 0] for a, b in zip(s.t, s.y[0]))
        report(s.success and den > 0 and (abs(sl).max() > 1) == (amp > .4), 'amplitude %.2f: steepness %.2f (critical = 1), smallest P_r %.2f, seabed height %+.3f to %+.3f, depth inside the ring %.4f' % (amp, abs(sl).max(), den, s.y[0].min() + H, s.y[0].max() + H, -s.y[0][-1]))


def hill():                 # Theorem 5 (b): no moat, support exactly the disc of radius H + a
    H, a = 1., .5; k = (np.arange(24000) + .5) * .01; y = (np.arange(400) + .5) / 400 * a; psi = np.exp(-1 / (1 - (y / a) ** 2)); hat = (psi * y * j0(np.outer(k, y))).sum(1) * a / 400; w = hat * .01
    q = lambda r, T: (w * np.cos(k * T) * j1(k * r)).sum(); qT = lambda r, T: -(w * k * np.sin(k * T) * j1(k * r)).sum(); qr = lambda r, T: (w * np.cos(k * T) * k * (j0(k * r) - j1(k * r) / (k * r))).sum()
    for F, eta in ((0., 8.), (.5, 4.), (-.5, 8.)):
        f = lambda r, y: [eta * qT(r, -y[0]) / (1 - F + eta * (qr(r, -y[0]) - F * q(r, -y[0]) / r))]      # q_t = -q_T
        s = solve_ivp(f, (H + a - 1e-6, .01), [-H], rtol=1e-8, atol=1e-10, max_step=.01); z = s.y[0] + H; sl = max(abs(f(b, [c])[0]) for b, c in zip(s.t, s.y[0]))
        report(z.min() > -1e-6 and z[s.t < H + a - .15].min() > 0 and sl < 1, 'F = %+.1f: height between %.1e and %.3f of the depth, steepness %.2f, foot radius %.2f H' % (F, z.min(), z.max(), sl, H + a))


def small():                # Theorem 9: analytic continuation of q and q_t at t = -H around the ring |r - H| <= a
    H, a = 1., .6; x, wx = np.polynomial.legendre.leggauss(120); rho = (x + 1) / 2 * a; th = np.arange(400) * 2 * np.pi / 400; X, Y = np.outer(rho, np.cos(th)), np.outer(rho, np.sin(th)); W = (wx / 2 * a * rho)[:, None] * np.ones(400) * 2 * np.pi / 400 * ((1 - (rho / a) ** 2) ** 4 * rho)[:, None] * np.cos(th) / 2 / np.pi
    xi2 = lambda r: (r - X) ** 2 + Y ** 2; err = []
    for r in (1.8, 2.5, 4.):
        for sgn in (1, -1):
            root = np.sqrt(H * H - xi2(r + sgn * 1e-9j)); q = (W * np.log(H + root)).sum(); m = (W / root).sum(); d = np.sqrt(xi2(r))
            q1 = (W * np.log(d)).sum() - sgn * 1j * (W * np.arccos(H / d)).sum(); m1 = sgn * 1j * (W / np.sqrt(d * d - H * H)).sum(); err += [abs(q - q1) / abs(q1), abs(m - m1) / abs(m1)]
    report(max(err) < 1e-6, 'continuation through the upper and the lower half-plane gives q = c/r -+ i theta, q_T = +- i m: largest error %.1e' % max(err))
    root = np.sqrt(H * H - xi2(.3)); r = .3; e = 1e-4; q = lambda r, T: (W * np.log(T + np.sqrt(T * T - xi2(r)))).sum()
    res = (q(r, H + e) - 2 * q(r, H) + q(r, H - e)) / e ** 2 - ((q(r + e, H) - 2 * q(r, H) + q(r - e, H)) / e ** 2 + (q(r + e, H) - q(r - e, H)) / 2 / e / r - q(r, H) / r ** 2); report(abs(res) < 1e-4 * abs(q(r, H)) / r ** 2, 'the inner formula solves the wave equation: relative residual %.1e' % (abs(res) / abs(q(r, H)) * r ** 2))


if __name__ == '__main__': globals()[sys.argv[1]]()
