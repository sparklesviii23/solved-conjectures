"""Facts used in the proofs of Theorems 7 and 8 (PROOF-GENERAL.md): python check_control.py response|gentle|tides"""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.special import jv, yv
from ocean import Wave, march
f, D = 7.0263e-5, 4.5; M2, S2 = 1.40519e-4, 1.45444e-4; PROF = (('constant N', lambda z: 1e-3 + 0 * z), ('N = 3e-3 exp(z/2 km)', lambda z: 3e-3 * np.exp(z / 2.)))
def report(ok, *a): print('PASS' if ok else 'FAIL', *a, flush=True)
def step(u, e=1.):          # smooth step, 0 for u <= 0 and 1 for u >= 1
    u = np.clip(u, 1e-9, 1 - 1e-9); a, b = np.exp(-e / u), np.exp(-e / (1 - u)); return a / (a + b)


def response():             # small ripple on the sea floor under the tide r + b/r: formula for the wave against the solver
    for name, N in PROF:
        W = Wave(N, f, M2, D); n, nm = 32, 5; k, Q = W.eig(n, nm); U, _, nrm = W.shapes(n, nm); r0, L = 2 * W.H, 3.2 * W.H; st = int(.5 * n * n * L / W.H); r = np.linspace(r0, r0 + L, 2 * st + 1)
        e = np.exp(1 - 1 / np.maximum(1 - ((r - r0) / L * 2 - 1) ** 2, 1e-9)); h = 1e-5 * D * e * np.sin(1.7 * k[0] * r + .4); hr = np.gradient(h, r, edge_order=2); b = .35 * r0 ** 2; err = []
        for s in (1, -1):
            one = np.ones((2, n + 1)); d = np.stack([D + h, D - h], 1); g = np.stack([hr, -hr], 1); P, A, B = march(W, d, g, r[0], r[-1], s, n, st, init=(one * (r0 + b / r0), one * (1 - b / r0 ** 2), 0 * one))
            a = (P[0] - P[1]) @ Q.T / 2; As = (1 - s * W.F) - (1 + s * W.F) * b / r ** 2; w = np.full(len(r), r[1] - r[0]); w[[0, -1]] /= 2
            for m in range(1, nm + 1):
                K = k[m - 1]; src = -U[m, 0] / nrm[m] * hr * As; th = (np.pi / 2 * r * (jv(1, K * r) * yv(1, K * r[-1]) - yv(1, K * r) * jv(1, K * r[-1])) * src * w).sum(); amp = np.hypot((r * jv(1, K * r) * src * w).sum(), (r * yv(1, K * r) * src * w).sum()) / np.sqrt(K * r[-1])
                err.append(abs(a[m] - th) / amp)
        report(max(err) < 2e-3, name, ': first-order response formula, modes 1-5, both circular tides: largest relative error %.1e' % max(err))


def gentle():               # waves of a wide smooth seamount fall faster than any power of the width
    for name, N in PROF:
        W = Wave(N, f, M2, D); n, nm = 24, 6; k, Q = W.eig(n, nm); out = []
        for L in (6, 12, 24, 48):
            r0, r1 = .3 * L * W.H, L * W.H; st = int(.5 * n * n * (r1 - r0) / float(W.T(1.8))); r = np.linspace(r0, r1, 2 * st + 1); d = 1.8 + (D - 1.8) * step((r - r0) / (r1 - r0)); g = np.gradient(d, r, edge_order=2)
            P, A, B = march(W, np.stack([d, d], 1), np.stack([g, g], 1), r0, r1, np.array([1, -1]), n, st); a, da = P @ Q.T, A @ Q.T; c1 = (a[:, 0] / r1 + da[:, 0]) / 2
            out.append((np.abs(np.hstack([a[:, 1:], da[:, 1:] / k])).max(1) / abs(c1) / W.H).max())
        rate = [np.log2(out[i] / out[i + 1]) for i in range(3)]; report(rate[-1] > 5 and rate[-1] > rate[0], name, ': wave amplitude for L/H = 6, 12, 24, 48:', ' '.join('%.1e' % x for x in out), '; local powers', ' '.join('%.1f' % x for x in rate))


def tides():                # barotropic tide over a seamount: the conditions (N1) and (N2), Lemmas 8 and 9
    r = np.exp(np.linspace(np.log(.5), np.log(8), 300)); ok = True; low = 9
    for levels, radii, w in (((.2, 1), (1,), .05), ((.2, 1), (1,), .6), ((.5, .7, 1), (1, 2), .3), ((.9, 1), (1,), .3)):
        def rhs(x, y, F):   # y = (e, A):  e = P/r - A,  A = (P' - F P/r)/(1 - F),  x = log r
            q, dq = levels[0], 0.
            for a, b, R in zip(levels, levels[1:], radii): u = (x - np.log(R)) / w; q += (b - a) * step(u); dq += (b - a) * (step(u + 1e-6) - step(u - 1e-6)) / 2e-6 / w
            return [-2 * y[0] + dq / q * y[1], (1 + F) * y[0] - dq / q * y[1]]
        g = []
        for F in np.linspace(-.9, .9, 13):
            e, A = solve_ivp(rhs, (np.log(r[0]), np.log(r[-1])), [0., 1.], args=(F,), rtol=1e-9, atol=1e-11, max_step=.02).y[:, -1]
            c2 = (1 - F) * e / 2; c1 = A + e - c2; g.append(c2 / c1 * (1 + F) / (1 - F))        # P/r = c1 + c2 (at r = r[-1])
        ok &= min(np.diff(g)) > 0; low = min(low, min(np.diff(g)) / max(g))
    report(ok, '(N1): the number g(F) increases with F for four seamounts, smallest relative step %.1e' % low)
    from fractions import Fraction as Q; import sympy as sp
    def coefs(F, depths, R2, where):       # exact A(r)/(1 - F) for sharp steps; where = list of r^2
        out = []
        for r2 in where:
            e, A, x = Q(0), Q(1), min(R2) / 9
            for k, R in enumerate(R2):
                if r2 < R: break
                y = x / R; A, e = A + (1 + F) * e * (1 - y) / 2, e * y; pi = A + e; A = A * depths[k] / depths[k + 1]; e = pi - A; x = R
            y = x / r2; out.append(A + (1 + F) * e * (1 - y) / 2)
        return out
    where = [Q(1, 2), Q(2), Q(5, 2), Q(3), Q(5), Q(6), Q(7), Q(10), Q(12), Q(15), Q(20)]; ranks = []
    for F1, F2 in ((Q(1, 2), Q(483, 1000)), (Q(1, 10), Q(9, 10)), (Q(99, 100), Q(98, 100))):
        for dep, R2 in (((Q(1, 3), Q(1, 2), Q(3, 4), Q(1)), (Q(1), Q(4), Q(9))), ((Q(1, 3), Q(1, 2), Q(1)), (Q(1), Q(4)))):
            a, b, c, d = (coefs(F, dep, R2, where) for F in (F1, -F1, F2, -F2)); M = sp.Matrix([[sp.Rational(v.numerator, v.denominator) for v in (x * x, x * y, y * y, -z * z, -z * t, -t * t)] for x, y, z, t in zip(a, b, c, d)]); ranks.append(M.rank())
    rng = np.random.default_rng(1); best = 0.
    for _ in range(300):
        dep = np.r_[np.sort(rng.uniform(.1, 1, 3)), 1]; R = np.exp(np.r_[0, np.cumsum(rng.uniform(.2, 1.5, 3))]); w2 = np.concatenate([np.linspace(a, b, 12)[1:] ** 2 for a, b in zip(R[1:], np.r_[R[2:], 2 * R[-1]])]); R2 = [float(q) for q in R[1:] ** 2]
        c = [np.array([(1 - F) * float(v) for v in coefs(F, [float(q) for q in dep], R2, [float(R2[0] / 2)] + [float(q) for q in w2])]) for F in (.5, -.5, .4831, -.4831)]
        M = np.stack([c[0] ** 2, c[0] * c[1], c[1] ** 2, c[2] ** 2, c[2] * c[3], c[3] ** 2], 1) / np.sqrt(len(c[0])); best = max(best, np.linalg.svd(M)[1][-1])
    report(best > 0, '(N2): margin for M2 and S2, largest value of the smallest singular value for 300 random profiles: %.1e' % best)
    report(ranks == [6, 5] * 3, '(N2): exact rank of the six products, three steps then two steps, for three pairs (F1, F2):', ranks)


if __name__ == '__main__': globals()[sys.argv[1]]()
