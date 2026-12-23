"""First-variation calculus for sub-Riemannian distances around the Heisenberg group.

Conventions (match BBL normal form):
  Heisenberg frame  X1 = d_x - (y/2) d_z,  X2 = d_y + (x/2) d_z,  [X1,X2] = d_z.
  Group law (x,y,z)*(x',y',z') = (x+x', y+y', z+z' + (x y' - y x')/2).
  Unit-speed normal geodesic from p: control u(t) = (cos(phi + c t), sin(phi + c t)),
  gamma(t) = p * gamma0(t), gamma0 = (Re w, Im w, (c t - sin c t)/(2 c^2)),
  w(t) = e^{i phi} (e^{i c t} - 1)/(i c).
  Covector along gamma: lambda = u1 dx + u2 dy + c (dz + (y/2) dx - (x/2) dy)   (h3 = c).
  d(0,(0,0,z)) = sqrt(4 pi |z|).

Perturbed structure F_i = X_i + s Y_i.  First variation of the distance (regular pairs):
  D1(p,q) = d/ds d_s(p,q)|_{s=0} = - int_0^L lambda(t)( u1 Y1 + u2 Y2 )(gamma(t)) dt.
"""
import numpy as np
from scipy.optimize import brentq

TWO_PI = 2 * np.pi


def mul(p, q):
    return np.array([p[0] + q[0], p[1] + q[1], p[2] + q[2] + 0.5 * (p[0] * q[1] - p[1] * q[0])])


def inv(p):
    return -np.asarray(p, float)


def mu(th):
    if abs(th) < 1e-4:
        return th / 12.0 + th**3 / 720.0
    return (th - np.sin(th)) / (8 * np.sin(th / 2) ** 2)


def geod_params(w):
    """(L, phi, c) of the minimising unit-speed geodesic 0 -> w, w not on the z-axis."""
    x, y, z = w
    r = np.hypot(x, y)
    if r < 1e-12:
        raise ValueError("target on vertical axis (cut locus): not a regular pair")
    m = z / r**2
    if m == 0.0:
        th = 0.0
    else:
        sgn = np.sign(m)
        th = sgn * brentq(lambda t: mu(t) - abs(m), 0.0, TWO_PI * (1 - 1e-15), xtol=1e-16, rtol=1e-15, maxiter=500)
    if abs(th) < 1e-8:
        L = r * (1 + th**2 / 24)
    else:
        L = r * th / (2 * np.sin(th / 2))
    c = th / L
    if abs(th) < 1e-8:
        e = (x + 1j * y) / (L * (1 + 1j * th / 2))
    else:
        e = (x + 1j * y) * 1j * c / (np.exp(1j * th) - 1)
    phi = np.angle(e)
    return L, phi, c


def dist(p, q):
    w = mul(inv(p), q)
    if np.hypot(w[0], w[1]) < 1e-14:
        return np.sqrt(4 * np.pi * abs(w[2]))
    return geod_params(w)[0]


def gamma0(t, phi, c):
    t = np.asarray(t, float)
    ct = c * t
    small = np.abs(ct) < 1e-5
    cc = c if c != 0 else 1.0
    with np.errstate(divide="ignore", invalid="ignore"):
        w = np.where(small, np.exp(1j * phi) * t * (1 + 1j * ct / 2 - ct**2 / 6),
                     np.exp(1j * phi) * (np.exp(1j * ct) - 1) / (1j * cc))
        z = np.where(small, c * t**3 / 12 * (1 - ct**2 / 20), (ct - np.sin(ct)) / (2 * cc**2))
    return np.real(w), np.imag(w), z


def path(p, phi, c, t):
    x0, y0, z0 = gamma0(t, phi, c)
    X = p[0] + x0
    Y = p[1] + y0
    Z = p[2] + z0 + 0.5 * (p[0] * y0 - p[1] * x0)
    return X, Y, Z


def covector(x, y, u1, u2, c):
    """coordinate components of lambda at (x,y,.)"""
    return np.array([u1 + c * y / 2, u2 - c * x / 2, c * np.ones_like(u1)])


def grads(p, q):
    """(grad_p d, grad_q d) in coordinates."""
    L, phi, c = geod_params(mul(inv(p), q))
    u0 = (np.cos(phi), np.sin(phi))
    uL = (np.cos(phi + c * L), np.sin(phi + c * L))
    lam0 = covector(p[0], p[1], u0[0], u0[1], c)
    lamL = covector(q[0], q[1], uL[0], uL[1], c)
    return -lam0, lamL


_GL = {}


def gl(n):
    if n not in _GL:
        _GL[n] = np.polynomial.legendre.leggauss(n)
    return _GL[n]


def D1(p, q, Yfun, n=120):
    """First variation of d_s(p,q) for F_i = X_i + s Y_i.
    Yfun(x,y,z) -> (Y1, Y2), each an array of shape (3, N)."""
    L, phi, c = geod_params(mul(inv(p), q))
    xs, ws = gl(n)
    t = 0.5 * L * (xs + 1)
    w = 0.5 * L * ws
    X, Y, Z = path(p, phi, c, t)
    u1 = np.cos(phi + c * t)
    u2 = np.sin(phi + c * t)
    Y1, Y2 = Yfun(X, Y, Z)
    V = u1 * Y1 + u2 * Y2
    lam = covector(X, Y, u1, u2, c)
    integrand = np.sum(lam * V, axis=0)
    return -np.dot(w, integrand)


# ---------------- configuration machinery -----------------

def pairs(k):
    return [(i, j) for i in range(k) for j in range(i + 1, k)]


def dist_matrix(P):
    return np.array([dist(P[i], P[j]) for i, j in pairs(len(P))])


def jacobian(P, fix_first=True):
    """Jacobian of the vector of mutual distances w.r.t. coordinates of points.
    If fix_first, P[0] is the base point (origin) and is not varied."""
    k = len(P)
    pr = pairs(k)
    free = list(range(1, k)) if fix_first else list(range(k))
    col = {v: 3 * a for a, v in enumerate(free)}
    J = np.zeros((len(pr), 3 * len(free)))
    for r, (i, j) in enumerate(pr):
        gi, gj = grads(P[i], P[j])
        if i in col:
            J[r, col[i]:col[i] + 3] = gi
        if j in col:
            J[r, col[j]:col[j] + 3] = gj
    return J


def D1_vector(P, Yfun, n=120):
    return np.array([D1(P[i], P[j], Yfun, n) for i, j in pairs(len(P))])


def cokernel(J):
    U, S, Vt = np.linalg.svd(J)
    return U[:, -1], S, Vt


def regularity(P):
    """min over pairs of |horizontal part of p_i^{-1}p_j| / d(p_i,p_j): >0 iff no pair is in the cut locus"""
    hs = []
    for i, j in pairs(len(P)):
        w = mul(inv(P[i]), P[j])
        hs.append(np.hypot(w[0], w[1]) / max(dist(P[i], P[j]), 1e-300))
    return min(hs)
