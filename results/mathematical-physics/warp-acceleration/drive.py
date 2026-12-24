"""The explicit warp drive of Theorem 1: one metric on all of space-time (G = c = 1).

Coordinates (u, x, y, z), r = |x|, n = x/r.
  cavity   r <= R0 : exactly flat, the passenger floats at r = 0
  wall     R0..R1  : matter
  exterior r >= R1 : Robinson-Trautman null dust, axis of thrust free to turn

ds^2 = -[A + eta (K_f - 1) - 2 r eta (f_u - V.df - a.n)] du^2 - 2 e^psi du dr
       + r^2 e^(-2 eta f) | dn + eta V du |^2,          V = a - n (a.n)
"""
import numpy as np
from numpy.polynomial import polynomial as P, legendre as Leg
from jets import *

STEP = P.polymul([0]*5+[1], [126, -420, 540, -315, 70])     # C^4 step on [0,1]

def ufun(u, coef, a, b, k):
    """k-th u-derivative of the step from a to b, as a Jet in u."""
    t = np.clip((u.v-a)/(b-a), 0, 1); w = b-a
    d = [P.polyval(t, P.polyder(coef, k+j) if k+j else coef)/w**(k+j) for j in range(3)]
    if k == 0: d[0] = np.where(u.v >= b, P.polyval(1.0, coef), d[0])
    return u.f(*d)

class Drive:
    """Burn of rapidity L on 0<u<tau; exhaust focus c (1/3 = plain dipole, ->1 = perfect beam);
    the thrust axis turns by `turn` radians during the burn; nu = extra isotropic mass loss."""
    def __init__(s, R0, R1, m0, L, tau, c=1/3, turn=0.0, nu=0.0, lmax=None):
        s.R0, s.R1, s.m0, s.L, s.tau, s.c, s.turn, s.nu = R0, R1, m0, L, tau, c, turn, nu
        s.C = np.exp(L/c)-1
        lmax = lmax or max(8, int(np.ceil(-40/np.log(c))))      # beam series cut at 1e-17
        A = np.zeros(lmax+1); G = np.zeros(lmax+1)
        for l in range(lmax+1):
            A[l] = (2*l+1)*c**l
            if l >= 2: G[l] = 4*A[l]/((l-1)*l*(l+1)*(l+2))
        if abs(c-1/3) < 1e-12: A[2:] = 0; G[:] = 0              # plain dipole: Kinnersley
        s.G = G; s.Apat = A
    def history(s, u):
        S = [ufun(u, STEP, 0, s.tau, k) for k in range(4)]
        N = [ufun(u, STEP, -0.2*s.tau, 1.2*s.tau, k) for k in range(2)]
        D = 1+s.C*S[0]; iD = D.inv()
        m = s.m0*iD*exp(-s.nu*N[0])                             # m = m0 exp(-l/c - nu N)
        lam = s.C*S[1]*iD                                       # lambda = l'/c
        lam1 = s.C*S[2]*iD-lam*lam
        m1 = -m*(lam+s.nu*N[1])
        th = s.turn*S[0]; th1 = s.turn*S[1]
        co = th.f(np.cos(th.v), -np.sin(th.v), -np.cos(th.v)); si = th.f(np.sin(th.v), np.cos(th.v), -np.sin(th.v))
        ahat = [si, 0*si, co]; ahat1 = [co*th1, 0*si, -si*th1]
        return m, m1, lam, lam1, ahat, ahat1
    def flux(s, u, n):
        """F with T_uu = F/(4 pi r^2): exact Robinson-Trautman null-dust flux."""
        f, fu, Vf, an, Kf, LK, V = s.shape(u, n, True)
        m, m1, *_ = s.history(u)
        return -m1+3*m*(fu-Vf-an)+0.25*LK
    def shape(s, u, n, full=False):
        m, m1, lam, lam1, ah, ah1 = s.history(u)
        a = [s.c*lam*x for x in ah]
        an = a[0]*n[0]+a[1]*n[1]+a[2]*n[2]; V = [a[i]-n[i]*an for i in range(3)]
        q = -1*(ah[0]*n[0]+ah[1]*n[1]+ah[2]*n[2])               # exhaust axis = -thrust axis
        q1 = -1*(ah1[0]*n[0]+ah1[1]*n[1]+ah1[2]*n[2])
        g = [Leg.legder(s.G, k) if k else s.G for k in range(7)]
        def ev(k): return q.f(*[Leg.legval(q.v, g[k+j]) for j in range(3)])
        al = m*lam; al1 = m1*lam+m*lam1
        G0, G1, G2 = ev(0), ev(1), ev(2)
        f = al*G0; fu = al1*G0+al*G1*q1
        adb = -1*s.c*lam                                         # a . b, b = -ahat
        Vf = al*G1*(adb-an*q)
        w = 1-q*q; lapf = al*(w*G2-2*q*G1)
        Kf = exp(2*f)*(1+lapf)
        if not full: return f, fu, Vf, an, Kf, None, V
        G3, G4 = ev(3), ev(4)
        # Laplacian of K_f for the metric e^{-2f} * round, function of q only
        lp = al*(w*G3-4*q*G2-2*G1); lpp = al*(w*G4-6*q*G3-6*G2)
        fp, fpp = al*G1, al*G2; e2 = exp(2*f)
        Kp = e2*(2*fp*(1+lapf)+lp)
        Kpp = e2*(4*fp*fp*(1+lapf)+2*fpp*(1+lapf)+4*fp*lp+lpp)
        return f, fu, Vf, an, Kf, e2*(w*Kpp-2*q*Kp), V
    def wall_profile(s, r, m):
        """mu = m (r^3-R0^3)/(R1^3-R0^3); radial pressure 0, so psi' = mu'/(r-2mu), psi(R1)=0."""
        R0, R1 = s.R0, s.R1; D = R1**3-R0**3; ins = (r.v > R0) & (r.v < R1)
        rc = Jet(np.clip(r.v, R0, R1), r.g*ins, r.h*ins)
        mu = m*((rc**3-R0**3)/D); psi = Jet(np.zeros_like(r.v))
        for tk, wk in zip(*np.polynomial.legendre.leggauss(24)):
            y = rc*(0.5*(1-tk))+R1*0.5*(1+tk)
            psi = psi-(R1-rc)*0.5*wk*(m*3*y**2/D)/(y-2*m*((y**3-R0**3)/D))
        return mu, psi
    def metric(s, X):
        u, x = X[0], X[1:]
        r = sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]); n = [xi/r for xi in x]
        m = s.history(u)[0]; mu, psi = s.wall_profile(r, m)
        f, fu, Vf, an, Kf, _, V = s.shape(u, n)
        eta = step(r, s.R0+0.05*(s.R1-s.R0), s.R1-0.05*(s.R1-s.R0))
        A = exp(2*psi)*(1-2*mu/r); E = exp(-2*eta*f); ep = exp(psi)
        W = [eta*r*V[i] for i in range(3)]
        g = [[None]*4 for _ in range(4)]
        g[0][0] = -A-eta*(Kf-1)+2*r*eta*(fu-Vf-an)+E*(W[0]*W[0]+W[1]*W[1]+W[2]*W[2])
        for i in range(3):
            g[0][i+1] = g[i+1][0] = -ep*n[i]+E*W[i]
            for j in range(3): g[i+1][j+1] = E*((1.0 if i == j else 0.0)-n[i]*n[j])
        return g
