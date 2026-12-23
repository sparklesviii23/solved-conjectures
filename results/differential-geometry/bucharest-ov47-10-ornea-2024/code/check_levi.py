r"""Numerical sanity check for the OV Question 47.10 counterexample.

Phi_a(z) = (|z|^2 + 4 Re(z1 z2)) * |z|^(2(a-1)) on C^n \ 0.
Checks: (1) min eigenvalue of the Levi matrix d^2 Phi/dz_j dzbar_k on the unit sphere,
(2) Phi_a(1,-1,0..)/2^a = -1 < 0, (3) the analytic lower bound 1 - |b|(9 + 3|b-1|).
"""
import sys
import numpy as np
import sympy as sp

def levi_fn(n):
    z = sp.symbols(f"z1:{n+1}")
    w = sp.symbols(f"w1:{n+1}")  # w = conj(z), treated as independent
    a = sp.symbols("a", positive=True)
    r = sum(z[j]*w[j] for j in range(n))
    phi = (r + 2*(z[0]*z[1] + w[0]*w[1])) * r**(a-1)
    H = sp.Matrix(n, n, lambda j, k: sp.diff(phi, z[j], w[k]))
    return sp.lambdify((z, w, a), H, "numpy")

def min_eig(f, n, a, N, rng):
    worst = np.inf
    for _ in range(N):
        x = rng.normal(size=n) + 1j*rng.normal(size=n)
        x /= np.linalg.norm(x)
        H = np.array(f(tuple(x), tuple(np.conj(x)), a), dtype=complex)
        H = (H + H.conj().T)/2
        worst = min(worst, np.linalg.eigvalsh(H)[0])
    return worst

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for n in (2, 3):
        f = levi_fn(n)
        for a in (0.95, 1.0, 1.05, 21/20, 1.1, 1.2, 1.3, 1.5):
            m = min_eig(f, n, a, 20000, rng)
            b = a - 1
            bound = 1 - abs(b)*(9 + 3*abs(b-1))
            print(f"n={n} a={a:.3f} min Levi eig on sphere ~ {m:.4f}  analytic lower bound {bound:.4f}")
    # sign
    a = 21/20
    p = np.array([1, -1])/np.sqrt(2)
    val = (1 + 4*np.real(p[0]*p[1]))
    print("Phi_a at (1,-1)/sqrt2 =", val, "(|z|=1)")
