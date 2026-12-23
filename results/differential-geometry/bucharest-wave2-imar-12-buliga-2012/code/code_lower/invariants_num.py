"""Numerical ABB invariants kappa(0), chi(0) of a frame (f1,f2) (nested central differences).
[f2,f1] = f0 + c1_12 f1 + c2_12 f2 (f0 Reeb, omega(f0)=1),
[f1,f0] = c1_01 f1 + c2_01 f2, [f2,f0] = c1_02 f1 + c2_02 f2,
kappa = f2(c1_12) - f1(c2_12) - (c1_12)^2 - (c2_12)^2 + (c2_01 - c1_02)/2,
chi = sqrt(-det S), S = sym. part of [[c1_01, c1_02],[c2_01, c2_02]]."""
import numpy as np
import sympy as sp
import perturb as P

H1, H2 = 2e-3, 2e-3


def build(F1, F2):
    f = sp.lambdify(P.VARS, [list(F1), list(F2)], "numpy")
    df = sp.lambdify(P.VARS, [F1.jacobian(P.VARS).tolist(), F2.jacobian(P.VARS).tolist()], "numpy")
    fr = lambda q: [np.array(v, float) for v in f(*q)]
    jac = lambda q: [np.array(v, float) for v in df(*q)]

    def f12(q):
        (a, b), (A, B) = fr(q), jac(q)
        return A @ b - B @ a  # [f2,f1] = Df1.f2 - Df2.f1

    def omega(q):
        a, b = fr(q)
        return np.linalg.inv(np.column_stack([a, b, f12(q)]))[2]

    def domega(q):
        G = np.array([(omega(q + H1 * e) - omega(q - H1 * e)) / (2 * H1) for e in np.eye(3)])  # G[i,j] = d_i om_j
        return G - G.T  # dom[i,j] = d_i om_j - d_j om_i

    def reeb(q):
        a, b = fr(q)
        g = f12(q)
        W = domega(q)
        Am = np.array([[a @ W @ a, b @ W @ a], [a @ W @ b, b @ W @ b]])
        rhs = np.array([g @ W @ a, g @ W @ b])
        c = np.linalg.solve(Am, rhs)
        return g - c[0] * a - c[1] * b, c

    def deriv(fun, q, v):
        return (fun(q + H2 * v) - fun(q - H2 * v)) / (2 * H2)

    q0 = np.zeros(3)
    a, b = fr(q0)
    f0, c12 = reeb(q0)
    Df0 = np.column_stack([deriv(lambda q: reeb(q)[0], q0, e) for e in np.eye(3)])
    A, B = jac(q0)
    br10 = Df0 @ a - A @ f0  # [f1,f0]
    br20 = Df0 @ b - B @ f0
    Minv = np.linalg.inv(np.column_stack([a, b, f0]))
    a01, a02 = Minv @ br10, Minv @ br20
    dc = lambda v: deriv(lambda q: reeb(q)[1], q0, v)
    kap = dc(b)[0] - dc(a)[1] - c12[0] ** 2 - c12[1] ** 2 + (a01[1] - a02[0]) / 2
    S = np.array([[a01[0], (a02[0] + a01[1]) / 2], [(a02[0] + a01[1]) / 2, a02[1]]])
    return kap, np.sqrt(max(-np.linalg.det(S), 0.0)), np.trace(S)


if __name__ == "__main__":
    print("Heisenberg            kappa, chi, tr =", build(P.X1, P.X2))
    E1, E2 = P.su2_exact_fields(1, order=12)
    print("SU(2) exact (s=1)     kappa, chi, tr =", build(E1, E2))
    Y = P.su2_pert()
    print("SU(2) weight-1 jet    kappa, chi, tr =", build(P.X1 + Y[0], P.X2 + Y[1]))
    for abc in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (-1, 0, 1)]:
        Y = P.gamma2_pert(*abc)
        print(f"normal form (a,b,c)={abc}: kappa, chi, tr =", build(P.X1 + Y[0], P.X2 + Y[1]))
