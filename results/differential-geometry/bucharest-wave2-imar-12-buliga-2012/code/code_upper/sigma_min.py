"""Uniform surjectivity of the Heisenberg endpoint differential on the set S of unit-length
minimising controls u_{phi,c}(t) = (cos(phi+ct), sin(phi+ct)), t in [0,1], |c| <= 2pi.
D F_0(u) v = int_0^1 [ v1, v2, (x(t) v2 - y(t) v1)/2 + (transport of later z-increments) ] ...
computed exactly: F_0(u) = (int u1, int u2, 1/2 int (x u2 - y u1)), so
  dF = ( int v1, int v2, 1/2 int (x v2 - y v1) + 1/2 int (X v_?) ) ; we use the closed form
  d z = int_0^1 v1(t) * ( -(y(t) - ... ) ) -- easier: discretise and differentiate exactly.
Piecewise-constant discretisation with N pieces; L^2 normalisation: sigma_L2 = sigma_euclid * sqrt(N).
"""
import numpy as np


def endpoint(U):  # U: (N,2) piecewise-constant control on [0,1]
    N = len(U)
    h = 1.0 / N
    x = y = z = 0.0
    for a, b in U:
        dx, dy = a * h, b * h
        z += 0.5 * (x * dy - y * dx)
        x += dx
        y += dy
    return np.array([x, y, z])


def jac(U):
    # exact: F linear in x,y parts; z bilinear. Use exact derivative via formula
    N = len(U)
    h = 1.0 / N
    X = np.concatenate([[0], np.cumsum(U[:, 0] * h)])
    Y = np.concatenate([[0], np.cumsum(U[:, 1] * h)])
    J = np.zeros((3, 2 * N))
    xe, ye = X[-1], Y[-1]
    for k in range(N):
        J[0, 2 * k] = h
        J[1, 2 * k + 1] = h
        # z = 1/2 sum_k (X_k dY_k - Y_k dX_k); dX_k = U_k0 h. derivative wrt U_k0:
        #   -1/2 Y_k h  + 1/2 h * sum_{j>k} dY_j = 1/2 h (-(Y_k) + (ye - Y_{k+1}))
        J[2, 2 * k] = 0.5 * h * (-Y[k] + (ye - Y[k + 1]))
        J[2, 2 * k + 1] = 0.5 * h * (X[k] - (xe - X[k + 1]))
    return J


N = 400
t = (np.arange(N) + 0.5) / N
worst = np.inf
for c in np.linspace(-2 * np.pi, 2 * np.pi, 81):
    U = np.stack([np.cos(c * t), np.sin(c * t)], 1)  # phi=0 wlog (rotation symmetry)
    s = np.linalg.svd(jac(U), compute_uv=False)
    sig = s[-1] * np.sqrt(N)
    worst = min(worst, sig)
print(f"min over S of sigma_min(DF_0) in L^2 norm ~ {worst:.4f}  (N={N}); positive => uniform right inverse, mu <= {1/worst:.2f}")
