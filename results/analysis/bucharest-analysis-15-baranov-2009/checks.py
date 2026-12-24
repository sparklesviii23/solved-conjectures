"""Replayable checks for answer.md (not peer reviewed).
N1: matrix formula <A h_m,h_n> = (x_n + conj(y_m)) G_nm at zeros of a Blaschke product.
N3: Proposition 3 (high-power divisors): rho_r(A_{conj u}) <= (M+1)^{-1/2}, ||A_{conj u}|| = 1.
N2: Theorem 4 constant for zeros tanh(n s), |n|<=K (finite sections) vs ratio found by search (rho_r only)."""
import sys; sys.path.insert(0, '.')
import numpy as np, ttolib as L, ttoexact as X
from scipy.optimize import minimize
rng = np.random.default_rng(0)
Mq = 8192; zeta = np.exp(2j*np.pi*np.arange(Mq)/Mq)
print('== N1 matrix formula ==')
a = np.array([0.5, 0.3j, -0.6+0.1j, 0.8, -0.2-0.7j])
# symbol phi = phi_+ + conj(phi_-) with phi_pm random polynomials (any H^2 functions)
cp = rng.normal(size=6)+1j*rng.normal(size=6); cm = rng.normal(size=6)+1j*rng.normal(size=6)
pp = lambda z: np.polyval(cp, z); pm = lambda z: np.polyval(cm, z)
phi = pp(zeta) + np.conj(pm(zeta))
H = np.sqrt(1-abs(a)[:, None]**2)/(1-np.conj(a)[:, None]*zeta[None, :])   # h_n on T
lhs = np.einsum('k,mk,nk->nm', phi, H, np.conj(H))/Mq                     # <phi h_m, h_n> (= <A h_m,h_n>)
G = np.sqrt(np.outer(1-abs(a)**2, 1-abs(a)**2))/(1-a[:, None]*np.conj(a)[None, :])  # G[n,m]=<h_m,h_n>
rhs = (pp(a)[:, None] + np.conj(pm(a))[None, :])*G
print('max |lhs-rhs| =', np.abs(lhs-rhs).max())
print('== N3 high-power divisor ==')
for (al, be, N1, N2) in [(0.3, -0.5j, 4, 6), (0.0, 0.6, 8, 8), (0.2+0.2j, -0.4, 12, 10)]:
    zeros = [al]*N1 + [be]*N2
    M = min(N1, N2) - 1
    E = L.tm_basis(zeros, zeta)
    b = lambda z, c: (z-c)/(1-np.conj(c)*z)
    u = b(zeta, al)**(N1-1)*b(zeta, be)**(N2-1)     # Theta = u w, w = b_al b_be, w^{M+1} | Theta
    Au = np.einsum('k,mk,nk->nm', u, E, np.conj(E))/Mq
    A = Au.conj().T                                  # A_{conj u}
    lam = L.disk_grid(np.arange(0, 12.01, 0.25), dens=2.0, maxpts=800)
    C = L.kernel_coeffs(zeros, lam)
    rr = np.linalg.norm(A@C, axis=0).max(); rd = np.linalg.norm(A.conj().T@C, axis=0).max()
    print(f'N1={N1} N2={N2} M={M}: ||A||={np.linalg.norm(A,2):.6f} rho_r={rr:.4f} bound={(M+1)**-0.5:.4f} rho_d={rd:.4f}')
print('== N2 Theorem 4 on tanh(n s) sections, rho_r only ==')
class SolverR(L.Solver):
    def set_points(self, C):
        super().set_points(C); self.Bp = np.zeros_like(self.B[:1])   # drop adjoint tests -> minimise rho_r only
for s in [0.8]:
    r = np.tanh(s)
    for K in [3, 6, 10]:
        a = np.tanh(s*np.arange(-K, K+1))
        T, R, Kg = X.setup(a)
        G = np.cosh(s*(np.arange(-K, K+1)[:, None]-np.arange(-K, K+1)[None, :]))**-1
        nG = np.linalg.norm(G, 2); nGi = np.linalg.norm(np.linalg.inv(G), 2)
        Lc = np.sqrt(nG)*((1-r*r)**-0.5+1)
        j = np.arange(-2*K, 2*K+1); S = (abs(j)/np.cosh(j*s)).sum()
        Cbound = nGi*(Lc*S + nG**1.5)
        smax = np.log2(2/(1-np.tanh(s*K)))
        w = lambda z: 1j*(1+z)/(1-z)
        # grid: disk grid adapted to the diameter
        grid = np.concatenate([np.tanh(np.linspace(-s*K-2, s*K+2, 81)) + 0j,
                               X.hp_grid(-smax-2, smax+2, ds=0.5, U=(4, 9), extra=(16,))])
        fine = np.concatenate([np.tanh(np.linspace(-s*K-3, s*K+3, 801)) + 0j,
                               X.hp_grid(-smax-3, smax+3, ds=0.125, U=(8, 33), extra=(12, 24, 64))])
        fine = np.concatenate([fine, (fine*np.exp(0.5j)), np.exp(2j*np.pi*np.arange(720)/720)])
        Cg = X.kcoef(a, R, grid); Cf = X.kcoef(a, R, fine)
        n = len(a); best = 0
        for rs in range(3):
            Sv = SolverR(T, Cg); th = rng.normal(size=2*n)+1j*rng.normal(size=2*n)
            for it in range(6):
                A = L.build_A(T, th); U_, sv, Vh = np.linalg.svd(A)
                th = Sv.solve(np.conj(Vh[0]), U_[:, 0], p=24, th0=th/sv[0])
                A = L.build_A(T, th)
                rr = np.linalg.norm(A@Cf, axis=0).max(); best = max(best, np.linalg.norm(A, 2)/rr)
                vals = np.linalg.norm(A@Cf, axis=0)
                Sv.set_points(np.concatenate([Sv.C, Cf[:, np.argsort(vals)[-30:]]], axis=1))
        print(f's={s} K={K} n={n}: search sup||A||/rho_r >= {best:.3f} ; proven bound C <= {Cbound:.1f}', flush=True)
