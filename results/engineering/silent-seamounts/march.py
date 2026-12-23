"""Field over a round, flat-topped seamount, marched outward in r.

Units: r in any length L, t = z*sqrt((N^2-w^2)/(w^2-f^2)) in the same length, F = f/w.
Pressure p = P(r,t) exp(i s theta), s = +1 or -1 (the two circular parts of any tidal ellipse).
  P_tt = P_rr + P_r/r - P/r^2,  P_t = 0 at t = 0,  P_t + (P_r - s F P/r) tau' = 0 at t = tau(r).
Over the flat top P = r (uniform tide).  The mountain is silent if, beyond the flank, P does not depend on t.
r plays the role of time, and the seabed is a moving wall that is slower than the waves (|tau'| < 1).
"""
import numpy as np


def cheb(n):
    j = np.arange(n + 1); y = np.cos(np.pi * j / n); c = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** j
    Y = np.tile(y, (n + 1, 1)).T; dY = Y - Y.T; D = np.outer(c, 1 / c) / (dY + np.eye(n + 1)); D -= np.diag(D.sum(1))
    return D * 2, (y + 1) / 2                      # nodes z in [0,1], z[0] = 1 (bed), z[-1] = 0 (surface)


def clencurt(n):
    th = np.pi * np.arange(n + 1) / n; w = np.zeros(n + 1); v = np.ones(n - 1)
    for k in range(1, (n - 1) // 2 + 1): v -= 2 * np.cos(2 * k * th[1:n]) / (4 * k * k - 1)
    if n % 2 == 0: v -= np.cos(n * th[1:n]) / (n * n - 1)
    w[0] = w[n] = 1 / (n * n - 1 + n % 2); w[1:n] = 2 * v / n
    return w / 2


def march(bed, r0, r1, s, F, n=40, steps=4000, init=None, record=None):
    """bed = (depth, slope), arrays (2 steps + 1, batch) on the half steps.  Returns P, P_r, P_t at r1 on the nodes, and the nodes."""
    D, z = cheb(n); D = D.T; m = bed[0].shape[1]; s = np.broadcast_to(s, (m,))[:, None]
    P = np.full((m, n + 1), r0); A = np.ones((m, n + 1)); B = np.zeros((m, n + 1)); hr = (r1 - r0) / steps
    if init is not None: P, A, B = (np.array(u, float) for u in init)                         # field at r0 (default: P = r)

    def fix(r, P, A, B, dd):
        # keep the outgoing characteristic at each wall, impose the wall condition
        w = A[:, -1] + 0 * B[:, -1]; A[:, -1] = A[:, -1] - B[:, -1]; B[:, -1] = 0     # surface t=0: A-B is carried upward
        g = A[:, 0] + B[:, 0]; tp = -dd; q = s[:, 0] * F * P[:, 0] / r                 # bed: A+B is carried downward
        A[:, 0] = (g - q * tp) / (1 - tp); B[:, 0] = g - A[:, 0]

    def rhs(i, P, A, B):
        r = r0 + i * hr / 2; d, dd = bed[0][i], bed[1][i]; fix(r, P, A, B, dd); d = d[:, None]; dd = dd[:, None]
        # t = -d z ; d/dr at fixed z = d/dr|t + (-dd z) d/dt ; d/dt = -(1/d) d/dz
        Pt, At, Bt = B, -(A @ D) / d, -(B @ D) / d; c = -dd * z
        return A + c * Pt, Bt - A / r + P / r ** 2 + c * At, At + c * Bt

    for i in range(0, 2 * steps, 2):
        if record is not None and i % record[0] == 0: record[1].append((r0 + i * hr / 2, bed[0][i].copy(), P.copy(), A.copy(), B.copy()))
        k1 = rhs(i, P.copy(), A.copy(), B.copy())
        k2 = rhs(i + 1, P + hr / 2 * k1[0], A + hr / 2 * k1[1], B + hr / 2 * k1[2])
        k3 = rhs(i + 1, P + hr / 2 * k2[0], A + hr / 2 * k2[1], B + hr / 2 * k2[2])
        k4 = rhs(i + 2, P + hr * k3[0], A + hr * k3[1], B + hr * k3[2])
        P, A, B = (u + hr / 6 * (a + 2 * b + 2 * c + e) for u, a, b, c, e in zip((P, A, B), k1, k2, k3, k4))
    fix(r1, P, A, B, bed[1][-1])
    return P, A, B, z


def modes(P, A, z, nm):
    """vertical-mode amplitudes (n = 0..nm) of P and P_r over a flat bed"""
    n = len(z) - 1; w = clencurt(n); C = np.cos(np.pi * np.outer(np.arange(nm + 1), z)); C[1:] *= 2
    return (P * w) @ C.T, (A * w) @ C.T
