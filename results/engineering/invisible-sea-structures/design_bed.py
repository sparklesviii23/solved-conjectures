"""Design of a bed that is exactly invisible to the wave exp(ikx) in three dimensions.
Bed: m = sinh(k eta)/k = eps*eta0(t) + kappa, eta0 = (Lap^2 + 4k^2 d^2/dx^2) Theta (no scattering at first order).
Iteration of Theorem 5: for the present field find kappa = W*sum c_n g_n that removes all far-field modes except one
combination (the 90 degree wave cos ky); the parameter t then removes this last one.
The two beds in beds.npz (about one minute; several minutes):
  RR=6 NM=22 python design_bed.py bed 0.05 0.5 0.52 out.npz
  RR=10 RIN=1 POST=0.1 NG=288 CUT=18 NM=30 python design_bed.py post 0.1095 0.1096 out.npz"""
import sys
import numpy as np
from bed3d import Sea
import os
k, R, PW, PT = 1.0, float(os.environ.get('RR', 4)), int(os.environ.get('PW', 6)), int(os.environ.get('PT', 14))

def setup(N=int(os.environ.get("NG", 160)), cut=float(os.environ.get("CUT", 14)), nmax=int(os.environ.get('NM', 16)),
          post=float(os.environ.get('POST', 0)), rin=float(os.environ.get('RIN', 0))):
    s = Sea(k, R, N, cut=cut, post=post, rin=rin); s.T = s.tests(nmax); r2 = s.r**2; s.rin = rin
    b = np.clip(1 - ((s.r - (R + rin)/2)/((R - rin)/2))**2 if rin else 1 - r2/R**2, 0, None); s.W = b**PW; z = b**PT; s.E = []; q = s.r/R
    if rin: shapes = [(z*q**4*np.cos(4*s.th), .664)]                 # ring around the post
    else: shapes = [(z, 2.03), (z*q**4*np.cos(4*s.th), .085)]                                    # disc
    for t, c in shapes:
        e = np.fft.ifft2((s.q**4 - 4*k*k*s.kx**2)*np.fft.fft2(t)).real*(b > 0); s.E.append(e/c)      # height about 1
    s.star = z*np.cos(k*s.y)
    return s

def field(s, m):
    """observation functions g_n = grad v . grad phi_n on the bed and the far-field conditions"""
    eta = np.arcsinh(k*m)/k; out = []; pf = []
    for ph in 'cs':
        out.append(s.solve(eta, ph, tol=3e-14)); pf.append([s.post_far(n) for n in range(len(s.T))])
    g = [out[n % 2][2]*f[1] + out[n % 2][3]*f[2] for n, f in enumerate(s.T)]
    far = np.array([-(m*q).sum()*s.dx**2 + pf[n % 2][n]/s.T[n][3] for n, q in enumerate(g)])
    # the wave cos ky = J_0 + 2 J_2 cos 2 theta + 2 J_4 cos 4 theta + ... (90 degrees)
    side = (m*out[0][3]*k*np.sin(k*s.y)).sum()*s.dx**2 + sum((1 if n == 0 else 2)*pf[0][n] for n in range(0, len(s.T), 2))
    s.g0 = -(m*out[0][3]*k*np.sin(k*s.y)).sum()*s.dx**2
    return g, far, side

def solve_m(s, m0, kap=None, steps=14, verbose=False):
    kap = np.zeros_like(s.r) if kap is None else kap
    for it in range(steps):
        g, far, side = field(s, m0 + kap)
        n = len(g); G = np.array([[(s.W*a*b).sum() for b in g] for a in g])*s.dx**2
        e = np.array([(s.star*f[0]).sum()*s.dx**2 if i % 2 == 0 else 0. for i, f in enumerate(s.T)])
        M = np.block([[G, e[:, None]], [e[None, :], np.zeros((1, 1))]]); d = np.sqrt(np.r_[np.diag(G), 1e-2])
        # -int m g_n + ... : far_n = -int m g_n ; unknown change of kappa with lam*e_n left over
        A = np.linalg.lstsq(M/np.outer(d, d), np.r_[far, 0]/d, rcond=1e-13)[0]/d
        rest = far - e*A[-1]
        if verbose: print('  step', it, 'left over %.1e' % abs(rest).max(), 'side %.3e' % side, flush=True)
        if abs(rest).max() < 3e-13: break
        dk = s.W*sum(c*q for c, q in zip(A[:-1], g)); kap = kap + dk
        if verbose: print('     max dk %.2e' % abs(dk).max(), 'cond', '%.1e' % np.linalg.cond(M/np.outer(d, d)), flush=True)
    return kap, far, side

def design(s, bed, t0, t1, steps=12):
    """secant iteration for the parameter t of the family bed(t); returns the complete bed function m"""
    kap, _, a = solve_m(s, bed(t0)); print('  t %.8f  side %.3e' % (t0, a), flush=True)
    for i in range(steps):
        kap, far, b = solve_m(s, bed(t1), kap); print('  t %.8f  side %.3e  others %.1e' % (t1, b, abs(far).max()), flush=True)
        if abs(b) < 3e-14 or t1 == t0: break
        t0, a, t1 = t1, b, t1 - b*(t1 - t0)/(b - a)
    return bed(t1) + kap, t1, max(abs(far).max(), abs(b))

if __name__ == '__main__':
    # flat sea with an uneven bed: design_bed.py bed eps t0 t1 [file];  bed around a post: design_bed.py post eps0 eps1 [file]
    s = setup(); a = sys.argv
    if a[1] == 'bed': eps = float(a[2]); m, t, far = design(s, lambda t: eps*((1 - t)*s.E[0] + t*s.E[1]), float(a[3]), float(a[4])); out = a[5:]
    else: m, t, far = design(s, lambda t: t*s.E[0], float(a[2]), float(a[3])); out = a[4:]
    eta = np.arcsinh(k*m)/k
    print('t %.10f  height %.4f to %.4f  far field %.1e' % (t, eta.min(), eta.max(), far))
    if out: np.savez(out[0], cut=float(os.environ.get("CUT", 14)), post=s.post, rin=s.rin, eta=eta, k=k, R=R, L=s.L, t=t)
