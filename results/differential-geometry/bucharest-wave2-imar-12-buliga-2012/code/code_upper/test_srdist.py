import numpy as np
from scipy.integrate import solve_ivp
from srdist import *

rng = np.random.default_rng(0)
# 1. closed-form endpoint vs ODE g' = g u(t) (s=+1,-1)
for s in (1, -1):
    G = LieSR(s)
    for _ in range(3):
        phi, c, ell, eps = rng.uniform(-3, 3), rng.uniform(-6, 6), rng.uniform(0.3, 2), 0.3
        L = eps * ell
        w = c / L
        n = G.e[0].shape[0]

        def rhs(t, Y):
            g = Y.reshape(n, n)
            u = G.alg([np.cos(phi + w * t), np.sin(phi + w * t), 0])
            return (g @ u).ravel()
        sol = solve_ivp(rhs, [0, L], np.eye(n).ravel(), rtol=1e-12, atol=1e-13)
        gode = sol.y[:, -1].reshape(n, n)
        print(f"s={s:+d} endpoint closed-form vs ODE: {np.max(np.abs(gode - G.endpoint(phi, c, ell, eps))):.2e}")
# 2. Heisenberg inverse vs closed-form endpoint
for _ in range(5):
    q = rng.uniform(-1, 1, 3)
    ph, c, L = heis_geod_params(q)
    print("heis inverse residual", np.max(np.abs(heis_endpoint(ph, c, L) - q)), " |c|<=2pi:", abs(c) <= 2 * np.pi)
# 3. Heisenberg minimality sanity: brute force over geodesics with |c| up to 4pi none shorter
# 4. vertical distance in SO(3) vs closed form t = 2 pi s', delta = 2pi(1-sqrt(1-s'^2))
G = LieSR(1)
for eps in (0.3, 0.1, 0.03):
    z = 0.05
    d, sol = G.dist_rescaled(np.zeros(3), np.array([0, 0, z]) + np.array([1e-9, 0, 0]), eps)
    delta = eps**2 * z
    sp_ = np.sqrt(1 - (1 - delta / (2 * np.pi))**2)
    print(f"eps={eps}: vertical d_eps={d:.12f} closed={2*np.pi*sp_/eps:.12f} heis={np.sqrt(4*np.pi*z):.12f}")
