"""Finite Blaschke model spaces: truncated Toeplitz operators, rho, ratio search.
Conventions follow arXiv:0909.0131: h_lambda normalised kernel of K_Theta,
rho_r(A)=sup ||A h_l||, rho_d(A)=sup ||A htilde_l|| = sup ||A^* h_l||, rho=max."""
import numpy as np
from scipy.optimize import minimize

def tm_basis(a, z):
    """Takenaka-Malmquist orthonormal basis of K_Theta evaluated at points z (array).
    returns E[j, k] = e_j(z_k)."""
    a = np.asarray(a, complex); z = np.asarray(z, complex)
    E = np.empty((len(a), z.size), complex)
    prod = np.ones(z.size, complex)
    for j, aj in enumerate(a):
        E[j] = np.sqrt(1 - abs(aj)**2) / (1 - np.conj(aj) * z) * prod
        prod = prod * (z - aj) / (1 - np.conj(aj) * z)
    return E

def blaschke(a, z):
    z = np.asarray(z, complex); B = np.ones(z.size, complex)
    for aj in a:
        B = B * (z - aj) / (1 - np.conj(aj) * z)
    return B

def tto_generators(a, M=8192):
    """T_j[n,m] = <e_j e_m, e_n> (matrix of A_{e_j} in TM basis)."""
    zeta = np.exp(2j * np.pi * np.arange(M) / M)
    E = tm_basis(a, zeta)
    n = len(a)
    T = np.einsum('jk,mk,nk->jnm', E, E, np.conj(E)) / M
    return T

def kernel_coeffs(a, lam):
    """coefficients of normalised h_lambda in TM basis: c = conj(e(lam))/norm."""
    E = tm_basis(a, lam)
    C = np.conj(E)
    C /= np.linalg.norm(C, axis=0, keepdims=True)
    return C  # shape n x G

def disk_grid(depths=np.arange(0, 12.01, 0.25), dens=2.0, maxpts=400):
    pts = [0j]
    for t in depths:
        r = 1 - 2.0**(-t)
        m = int(min(maxpts, max(8, dens * 2 * np.pi / (1 - r + 1e-12))))
        pts += list(r * np.exp(2j * np.pi * (np.arange(m) + 0.5 * (t % 0.5 > 0)) / m))
    m = maxpts
    pts += list(np.exp(2j * np.pi * np.arange(m) / m))  # boundary kernels
    return np.array(pts)

def build_A(T, th):
    n = T.shape[1]
    return np.tensordot(th[:n], T, 1) + np.tensordot(th[n:], np.conj(np.transpose(T, (0, 2, 1))), 1)

def rho_of(A, C):
    r = np.linalg.norm(A @ C, axis=0).max()
    d = np.linalg.norm(A.conj().T @ C, axis=0).max()
    return max(r, d), r, d

class Solver:
    def __init__(self, T, C):
        self.T = T; n = T.shape[1]; self.n = n
        TH = np.conj(np.transpose(T, (0, 2, 1)))
        # B[i] (n x 2n): A c_i = B[i] @ th ; Bp[i]: A^H c_i = Bp[i] @ conj(th)
        self.set_points(C)
        self.TH = TH
    def set_points(self, C):
        T = self.T; TH = np.conj(np.transpose(T, (0, 2, 1)))
        TC = np.einsum('jnm,mi->inj', T, C)
        THC = np.einsum('jnm,mi->inj', TH, C)
        self.B = np.concatenate([TC, THC], axis=2)
        self.Bp = np.concatenate([THC, TC], axis=2)
        self.C = C
    def solve(self, v, w, p=24, th0=None):
        n = self.n; T = self.T; TH = self.TH
        acoef = np.concatenate([np.einsum('n,jnm,m->j', np.conj(w), T, v),
                                np.einsum('n,jnm,m->j', np.conj(w), TH, v)])
        # theta = t0 + Z xi with acoef . theta = 1
        t0 = np.conj(acoef) / np.vdot(acoef, acoef)
        U, s, Vh = np.linalg.svd(acoef[None, :])
        Z = np.conj(Vh[1:]).T  # 2n x (2n-1)
        k = Z.shape[1]
        B, Bp = self.B, self.Bp
        def f(x):
            xi = x[:k] + 1j * x[k:]
            th = t0 + Z @ xi
            r1 = B @ th; r2 = Bp @ np.conj(th)
            q1 = np.einsum('in,in->i', r1.conj(), r1).real
            q2 = np.einsum('in,in->i', r2.conj(), r2).real
            qmax = max(q1.max(), q2.max())
            w1 = (q1 / qmax)**(p / 2 - 1); w2 = (q2 / qmax)**(p / 2 - 1)
            S = (w1 * q1 / qmax).sum() + (w2 * q2 / qmax).sum()
            F = np.sqrt(qmax) * S**(1 / p)
            # dF/dq_i = F/(p S) * (p/2) q_i^{p/2-1}/qmax^{p/2}
            coef = F / (2 * S * qmax)
            g1 = np.einsum('i,inj,in->j', w1, B.conj(), r1)  # sum w B^H r
            g2 = np.einsum('i,inj,in->j', w2, Bp.conj(), r2)
            gth = coef * (2 * g1)              # grad wrt Re/Im via complex vector
            gth2 = coef * (2 * g2)
            # theta = t0+Z xi: d/dxi_re = Re(Z^H g), d/dxi_im = Im(Z^H g) ; for conj part sign
            gre = (Z.conj().T @ gth).real + (Z.T @ gth2).real
            gim = (Z.conj().T @ gth).imag - (Z.T @ gth2).imag
            return F, np.concatenate([gre, gim])
        if th0 is None:
            x0 = np.zeros(2 * k)
        else:
            xi0 = Z.conj().T @ (th0 - t0)
            x0 = np.concatenate([xi0.real, xi0.imag])
        res = minimize(f, x0, jac=True, method='L-BFGS-B', options={'maxiter': 3000})
        xi = res.x[:k] + 1j * res.x[k:]
        return t0 + Z @ xi

def ratio_search(a, iters=8, M=8192, grid=None, fine=None, seed=0, p=24, verbose=False):
    rng = np.random.default_rng(seed)
    T = tto_generators(a, M)
    n = len(a)
    if grid is None: grid = disk_grid(np.arange(0, 10.01, 0.5), dens=1.0, maxpts=120)
    if fine is None: fine = disk_grid(np.arange(0, 14.01, 0.125), dens=3.0, maxpts=600)
    Cg = kernel_coeffs(a, grid); Cf = kernel_coeffs(a, fine)
    S = Solver(T, Cg)
    th = rng.normal(size=2 * n) + 1j * rng.normal(size=2 * n)
    best = 0; hist = []
    for it in range(iters):
        A = build_A(T, th)
        U, s, Vh = np.linalg.svd(A)
        v = np.conj(Vh[0]); w = U[:, 0]
        th = S.solve(v, w, p=p, th0=th / s[0])
        A = build_A(T, th)
        rf, rr, rd = rho_of(A, Cf)
        nrm = np.linalg.norm(A, 2)
        # add worst fine points to active set
        vals = np.maximum(np.linalg.norm(A @ Cf, axis=0), np.linalg.norm(A.conj().T @ Cf, axis=0))
        worst = np.argsort(vals)[-40:]
        S.set_points(np.concatenate([S.C, Cf[:, worst]], axis=1))
        hist.append((nrm / rf, nrm, rr, rd))
        if verbose: print(it, nrm / rf, nrm, rr, rd, flush=True)
        best = max(best, nrm / rf)
    return best, hist, th, T
