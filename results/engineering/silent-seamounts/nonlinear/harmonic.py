"""Second harmonic of the tide over an axisymmetric seabed: solver A (marching in r).

Units: length = the unit of the seabed tables (top depth = 1), time = 1/w.  F = f/w, nu = N/w.
Vertical coordinates: t1 = z/mu1 for the frequency w and t2 = z/mu2 for 2w, mu_j^2 = (j^2 - F^2)/(nu^2 - j^2).
Tables give the depth in t1.  c = mu2/mu1 > 1 is the ratio of the ray slopes, so the scaled depth for 2w is depth/c.
First order:   p1 = sum over s of alpha_s P_s(r,t1) exp(i s theta - iT), P_s = r + c/r + outgoing waves far away.
Second order:  p2 = sum over (s,s') of alpha_s alpha_s' P(r,t2) exp(i(s+s')theta - 2iT);  m = 2, 0, -2.
All real fields are Re(complex amplitude * exponential).
"""
import numpy as np
from scipy.special import jv, yv, hankel1, jvp, yvp, h1vp, hankel1e, hankel2e

PAIRS = ((1, 1), (1, -1), (-1, -1))                   # the products alpha_+^2, alpha_+ alpha_-, alpha_-^2


class Par:
    def __init__(s, F, nu):
        s.F, s.nu = F, nu; s.mu1 = np.sqrt((1 - F * F) / (nu * nu - 1)); s.mu2 = np.sqrt((4 - F * F) / (nu * nu - 4))
        s.c = s.mu2 / s.mu1; s.F2 = F / 2; s.g0 = 1 / (1 - F * F); s.gw = 1 / ((nu * nu - 1) * s.mu1)


def cheb(n):
    """nodes x in [0,1] (x = 1 is the bed, x = 0 the surface), derivative matrix, quadrature weights"""
    j = np.arange(n + 1); y = np.cos(np.pi * j / n); c = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** j
    Y = np.tile(y, (n + 1, 1)).T; D = np.outer(c, 1 / c) / (Y - Y.T + np.eye(n + 1)); D -= np.diag(D.sum(1))
    V = np.cos(np.outer(np.arange(n + 1), np.pi * j / n)); mom = np.array([2 / (1 - k * k) if k % 2 == 0 else 0. for k in range(n + 1)])
    return 2 * D, (y + 1) / 2, np.linalg.solve(V, mom) / 2


def flow(par, m, r, P, A, B, Ar, At, Br, Bt):
    """velocity and buoyancy amplitudes with their r- and z-derivatives from p, p_r, p_t1 and second derivatives.
    Returns the arrays (u_r, u_theta, w, b), their r-derivatives and their z-derivatives."""
    F, g0, gw, n2 = par.F, par.g0, par.gw, par.nu ** 2; pr, prr = P / r, A / r - P / r ** 2
    q = np.array([-1j * g0 * (A - m * F * pr), g0 * (m * pr - F * A), 1j * gw * B, n2 * gw * B])
    qr = np.array([-1j * g0 * (Ar - m * F * prr), g0 * (m * prr - F * Ar), 1j * gw * Br, n2 * gw * Br])
    qz = np.array([-1j * g0 * (At - m * F * B / r), g0 * (m * B / r - F * At), 1j * gw * Bt, n2 * gw * Bt]) / par.mu1
    return q, qr, qz


def advect(m1, X, m2, Y, r):
    """(u_X . grad) of the fields of Y, in cylindrical components: radial, azimuthal, vertical momentum, buoyancy"""
    q, qr, qz = X[0], X[1], X[2]; v, vr, vz = Y; ur, ut, w = q[0], q[1], q[2]
    out = ur * vr + (1j * m2 / r) * ut * v + w * vz
    out[0] = out[0] - ut * v[1] / r; out[1] = out[1] + ut * v[0] / r
    return out


def source(m1, X, m2, Y, r, lamb=False):
    """complex amplitude at 2w of (u.grad)(u_r, u_theta, w, b) for the product alpha_1 alpha_2.
    lamb=True: the gradient of the kinetic energy is moved into the pressure (Bernoulli form)."""
    same = X is Y; k = .25 if same else .5
    if not lamb: return k * (advect(m1, X, m2, Y, r) + advect(m2, Y, m1, X, r))
    def vort(m, Q): q, qr, qz = Q; return 1j * m * q[2] / r - qz[1], qz[0] - qr[2], qr[1] + q[1] / r - 1j * m * q[0] / r
    def cross(o, u): return np.array([o[1] * u[2] - o[2] * u[1], o[2] * u[0] - o[0] * u[2], o[0] * u[1] - o[1] * u[0]])
    M = k * (cross(vort(m1, X), Y[0][:3]) + cross(vort(m2, Y), X[0][:3]))
    return np.concatenate([M, k * (advect(m1, X, m2, Y, r) + advect(m2, Y, m1, X, r))[3:]])


def terms(par, m, src):
    """the combinations N_r, M_theta, S of the source that enter the 2w problem"""
    return src[0] + 1j * par.F2 * src[1], src[1], par.mu2 * (src[2] + .5j * src[3])


def march2(par, bed, r0, r1, first, second, src_on, n=32, lamb=False, pairs=PAIRS, m1=(1, -1), record=None):
    """joint march (RK4).  bed = depth and slope at 2*steps+1 points.
    first = (P, A, B), one row per value in m1, on the vertical nodes; A = P_r, B = P_t1.
    second = (m, P, A, B): rows; A is the radial flux variable P_r - m F2 P/r + N_r, B = P_t2.
    src_on: list of (row of second, pair index) that receive the sources.
    record: a list that receives (r, depth, P, A, B, p, a, b, N, M, S) at each full step, after the wall conditions."""
    D, x, _ = cheb(n); D = D.T; dep, sl = bed; steps = (len(dep) - 1) // 2; h = (r1 - r0) / steps
    mv = np.asarray(second[0], float)[:, None]; m1 = np.asarray(m1); s = m1.astype(float)[:, None]; F, F2, c = par.F, par.F2, par.c
    Y = [np.array(u, complex) for u in (*first, *second[1:])]; rows = [a for a, _ in src_on]; idx = [b for _, b in src_on]

    cp = lambda Y: [u.copy() for u in Y]

    def rhs(i, Y, keep=False):
        P, A, B, p, a, b = Y; r = r0 + i * h / 2; d, dd = dep[i], sl[i]
        # first order: keep the characteristic that arrives at a wall, impose the wall condition
        A[:, -1] = A[:, -1] - B[:, -1]; B[:, -1] = 0
        g = A[:, 0] + B[:, 0]; A[:, 0] = (g - s[:, 0] * F * P[:, 0] / r * -dd) / (1 + dd); B[:, 0] = g - A[:, 0]
        Px, At, Bt = B, -(A @ D) / d, -(B @ D) / d; Ar = Bt - A / r + s ** 2 * P / r ** 2; mv1 = -dd * x
        S = np.zeros_like(p); Nr = np.zeros_like(p); Mt = np.zeros_like(p)
        if rows:
            fl = {int(v): flow(par, int(v), r, P[k], A[k], B[k], Ar[k], At[k], At[k], Bt[k]) for k, v in enumerate(m1)}
            for k, q in zip(rows, idx):
                u, v = pairs[q]; Nr[k], Mt[k], S[k] = terms(par, u + v, source(u, fl[u], v, fl[v], r, lamb))
        # second order, the same with depth d/c
        d2, dd2 = d / c, dd / c; S[:, -1] = 0
        a[:, -1] = a[:, -1] - b[:, -1]; b[:, -1] = 0
        g = a[:, 0] + b[:, 0]; a[:, 0] = (g + S[:, 0]) / (1 + dd2); b[:, 0] = g - a[:, 0]
        dt = lambda f: -(f @ D) / d2
        if keep: record.append((r, d, *cp(Y), Nr.copy(), Mt.copy(), S.copy()))
        pr = a + mv * F2 * p / r - Nr; mv2 = -dd2 * x
        ar = -a / r * (1 + mv * F2) + mv ** 2 * (1 - F2 ** 2) * p / r ** 2 - 1j * mv / r * (1 - F2 ** 2) * Mt + dt(b + S)
        return [A + mv1 * Px, Ar + mv1 * At, At + mv1 * Bt, pr + mv2 * b, ar + mv2 * dt(a), dt(pr) + mv2 * dt(b)]

    for i in range(0, 2 * steps, 2):
        k1 = rhs(i, cp(Y), record is not None); k2 = rhs(i + 1, [u + h / 2 * k for u, k in zip(Y, k1)])
        k3 = rhs(i + 1, [u + h / 2 * k for u, k in zip(Y, k2)]); k4 = rhs(i + 2, [u + h * k for u, k in zip(Y, k3)])
        Y = [u + h / 6 * (a + 2 * b + 2 * e + f) for u, a, b, e, f in zip(Y, k1, k2, k3, k4)]
    rhs(2 * steps, Y, record is not None)              # wall conditions at the last point
    return Y, x


# ---- flat regions: vertical modes, sources and variation of constants --------------------------------------------------
def Zs(kind, m, z):
    """Bessel function and derivative.  'H1','H2': without the factor exp(+-iz)."""
    if kind == 'J': return jv(m, z), jvp(m, z)
    f = hankel1e if kind == 'H1' else hankel2e
    return f(m, z), (f(m - 1, z) - f(m + 1, z)) / 2


def mode_flow(par, m, r, x, d, n, amp, kind):
    """flow of one vertical mode n of the first-order field over a flat bed at depth d (t1 units); r is a column.
    n = 0: amp = (coefficient of r, coefficient of 1/r)."""
    if n == 0:
        P, A, Ar = amp[0] * r + amp[1] / r, amp[0] - amp[1] / r ** 2, 2 * amp[1] / r ** 3; o = np.ones_like(x); z = np.zeros((len(r), len(x)), complex)
        return flow(par, m, r, P * o, A * o, z, Ar * o, z, z, z)
    K = n * np.pi / d; Z, dZ = Zs(kind, m, K * r); Z, dZ = amp * Z, amp * K * dZ; ddZ = -dZ / r - (K * K - m * m / r ** 2) * Z
    c, s = np.cos(n * np.pi * x), np.sin(n * np.pi * x)
    return flow(par, m, r, Z * c, dZ * c, K * Z * s, ddZ * c, K * dZ * s, K * dZ * s, -K * K * Z * c)


def project(par, m, r, x, w, d2, nm, src):
    """s1, s2 (arrays: radius, mode 0..nm) of the modal equations at 2w over a flat bed"""
    N, Mt, S = terms(par, m, src); k = np.arange(nm + 1); C = 2 * np.cos(np.pi * np.outer(x, k)); C[:, 0] = 1; Sn = -2 * np.sin(np.pi * np.outer(x, k))
    return -(N * w) @ C, -1j * m * (1 - par.F2 ** 2) * (Mt * w) @ C + r * (k * np.pi / d2) * ((S * w) @ Sn)


def state(par, m, r, d2, nm, kind):
    """modal states (P, r A) of the homogeneous 2w solutions, modes 0..nm, without the exponential for H1, H2.
    mode 0: r^|m| for 'J', r^-|m| for the others."""
    r = np.asarray(r).reshape(-1, 1); k = np.arange(1, nm + 1) * np.pi / d2; Z, dZ = Zs(kind, m, k * r); mu = abs(m) if kind == 'J' else -abs(m)
    P = np.hstack([r ** (1. * mu), Z]); A = np.hstack([mu * r ** (1. * mu), r * k * dZ]) - m * par.F2 * P
    return P, A


def modal(x, w, nm, f):
    C = 2 * np.cos(np.pi * np.outer(x, np.arange(nm + 1))); C[:, 0] = 1
    return (f * w) @ C


def bilinear(q, same): return .25 * q if same else .5 * q


def spline(r, dep, sl):
    from scipy.interpolate import make_interp_spline
    return make_interp_spline(r, dep, k=5), make_interp_spline(r, sl, k=5)


def linear(par, bed, r0, r1, n=32, nin=10, nm=16):
    """radiation problem at the frequency w.  Returns for s = 1, -1: inner coefficients (r, J_1(k_j r)), outer (r, 1/r), outgoing amplitudes."""
    x, w = cheb(n)[1:]; j = np.arange(1, nin + 1); h, H = bed[0][0], bed[0][-1]; k = j * np.pi / h; sc = 1 / np.maximum(abs(jv(1, k * r0)), .1)
    cs, sn = np.cos(np.pi * np.outer(j, x)), np.sin(np.pi * np.outer(j, x)); o = np.ones((1, n + 1))
    P = np.vstack([r0 * o, (sc * jv(1, k * r0))[:, None] * cs]); A = np.vstack([o, (sc * k * jvp(1, k * r0))[:, None] * cs]); B = np.vstack([0 * o, (sc * k * jv(1, k * r0))[:, None] * sn])
    two = lambda u: np.vstack([u, u]); e = np.zeros((0, n + 1)); Y, _ = march2(par, bed, r0, r1, (two(P), two(A), two(B)), (np.zeros(0), e, e, e), [], n, m1=np.repeat([1, -1], nin + 1))
    p, a = modal(x, w, nm, Y[0]), modal(x, w, nm, Y[1]); K = np.arange(1, nm + 1) * np.pi / H; W = -4j / (np.pi * r1); out = []
    ph = np.exp(1j * K * r1); (h1, d1), (h2, d2) = Zs('H1', 1, K * r1), Zs('H2', 1, K * r1)
    for i in (0, nin + 1):
        pp, aa = p[i:i + nin + 1], a[i:i + nin + 1]; inc = (h1 * aa[:, 1:] - K * d1 * pp[:, 1:]) * ph / W; ou = -(h2 * aa[:, 1:] - K * d2 * pp[:, 1:]) / ph / W
        q = np.linalg.solve(inc[1:, :nin].T, -inc[0, :nin]); c = np.r_[1, q]; c1 = (pp[:, 0] / r1 + aa[:, 0]) / 2 @ c; c2 = r1 * r1 * (pp[:, 0] / r1 - aa[:, 0]) / 2 @ c
        out.append(dict(inner=np.r_[1, q * sc] / c1, tide=np.array([1, c2 / c1]), wave=c @ ou / c1, inc=abs(c @ inc / c1).max()))
    return out


def outside(par, r1, H, lin, x, w, nm, npair, lamb):
    """Region r > r1 (flat bed).  The part of the second-order field that comes from the uniform tide acting on the rest is known in closed form
    (a shift of the frame).  For each product this returns: the change (dP, dA) of the state at r1 to the moving frame and Bernoulli pressure,
    and the integrals of the remaining sources (wave * wave, wave * dipole) against the incoming and the outgoing solution."""
    sg = (1, -1); H2 = H / par.c; na = min(npair, len(lin[0]['wave'])); R1 = np.array([[r1]]); res = []
    L = {s: l for s, l in zip(sg, lin)}; kn = np.arange(nm + 1) * np.pi / H2; ka = np.arange(na + 1) * np.pi / H

    def fields(s, r, i, e=1.):                          # non-uniform part of the first-order field, mode i; H_{-1} = -H_1
        return mode_flow(par, s, r, x, H, i, (0, L[s]['tide'][1]) if i == 0 else L[s]['wave'][i - 1] * s * e, 'H1')
    V = {s: [sum(f) for f in zip(*[fields(s, R1, i, np.exp(1j * ka[i] * r1)) for i in range(na + 1)])] for s in sg}
    U0 = {s: np.array([-1j / (1 + s * par.F), s / (1 + s * par.F), 0, 0]) for s in sg}

    def pres(s):
        b = L[s]['tide'][1]; P = b / r1 + 0j * x; A = -b / r1 ** 2 + 0j * x
        for i in range(1, na + 1):
            a = L[s]['wave'][i - 1] * np.cos(i * np.pi * x); P = P + a * hankel1(1, ka[i] * r1); A = A + a * ka[i] * h1vp(1, ka[i] * r1)
        return P, A

    def shift(s, t):                                    # (X_s . grad) of the pressure and of the radial velocity of the field t; X = i U0
        Xr, Xt = 1j * U0[s][:2]; P, A = pres(t); vq, vr, _ = V[t]
        return Xr * A + 1j * t * Xt * P / r1, (Xr * vr[0] + 1j * t * Xt * vq[0] / r1 - Xt * vq[1] / r1)[0]

    g, gw = np.polynomial.legendre.leggauss(16); ed = np.array([0, .01, .04, .15, .5, 1.5, 4, 10, 20, 40]); hw = np.diff(ed)[:, None] / 2
    yy = (ed[:-1, None] + hw * (g + 1)).ravel(); wy = (hw * gw).ravel()
    for u, v in PAIRS:
        m = u + v; same = u == v; f = .25 if same else .5; dP, dU = [f * (a + b) for a, b in zip(shift(u, v), shift(v, u))]
        full = {s: V[s][0] + U0[s][:, None, None] for s in sg}
        dP = dP + bilinear((V[u][0][:3] * V[v][0][:3]).sum(0) - (full[u][:3] * full[v][:3]).sum(0) * (1 if lamb else 0), same)[0]
        Iin, Iout = np.zeros(nm + 1, complex), np.zeros(nm + 1, complex)
        for i in range(na + 1):
            for l in range(na + 1):
                if i == l == 0: continue
                kk = ka[i] + ka[l]
                def integral(sgn, kind, sel):
                    if len(sel) == 0: return 0
                    e = sgn * (kk + kn[sel] if kind == 'H1' else kk - kn[sel]); y = yy / e.min(); r = (r1 + 1j * sgn * y)[:, None]; X1, X2 = fields(u, r, i), fields(v, r, l)
                    Q = f * _lamb(u, X1, v, X2, r); s1, s2 = project(par, m, r, x, w, H2, nm, Q); Ph, Ah = state(par, m, r, H2, nm, kind)
                    ex = np.exp(-np.outer(y, e)) * np.exp(1j * r1 * sgn * e)
                    return (1j * sgn * wy / e.min()) @ ((Ph * s2 - Ah * s1)[:, sel] * ex)
                Iin += integral(1, 'H1', np.arange(nm + 1))
                for sgn in (1, -1):
                    sel = np.flatnonzero((kk - kn) * sgn > 1e-9); sel = sel[sel > 0]; Iout[sel] += integral(sgn, 'H2', sel)
        res.append((dP, .5j * (4 - par.F ** 2) * dU, Iin, Iout))
    return res


def _lamb(m1, X, m2, Y, r):
    """vorticity x velocity (three components) and u.grad b, both orders added"""
    return source(m1, X, m2, Y, r, True) / (.25 if X is Y else .5)


def second(par, bed, r0, r1, lin, n=32, nin=10, nm=16, npair=6, lamb=True, inner=True):
    """Radiation problem at 2w.  Returns for each product (m = 2, 0, -2) the outgoing mode amplitudes 0..nm and diagnostics."""
    x, w = cheb(n)[1:]; h, H = bed[0][0], bed[0][-1]; h2, H2 = h / par.c, H / par.c; sg = (1, -1); ms = [u + v for u, v in PAIRS]
    # first-order field at r0
    P, A, B = [], [], []
    for L in lin:
        c = L['inner']; j = np.arange(1, len(c)); k = j * np.pi / h; cs, sn = np.cos(np.pi * np.outer(j, x)), np.sin(np.pi * np.outer(j, x)); z = c[1:]
        P.append(c[0] * r0 + (z * jv(1, k * r0)) @ cs); A.append(c[0] + (z * k * jvp(1, k * r0)) @ cs); B.append((z * k * jv(1, k * r0)) @ sn)
    first = tuple(np.array(u) for u in (P, A, B))
    # sources over the flat top: particular state at r0
    part = np.zeros((3, 3, n + 1), complex); nv = n - 6
    if inner:
        g, gw = np.polynomial.legendre.leggauss(60 + int(6 * nin * r0)); r = (r0 * (g + 1) / 2)[:, None]; gw = gw * r0 / 2
        fl = {s: [sum(f) for f in zip(*[mode_flow(par, s, r, x, h, j, (L['inner'][0], 0) if j == 0 else L['inner'][j] * s, 'J') for j in range(len(L['inner']))])] for s, L in zip(sg, lin)}
        jj = np.arange(nv + 1); k = jj * np.pi / h2; cs, sn = np.cos(np.pi * np.outer(jj, x)), np.sin(np.pi * np.outer(jj, x))
        for q, (u, v) in enumerate(PAIRS):
            m = u + v; mu = abs(m); s1, s2 = project(par, m, r, x, w, h2, nv, source(u, fl[u], v, fl[v], r, lamb)); Ph, Ah = state(par, m, r, h2, nv, 'J')
            I = gw @ (Ph * s2 - Ah * s1); I[1:] *= np.pi / 2; I[0] = 0 if m == 0 else -I[0] / (2 * mu)
            Yv, dY = np.r_[r0 ** (-1. * mu), yv(m, k[1:] * r0)], np.r_[-mu * r0 ** (-1. - mu), k[1:] * yvp(m, k[1:] * r0)]
            part[0, q] = (I * Yv) @ cs; part[1, q] = (I * (dY - m * par.F2 * Yv / r0)) @ cs; part[2, q] = (I * k * Yv) @ sn
    # homogeneous solutions that are regular at r = 0
    j = np.arange(1, nin + 1); k = j * np.pi / h2; rows = [part]; mv = list(ms); cs, sn = np.cos(np.pi * np.outer(j, x)), np.sin(np.pi * np.outer(j, x)); o = np.ones((1, n + 1))
    for m in ms:
        sc = 1 / np.maximum(abs(jv(m, k * r0)), .1); mu = abs(m)
        p = np.vstack([r0 ** mu * o, (sc * jv(m, k * r0))[:, None] * cs]); dp = np.vstack([mu * r0 ** (mu - 1.) * o, (sc * k * jvp(m, k * r0))[:, None] * cs])
        rows.append(np.array([p, dp - m * par.F2 * p / r0, np.vstack([0 * o, (sc * k * jv(m, k * r0))[:, None] * sn])])); mv += [m] * (nin + 1)
    S = np.concatenate(rows, 1); Y, _ = march2(par, bed, r0, r1, first, (mv, *S), [(q, q) for q in range(3)], n, lamb)
    p, a = modal(x, w, nm, Y[3]), modal(x, w, nm, Y[4]); out = outside(par, r1, H, lin, x, w, nm, npair, lamb); res = []
    ph = np.exp(1j * np.arange(nm + 1) * np.pi / H2 * r1)
    for q, (u, v) in enumerate(PAIRS):
        m = u + v; dP, dA, Iin, Iout = out[q]; hm = slice(3 + q * (nin + 1), 3 + (q + 1) * (nin + 1)); lo = 1 if m == 0 else 0
        P1, A1 = state(par, m, r1, H2, nm, 'H1'); P2, A2 = state(par, m, r1, H2, nm, 'H2')
        yp, ya = p[q] + modal(x, w, nm, dP), r1 * (a[q] + modal(x, w, nm, dA)); hp, ha = p[hm][lo:], r1 * a[hm][lo:]
        b = (P1[0] * ya - yp * A1[0]) * ph + Iin; M = (P1[0] * ha - hp * A1[0]) * ph          # incoming part (mode 0: coefficient of r^|m|)
        z = np.linalg.solve(M[:, lo:nin + 1].T, -b[lo:nin + 1]); inc = b + z @ M
        amp = ((P2[0] * ya - yp * A2[0]) / ph + Iout + z @ ((P2[0] * ha - hp * A2[0]) / ph)) * np.pi / 4j; amp[0] = 0
        G = M[:, lo:nin + 1]; sv = np.linalg.svd(G / np.linalg.norm(G, axis=0), compute_uv=False)
        st0 = S[:, q] + np.tensordot(S[:, hm][:, lo:], z, (1, 0))                             # complete state at r0
        res.append(dict(m=m, amp=amp, start=st0, inc=abs(inc[nin + 1:]).max() * np.pi / 4 if nm > nin else 0., smin=sv[-1]))
    res[0]['first'] = first
    return res


def energy(par, bed, r0, r1, res, n, lamb=True):
    """Marches the complete solution once more.  Returns, for each product: energy flux at r0, work of the sources between r0 and r1, energy flux at r1
    (all as r * integral of Im(conj(p) a) dt2), and the largest horizontal second-order velocity divided by the largest first-order one."""
    x, w = cheb(n)[1:]; rec = []; ms = [z['m'] for z in res]; S = np.array([z['start'] for z in res]).transpose(1, 0, 2); F2 = par.F2
    march2(par, bed, r0, r1, res[0]['first'], (ms, *S), [(q, q) for q in range(3)], n, lamb, record=rec); fl, wk, big = [], [], np.zeros(3); m = np.array(ms)[:, None]
    for r, d, P, A, B, p, a, b, N, M, Q in rec:
        d2 = d / par.c; fl.append(r * d2 * ((p.conj() * a).imag @ w)); wk.append(r * d2 * ((-N.conj() * a - 1j * m * (1 - F2 ** 2) / r * p.conj() * M - b.conj() * Q).imag @ w))
        ut = (1j * m * p / r + M) * (1 - F2 ** 2) - 1j * F2 * a; big = np.maximum(big, 2 / (4 - par.F ** 2) * np.sqrt(abs(a) ** 2 + abs(ut) ** 2).max(1))
    from scipy.integrate import simpson
    fl, wk = np.array(fl), np.array(wk); rr = np.array([z[0] for z in rec]); return fl[0], simpson(wk, x=rr, axis=0), fl[-1], big
