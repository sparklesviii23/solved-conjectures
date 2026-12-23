"""Second solver for the bed z = -1 + eta(x, y): the water is mapped to the flat layer -1 < s < 0 by z = s*(1 - eta).
Unknown: outgoing complex field in the volume (Legendre polynomials in s, Fourier in x, y).  It does not use the
expansion of bed3d.py.  A post (radius post, flat bed for r < rin) is included with its outgoing response.  Mapped equation: div(grad u + F(u)) = 0 with F = 0 outside the structure."""
import numpy as np
from numpy.polynomial import legendre as Lg
from scipy.linalg import eigh
from scipy.special import hankel1, h1vp, iv, ivp, jv, jvp, kv, kvp, y0, y1

class Volume:
    def __init__(s, k, R, eta, L, M=12, cut=14., post=0., rin=0., nmax=9):
        N = eta.shape[0]; s.k, s.N, s.dx = k, N, L/N; x = (np.arange(N) - N//2)*s.dx
        s.x, s.y = np.meshgrid(x, x, indexing='ij'); f = 2*np.pi*np.fft.fftfreq(N, s.dx)
        q = np.hypot(*np.meshgrid(f, f, indexing='ij')); f1 = f.copy(); f1[N//2] = 0
        s.ax, s.ay = (1j*a for a in np.meshgrid(f1, f1, indexing='ij')); s.low = q < cut
        t, w = Lg.leggauss(M + 3); z = (t - 1)/2; w = w/2; K = k*np.tanh(k)
        P = np.array([Lg.Legendre.basis(j)(t) for j in range(M)]); dP = np.array([2*Lg.Legendre.basis(j).deriv()(t) for j in range(M)])
        top = np.ones(M); mu, C = eigh((dP*w)@dP.T - K*np.outer(top, top), (P*w)@P.T)
        s.mu, s.e, s.de, s.w, s.z = mu, C.T@P, C.T@dP, w, z                 # vertical modes; mu[0] = -k^2
        s.Z = np.cosh(k*(z + 1)); s.dZ = k*np.sinh(k*(z + 1)); s.c0 = (s.e[0]*w)@s.Z
        s.H = 1 - eta; E = np.fft.fft2(s.H); s.Hx, s.Hy = (np.fft.ifft2(a*E).real for a in (s.ax, s.ay))
        a = 2.1*R; h0, h1 = jv(0, k*a) + 1j*y0(k*a), jv(1, k*a) + 1j*y1(k*a)
        s.G = [(-1j/4*2*np.pi*a*(q*jv(1, q*a)*h0 - k*jv(0, q*a)*h1) - 1)/(q*q - k*k)] + [-1/(q*q + m) for m in mu[1:]]
        s.post = post; s.modes = []; r = np.hypot(s.x, s.y); th = np.arctan2(s.y, s.x); ring = (r > .98*rin) & (r < 1.02*R); r = np.where(ring, r, R)
        for j in range(4 if post else 0):                                    # field of the post: modes e^{in theta}
            p = np.sqrt(abs(mu[j]))
            for n in range(-nmax, nmax + 1):
                a = abs(n); e = np.exp(1j*n*th); ct, st = np.cos(th), np.sin(th)
                if j == 0: f, fp, c, q = hankel1(a, k*r), k*h1vp(a, k*r), -1j/4, -jvp(a, k*post)/h1vp(a, k*post)
                else: f, fp, c, q = kv(a, p*r), p*kvp(a, p*r), -1/(2*np.pi), -ivp(a, p*post)/kvp(a, p*post)
                s.modes.append((j, n, q, c*f*e.conj()*ring, q*f*e*ring, q*(fp*ct - 1j*n*f/r*st)*e*ring, q*(fp*st + 1j*n*f/r*ct)*e*ring))
        s.G = np.array(s.G)                                                 # transforms of the Green functions, sign: (Lap - mu)g = 1
    def solve(s, ang=0., tol=1e-14, itmax=150):
        k = s.k; c, d = np.cos(ang), np.sin(ang); U = np.exp(1j*k*(c*s.x + d*s.y)); W = np.zeros((len(s.mu),) + U.shape, complex); old = None
        S = np.zeros_like(W); s.a = {}
        for it in range(itmax):
            old_S = S
            wx, wy = np.fft.ifft2(s.ax*W), np.fft.ifft2(s.ay*W); w = np.fft.ifft2(W)
            if s.post:                                                       # waves of the post for the present source
                sx = np.fft.ifft2(old_S)
                for j, n, q, pr, f, gx, gy in s.modes:
                    a = -(sx[j]*pr).sum()*s.dx**2 + (s.c0*1j**abs(n)*np.exp(-1j*n*ang) if j == 0 else 0)
                    s.a[j, n] = a*q; w[j] += a*f; wx[j] += a*gx; wy[j] += a*gy
            S = np.zeros_like(W)
            for i in range(len(s.z)):
                ux = np.tensordot(s.e[:, i], wx, 1) + 1j*k*c*U*s.Z[i]; uy = np.tensordot(s.e[:, i], wy, 1) + 1j*k*d*U*s.Z[i]
                uz = np.tensordot(s.de[:, i], w, 1) + U*s.dZ[i]; z = s.z[i]
                Fx = (s.H - 1)*ux - z*s.Hx*uz; Fy = (s.H - 1)*uy - z*s.Hy*uz
                Fz = -z*(s.Hx*ux + s.Hy*uy) + ((1 + z*z*(s.Hx**2 + s.Hy**2))/s.H - 1)*uz
                h = (s.ax*np.fft.fft2(Fx) + s.ay*np.fft.fft2(Fy)); v = np.fft.fft2(Fz)
                S += s.w[i]*(s.e[:, i, None, None]*h - s.de[:, i, None, None]*v)
            S *= s.low; W = -s.G*S; s0 = np.fft.ifft2(S[0]); err = 1. if old is None else abs(s0 - old).max(); old = s0
            if err < tol: break
        s.it, s.err, s.s0, s.W = it, err, s0, W
        return s0
    def far(s, th):
        """amplitude of the scattered wave in the directions th (unit: source of the propagating mode)"""
        return np.array([(s.s0*np.exp(-1j*s.k*(np.cos(t)*s.x + np.sin(t)*s.y))).sum()*s.dx**2 for t in th])/s.c0 + s.post_far(th)
    def post_far(s, th):
        """the same unit: a field H_n(kr) e^{in theta} has the source moment 4i (-i)^n e^{in theta} (times -1 for the sign of far)"""
        if not s.post: return 0
        return -sum(4j*(-1j)**abs(n)*np.exp(1j*n*np.asarray(th))*a/s.c0 for (j, n), a in s.a.items() if j == 0)
