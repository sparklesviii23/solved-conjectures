"""Water waves over a smooth uneven bed z = -1 + eta(x, y) (depth 1, three dimensions).
The field is u = U + w.  sigma = dw/dz on the flat level z = -1 satisfies
    sigma = div of the integral of grad u between z = -1 and the bed,
and w on z = -1 follows from sigma by the multiplier D.  The propagating part of D uses the
real Green function Y0/4, cut at a radius that does not influence the disc of the structure.
A vertical post of radius post (surface to bed, bed flat for r < rin) is included with its exact response in all
vertical modes: Y_n(kr) for the propagating mode, K_n(k_m r) for the others."""
import numpy as np
from scipy.optimize import brentq
from scipy.special import iv, ivp, jv, jvp, kv, kvp, y0, y1, yv, yvp

class Sea:
    def __init__(s, k, R, N=192, pad=4.3, order=7, cut=16., post=0., rin=0., nm=(12, 5)):
        s.k, s.R, s.N, s.order = k, R, N, order
        s.L = pad*R; s.dx = s.L/N; x = (np.arange(N) - N//2)*s.dx
        s.x, s.y = np.meshgrid(x, x, indexing='ij'); s.r = np.hypot(s.x, s.y); s.th = np.arctan2(s.y, s.x)
        f = 2*np.pi*np.fft.fftfreq(N, s.dx); s.kx, s.ky = np.meshgrid(f, f, indexing='ij')
        f1 = f.copy(); f1[N//2] = 0; s.dkx, s.dky = np.meshgrid(f1, f1, indexing='ij')
        q = np.hypot(s.kx, s.ky); s.q = q
        K = s.K = k*np.tanh(k); s.norm = (k + np.sinh(k)*np.cosh(k))/(2*k)
        qq = np.where(q == 0, 1e-9, q); T = np.tanh(qq)
        D = (qq - K*T)/(qq*(K - qq*T))
        reg = D - 1/s.norm/(k*k - qq*qq)
        near = abs(qq - k) < 1e-5
        if near.any():
            g = lambda p: (p - K*np.tanh(p))/(p*(K - p*np.tanh(p))) - 1/s.norm/(k*k - p*p)
            reg[near] = .5*(g(k + 1e-3) + g(k - 1e-3))
        a = 2.1*R; W = a*(qq*jv(1, qq*a)*y0(k*a) - k*jv(0, qq*a)*y1(k*a))
        den = np.where(near, 1, qq*qq - k*k)
        pole = np.where(near, 0, (np.pi/2*W - 1)/den)
        if near.any():
            h = lambda p: (np.pi/2*a*(p*jv(1, p*a)*y0(k*a) - k*jv(0, p*a)*y1(k*a)) - 1)/(p*p - k*k)
            pole[near] = .5*(h(k + 1e-3) + h(k - 1e-3))
        s.D = reg + pole/s.norm
        s.post = post
        if post:
            s.modes = []; ring = (s.r > .98*rin) & (s.r < 1.02*R); r = np.where(ring, s.r, rin); s.ring = ring
            for j in range(nm[1] + 1):
                p = k if j == 0 else brentq(lambda x: K*np.cos(x) + x*np.sin(x), (j - .5)*np.pi, j*np.pi)
                nrm = s.norm if j == 0 else .5*(1 + np.sin(2*p)/(2*p))
                for n in range(nm[0] + 1):
                    en = 1 if n == 0 else 2; C, Sn = np.cos(n*s.th), np.sin(n*s.th)
                    if j == 0: f, fp, c, resp = yv(n, k*r), k*yvp(n, k*r), en/(4*nrm), -jvp(n, k*post)/yvp(n, k*post)
                    else: f, fp, c, resp = kv(n, p*r), p*kvp(n, p*r), -en/(2*np.pi*nrm), -ivp(n, p*post)/kvp(n, p*post)
                    ct, st = np.cos(s.th), np.sin(s.th)
                    s.modes.append((j, n, p, c, resp, f*C*ring, (fp*C*ct + n*f/r*Sn*st)*ring, (fp*C*st - n*f/r*Sn*ct)*ring))
        s.inside = s.r < R; s.low = q < cut      # wave numbers above the cut are removed
    def grad(s, f):
        F = np.fft.fft2(f); return np.fft.ifft2(1j*s.dkx*F).real, np.fft.ifft2(1j*s.dky*F).real
    def div(s, a, b):
        return np.fft.ifft2(1j*s.dkx*np.fft.fft2(a) + 1j*s.dky*np.fft.fft2(b)).real
    def solve(s, eta, phase, tol=1e-13, itmax=200):
        """phase 'c' or 's': incident cos kx or sin kx, or (U, Ux, Uy) at z = -1.  Returns sigma, the bed trace v and grad v."""
        k = s.k; o = np.zeros_like(s.x)
        if phase == 'c': U, Ux, Uy = np.cos(k*s.x), -k*np.sin(k*s.x), o
        elif phase == 's': U, Ux, Uy = np.sin(k*s.x), k*np.cos(k*s.x), o
        else: U, Ux, Uy = phase
        m = np.sinh(k*eta)/k; bx, by = m*Ux, m*Uy; sig = s.div(bx, by); s.c = {}
        X, F = [], []
        for it in range(itmax):
            S = np.fft.fft2(sig)*s.low; B = s.D*S; fx, fy = bx.copy(), by.copy(); s.respond(sig, phase)
            for j, n, p, c, resp, f, gx, gy in (s.modes if s.post else []):
                q = s.c[j, n]*(m if j == 0 else np.sin(p*eta)/p); fx += q*gx; fy += q*gy
            fac = 1.; p = np.ones_like(eta)
            for j in range(s.order):
                fac /= (2*j + 1); p = p*eta; c = p*fac
                G = B*s.q**(2*j); fx += c*np.fft.ifft2(1j*s.dkx*G).real; fy += c*np.fft.ifft2(1j*s.dky*G).real
                fac /= (2*j + 2); p = p*eta; c = p*fac
                G = S*s.q**(2*j); fx += c*np.fft.ifft2(1j*s.dkx*G).real; fy += c*np.fft.ifft2(1j*s.dky*G).real
            new = s.div(fx, fy); res = new - sig; err = abs(res).max()
            if err < tol: sig = new; break
            X.append(new); F.append(res); X, F = X[-7:], F[-7:]          # Anderson acceleration of the iteration
            if len(F) > 1:
                dF = np.array([(F[i + 1] - F[i]).ravel() for i in range(len(F) - 1)]); dX = [X[i + 1] - X[i] for i in range(len(X) - 1)]
                c = np.linalg.lstsq(dF.T, F[-1].ravel(), rcond=1e-10)[0]; new = X[-1] - sum(a*b for a, b in zip(c, dX))
            sig = new
        S = np.fft.fft2(sig)*s.low; B = s.D*S; v = np.cosh(k*eta)*U; fac = 1.; p = np.ones_like(eta); px, py = 0., 0.
        for j in range(s.order):
            v = v + p*fac*np.fft.ifft2(B*s.q**(2*j)).real; fac /= (2*j + 1); p = p*eta
            v = v + p*fac*np.fft.ifft2(S*s.q**(2*j)).real; fac /= (2*j + 2); p = p*eta
        s.it, s.err = it, err; wx, wy = s.grad(v - U)      # U is not periodic on the grid: its gradient is exact
        if s.post:
            ex, ey = s.grad(eta)
            for j, n, p, c, resp, f, gx, gy in s.modes:
                z, dz = (np.cosh(k*eta), k*np.sinh(k*eta)) if j == 0 else (np.cos(p*eta), -p*np.sin(p*eta))
                v = v + s.c[j, n]*f*z; wx = wx + s.c[j, n]*(gx*z + f*dz*ex); wy = wy + s.c[j, n]*(gy*z + f*dz*ey)
        return sig, v, Ux + wx, Uy + wy
    def respond(s, sig, phase):
        """amplitudes of the field of the post for the present source sigma on the bed"""
        if not s.post: return
        for j, n, p, c, resp, f, gx, gy in s.modes:
            a = c*(sig*f).sum()*s.dx**2
            if j == 0:
                if phase == 'c' and n % 2 == 0: a += (1 if n == 0 else 2)*(-1)**(n//2)
                if phase == 's' and n % 2 == 1: a += 2*(-1)**((n - 1)//2)
            s.c[j, n] = resp*a
    def post_far(s, n):
        """contribution of the post to the source moment with J_n(kr) cos(n theta)"""
        return 4*s.norm/(1 if n == 0 else 2)*s.c[0, n] if s.post and n <= max(m[1] for m in s.modes) else 0.
    def tests(s, nmax):
        """phi_n = J_n(kr) cos(n theta)/J_n-scale and gradients on the disc, n = 0..nmax."""
        k = s.k; r = np.where(s.r == 0, 1e-12, s.r); c, d = np.cos(s.th), np.sin(s.th); out = []
        for n in range(nmax + 1):
            q = max(abs(jv(n, k*np.linspace(0, s.R, 200)))); J, Jp = jv(n, k*r)/q, k*jvp(n, k*r)/q
            C, Sn = np.cos(n*s.th), np.sin(n*s.th)
            out.append((J*C, (Jp*C*c + n*J/r*Sn*d)*s.inside, (Jp*C*d - n*J/r*Sn*c)*s.inside, q))
        return out
