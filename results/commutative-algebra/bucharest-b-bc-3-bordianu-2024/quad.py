# Contour-quadrature evaluation of beta^q_k for path/cycle edge ideals (arXiv:2411.10844, Sec. 3).
#   beta^q_k(S/I_n) = [u^k] (1+u)^(n+1-k) (1+u+u^2)^(-(q+1-k))
#   beta^q_k(S/J_n) = [u^k] (1+u)^(n-1-k) (1+2u) (1+u+u^2)^(-(q+1-k))
#   beta^q_k(I_n) = C(n-q+k-1,k) - beta^q_k(S/I_n);  same for J_n with S/J_n.
# The formulas are analytic in q, which defines the real-q extension.
# beta_k = (1/2pi) int_0^{2pi} exp(G0(u) + k Z(u)) (1 - i L'(th)) dth on u = exp(L(th) + i th),
#   G0 = (n+1) Log(1+u) - (q+1) Log D [+ Log(1+2u) - 2 Log(1+u) for S/J],  Z = Log D - Log(1+u) - Log u,  D = 1+u+u^2.
# Contour: ideals (q > n/2): circle through the complex saddle; quotients: L = A + B tanh(s (cos th - cos th_c)),
#   which follows |u| = u_r (real saddle) near th = 0, |u| = |u_c|^2/u_r beyond th_c = arg u_c, and passes through u_c.
# Trapezoid rule with N nodes; error estimate |T_N - T_{N/2}| + rounding + skipped-node bound.
import numpy as np
from scipy.special import gammaln

def saddles(n, q, k):
    m = n - q; p = q + 1 - k
    P1 = np.poly1d([1, 1, 1])
    poly = np.poly1d([1, 0]) * P1 * (m + p) - np.poly1d([2, 1]) * np.poly1d([1, 1, 0]) * p - np.poly1d([1, 1]) * P1 * (k + 1)
    r = poly.roots
    cplx = [z for z in r if abs(z.imag) > 1e-9 * max(1, abs(z))]
    real = [z.real for z in r if abs(z.imag) <= 1e-9 * max(1, abs(z))]
    uc = None
    if cplx:
        uc = max(cplx, key=lambda z: z.imag); uc = complex(uc)
    ur = max(real) if real else None
    return uc, ur

def _opt_radius(n, q, k):
    th = np.linspace(0, np.pi, 721); m = n - q; p = q + 1 - k
    def f(lr):
        u = np.exp(lr + 1j * th)
        return ((m + p) * np.log(np.abs(1 + u)) - p * np.log(np.abs(1 + u + u * u))).max() - k * lr
    a, b = np.log(1e-6), np.log(0.999)
    g = (np.sqrt(5) - 1) / 2
    for _ in range(80):
        c, d = b - g * (b - a), a + g * (b - a)
        if f(c) < f(d): b = d
        else: a = c
    return np.exp((a + b) / 2)

def contour(n, q, k0, N, s=2.0):
    uc, ur = saddles(n, q, k0)
    th = 2 * np.pi * np.arange(N) / N
    rad = None
    if q > n / 2:
        rad = abs(uc) if (uc is not None and abs(uc) < 1) else None
    elif uc is None or ur is None or ur <= abs(uc):
        rad = ur if (ur is not None and ur < 1) else None
    if rad is None and (q > n / 2 or uc is None or ur is None or ur <= abs(uc)):
        rad = _opt_radius(n, q, k0)
    if rad is not None:
        A = np.log(rad); L = np.full(N, A); Lp = np.zeros(N); kind = 'circle'
    else:
        thc = np.angle(uc); A = np.log(abs(uc)); B = np.log(ur) - A
        c = np.cos(th) - np.cos(thc)
        T = np.tanh(s * c); T0 = np.tanh(s * (1 - np.cos(thc)))
        L = A + B * T / T0
        Lp = B / T0 * s * (1 - T**2) * (-np.sin(th)); kind = 'tanh'
    # the contour must not enclose the poles/branch points e^{+-2 pi i/3} (star-shaped: test the ray)
    Lw = L[0] if kind == 'circle' else A + B * np.tanh(s * (-0.5 - np.cos(thc))) / T0
    if Lw >= 0: raise ValueError('contour encloses e^{2 pi i/3}')
    u = np.exp(L + 1j * th)
    return th, u, Lp, kind, uc, ur

def logs_along(u):
    # continuous branches along the closed contour (starting at th = 0 where u > 0)
    def clog(x):
        return np.log(np.abs(x)) + 1j * np.unwrap(np.angle(x))
    return clog(1 + u), clog(1 + u + u * u), clog(u) if False else np.log(np.abs(u)) + 1j * np.unwrap(np.angle(u)), clog(1 + 2 * u)

def _block(n, q, ks, cyc, N, tol, dqs=(0,)):
    """Trapezoid sums for k in ks (contiguous) and q + dq, dq in dqs, on one contour designed at (q, block centre)."""
    k0 = 0.5 * (ks.min() + ks.max())
    th, u, Lp, kind, uc, ur = contour(n, q, k0, N)
    if np.min(np.abs(u - np.exp(2j * np.pi / 3))) < 1e-3:
        raise ValueError('contour too close to the pole')
    l1, lD, lu, l2 = logs_along(u)
    one = 1 - 1j * Lp
    du = u * (Lp + 1j)
    Lpp = (np.roll(Lp, -1) - np.roll(Lp, 1)) / (2 * (2 * np.pi / N))
    Z = lD - l1 - lu
    dZ = (1 + 2 * u) * du / (1 + u + u * u) - du / (1 + u) - du / u
    kmin, kmax = int(ks.min()), int(ks.max()); h = 2 * np.pi / N
    nk = len(ks); dk = (ks - kmin).astype(float)
    m = n - q
    def psi(z, k, qq):
        p = qq + 1 - k
        return ((n - qq + p) * np.log(1 + z + 0j) - p * np.log(1 + z + z * z + 0j) - k * np.log(z + 0j)).real
    out = []
    for dq in dqs:
        qq = q + dq
        G0 = (n + 1) * l1 - (qq + 1) * lD + np.log(one)
        dG0 = (n + 1) * du / (1 + u) - (qq + 1) * (1 + 2 * u) * du / (1 + u + u * u) - 1j * Lpp / one
        if cyc:
            G0 = G0 + l2 - 2 * l1
            dG0 = dG0 + 2 * du / (1 + 2 * u) - 2 * du / (1 + u)
        Ra, Rb = (G0 + kmin * Z).real, (G0 + kmax * Z).real
        Rmax = np.maximum(Ra, Rb)
        Dmax = np.maximum(np.abs((dG0 + kmin * dZ).real), np.abs((dG0 + kmax * dZ).real))
        thr = min(Ra.max(), Rb.max()) - tol
        resolved = bool(np.all((Dmax * h <= 4.0) | (Rmax + 1.5 * Dmax * h < thr)))
        sel = Rmax > thr
        idx = np.nonzero(sel)[0]
        Gs, Zs = G0[sel], Z[sel]
        ReE = Gs.real[None, :] + ks[:, None] * Zs.real[None, :]
        S = ReE.max(axis=1)
        # W[k, j] = exp(G0_j + k Z_j - S_k) by a cumulative product along k (relative error <= nk * 1e-16)
        A = np.empty((nk, len(Zs)), dtype=complex)
        step = np.exp(Zs); anc = np.empty(nk)
        for c0 in range(0, nk, 48):                      # re-anchored cumulative products (no overflow)
            c1 = min(nk, c0 + 48)
            A[c0] = np.exp(Gs + ks[c0] * Zs - S[c0]); A[c0 + 1:c1] = step[None, :]
            np.cumprod(A[c0:c1], axis=0, out=A[c0:c1])   # A[k] = exp(G0 + k Z - S[c0])
            anc[c0:c1] = S[c0]
        M = np.zeros((len(Zs), 2)); M[:, 0] = 1.0 / N; M[idx % 2 == 0, 1] = 2.0 / N
        R = (A @ M) * np.exp(anc - S)[:, None]           # trapezoid sums with N and N/2 nodes, scaled by exp(-S_k)
        T = R[:, 0].real; T2 = R[:, 1].real
        absum = len(Zs) / N                              # |W| <= 1 at every node
        skipped = np.exp(thr - S)
        err = np.abs(T - T2) + (1e-14 + 48 * 2e-16) * absum + skipped
        if not resolved: err = err + np.inf
        err = np.where(np.isfinite(err) & np.isfinite(T), err, np.inf)
        hs = [psi(uc, k0, qq)] if uc is not None else []
        if ur is not None and ur > 0 and (kind != 'circle' or abs(np.log(ur) - np.log(np.abs(u[0]))) < 1e-9):
            hs.append(psi(ur, k0, qq))
        S0 = (G0 + k0 * Z).real.max()
        loss = S0 - max(hs) if hs else np.inf
        out.append((T, err, S, dict(N=N, nsel=int(sel.sum()), kind=kind, uc=uc, ur=ur, loss=loss, resolved=resolved)))
    return out

def beta_window(n, q, ks, cyc, N0=1024, tol=45.0, bs=None, target=1e-13, maxloss=25.0, info_out=None, dqs=None, Ncache=None):
    """beta^{q+dq}_k(quotient) ~ T_k exp(S_k), |error| <= err_k exp(S_k), for an integer array ks.
    Blocks of bs consecutive k share one contour (through the saddles at the block centre).
    err_k = inf marks a block where the contour is not usable (loss > maxloss nats or unresolved).
    With dqs=None returns 1-d arrays for q; else arrays of shape (len(dqs), len(ks))."""
    ks = np.asarray(ks); single = dqs is None; dqs = (0,) if single else tuple(dqs)
    if bs is None: bs = max(32, min(400, int(0.5 * np.sqrt(n)) + 16))
    Ts, Es, Ss = [], [], []; info = None
    N = Ncache[0] if Ncache else N0
    for b0 in range(0, len(ks), bs):
        kb = ks[b0:b0 + bs]
        N = max(N0, N // 2) if not Ncache else max(N0, N)
        while True:
            try:
                res = _block(n, q, kb, cyc, N, tol, dqs)
            except ValueError:
                z = np.zeros(len(kb))
                res = [(z, z + np.inf, z, dict(N=N, nsel=0, kind='fail', loss=np.inf, resolved=False)) for _ in dqs]
                break
            if all(r[3]['resolved'] and np.all(r[1] < target) for r in res): break
            if any(r[3]['loss'] > maxloss for r in res) or N >= 2**17: break   # more nodes cannot help
            N *= 2
        if Ncache is not None and all(r[3]['loss'] <= maxloss and r[3]['resolved'] for r in res): Ncache[:] = [N]
        T = np.array([r[0] for r in res]); E = np.array([r[1] for r in res]); S = np.array([r[2] for r in res])
        for i, r in enumerate(res):
            if r[3]['loss'] > maxloss: E[i] = np.inf
        info = res[0][3]
        if info_out is not None: info_out.append((int(kb[0]), int(kb[-1]), info['kind'], info['N'], info['nsel'], float(info['loss'])))
        Ts.append(T); Es.append(E); Ss.append(S)
    T = np.concatenate(Ts, axis=1); E = np.concatenate(Es, axis=1); S = np.concatenate(Ss, axis=1)
    if single: return T[0], E[0], S[0], info
    return T, E, S, info

def logC(n, q, ks):
    """log C(m+k-1, k), m = n - q (real q allowed), for a contiguous ascending integer array ks:
    mpmath anchor at ks[0] plus a float cumulative sum of log((m+k-1)/k) (error ~ len(ks) * 1e-16)."""
    import mpmath as mp
    ks = np.asarray(ks); m = n - q; k0 = int(ks[0])
    mp.mp.dps = 30
    base = float(mp.loggamma(mp.mpf(m) + k0) - mp.loggamma(k0 + 1) - mp.loggamma(mp.mpf(m)))
    kk = ks[1:].astype(float)
    inc = np.log1p((m - 1) / kk) if len(kk) else np.zeros(0)
    return base + np.concatenate([[0.0], np.cumsum(inc)])

def float_allowance(n):
    # rounding allowance for exponents of size ~n evaluated in double precision (relative units)
    return 1e-13 * n

def ratio_ideal(n, q, ks, cyc, **kw):
    """beta^q_k(ideal)/C(m+k-1,k) with error bound estimate (contiguous ascending ks)."""
    T, err, S, info = beta_window(n, q, ks, cyc, **kw)
    dqs = kw.get('dqs')
    lc = logC(n, q, ks) if dqs is None else np.array([logC(n, q + d, ks) for d in dqs])
    f = np.exp(S - lc)
    r = 1 - T * f
    with np.errstate(invalid='ignore', over='ignore'):
        e = err * f + float_allowance(n) * (1 + np.abs(T * f))
    bad = ~(np.isfinite(err) & np.isfinite(e) & np.isfinite(r))
    e = np.where(bad, np.inf, e); r = np.where(bad, 0.0, r)
    return r, e, info

def ratio_quot(n, q, ks, cyc, **kw):
    """beta^q_k(quotient)/exp(S_k), S_k = log of the contour maximum, with error bound estimate."""
    T, err, S, info = beta_window(n, q, ks, cyc, **kw)
    return T, err + float_allowance(n), info
