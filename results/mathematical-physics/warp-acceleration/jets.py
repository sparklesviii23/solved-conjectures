"""Second-order automatic differentiation in 4 variables and the Einstein tensor.

A Jet holds value, gradient and Hessian for an array of points. All derivatives are
exact to rounding, so no finite-difference step enters the curvature.
"""
import numpy as np

class Jet:
    __array_priority__ = 1000
    def __init__(s, v, g=None, h=None):
        s.v = np.asarray(v, float); n = s.v.shape
        s.g = np.zeros((4,)+n) if g is None else g
        s.h = np.zeros((4, 4)+n) if h is None else h
    def f(s, f0, f1, f2):
        """Compose with a scalar function given its value and two derivatives."""
        return Jet(f0, f1*s.g, f1*s.h + f2*s.g[:, None]*s.g[None, :])
    def __add__(s, o):
        if isinstance(o, Jet): return Jet(s.v+o.v, s.g+o.g, s.h+o.h)
        return Jet(s.v+o, s.g, s.h)
    __radd__ = __add__
    def __neg__(s): return Jet(-s.v, -s.g, -s.h)
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if isinstance(o, Jet):
            c = s.g[:, None]*o.g[None, :]
            return Jet(s.v*o.v, s.v*o.g+o.v*s.g, s.v*o.h+o.v*s.h+c+np.swapaxes(c, 0, 1))
        return Jet(s.v*o, s.g*o, s.h*o)
    __rmul__ = __mul__
    def inv(s): return s.f(1/s.v, -1/s.v**2, 2/s.v**3)
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, Jet) else 1/o)
    def __rtruediv__(s, o): return s.inv()*o
    def __pow__(s, p): return s.f(s.v**p, p*s.v**(p-1), p*(p-1)*s.v**(p-2))
def exp(x): e = np.exp(x.v); return x.f(e, e, e)
def log(x): return x.f(np.log(x.v), 1/x.v, -1/x.v**2)
def sqrt(x): return x**0.5

def variables(P):
    """P has shape (4, N): one point per column."""
    out = []
    for i in range(4):
        g = np.zeros((4,)+P[i].shape); g[i] = 1
        out.append(Jet(P[i], g))
    return out

def step(x, a, b):
    """C^4 step: 0 for x<=a, 1 for x>=b."""
    t = np.clip((x.v-a)/(b-a), 0, 1); w = b-a
    c = [126, -420, 540, -315, 70]
    f0 = sum(c[k]*t**(5+k) for k in range(5))
    f1 = 630*t**4*(1-t)**4/w
    f2 = 2520*t**3*(1-t)**3*(1-2*t)/w**2
    return x.f(f0, f1, f2)

def einstein(gj):
    """gj: 4x4 nested list of Jets. Returns metric g_ab and G_ab, shape (N,4,4)."""
    g = np.array([[gj[i][j].v for j in range(4)] for i in range(4)])
    d = np.array([[gj[i][j].g for j in range(4)] for i in range(4)])      # i j k
    h = np.array([[gj[i][j].h for j in range(4)] for i in range(4)])      # i j k l
    g = np.moveaxis(g, -1, 0); d = np.moveaxis(d, -1, 0); h = np.moveaxis(h, -1, 0)
    gi = np.linalg.inv(g)
    L = 0.5*(np.einsum('nabc->nabc', d)+np.einsum('nacb->nabc', d)-np.einsum('nbca->nabc', d))
    Gam = np.einsum('nad,ndbc->nabc', gi, L)
    R = 0.5*(np.einsum('nadbc->nabcd', h)+np.einsum('nbcad->nabcd', h)
             - np.einsum('nacbd->nabcd', h)-np.einsum('nbdac->nabcd', h))
    R = R+np.einsum('neda,necb->nabcd', np.einsum('nef,nfda->neda', g, Gam), Gam) \
         - np.einsum('neca,nedb->nabcd', np.einsum('nef,nfca->neca', g, Gam), Gam)
    Ric = np.einsum('nac,nabcd->nbd', gi, R)
    S = np.einsum('nab,nab->n', gi, Ric)
    return g, Ric-0.5*S[:, None, None]*g

def energy_margins(g, T):
    """Eigenvalues of T^a_b. Returns (rho, pressures, type-I flag)."""
    M = np.einsum('nac,ncb->nab', np.linalg.inv(g), T)
    w, V = np.linalg.eig(M)
    rho = np.empty(len(g)); p = np.empty((len(g), 3)); ok = np.empty(len(g), bool)
    for n in range(len(g)):
        nr = np.einsum('ai,ab,bi->i', V[n].conj(), g[n], V[n]).real
        i = int(np.argmin(nr)); ok[n] = np.abs(w[n].imag).max() < 1e-9*max(1e-300, np.abs(w[n]).max()) and nr[i] < 0
        rho[n] = -w[n][i].real; p[n] = np.delete(w[n].real, i)
    return rho, p, ok
