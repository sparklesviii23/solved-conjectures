# Counterexample to the literal Conjecture 1.5 (OVV arXiv:1504.01501) on the Hopf manifold
# (C^n\0)/<z -> lam z>, lam>1 real, n=2.  Checks:
#  (1) beta = q dbar L + conj(q) d L  (L = log|z|^2, q holomorphic homogeneous quadratic) has
#      d beta = eta := dd^c(p L), p = Im q, d^c = i(dbar - d)  [so dd^c = 2i d dbar];
#  (2) eta is a real (1,1)-form (J-invariant);
#  (3) beta and eta are homogeneous of degree 2 under real dilations (automorphic of the weight of Omega);
#  (4) eps0 = sup{eps : Omega + eps*eta > 0}, Omega = dd^c(|z|^2/2) = i sum dz_j ^ dzbar_j  (sampled on S^3).
import sympy as sp, numpy as np, itertools
x1, y1, x2, y2, t = sp.symbols('x1 y1 x2 y2 t', real=True)
X = [x1, y1, x2, y2]
z1, z2 = x1 + sp.I*y1, x2 + sp.I*y2
r2 = x1**2 + y1**2 + x2**2 + y2**2
L = sp.log(r2)

def dz(f, j):   # d/dz_j
    xs, ys = [(x1, y1), (x2, y2)][j]
    return (sp.diff(f, xs) - sp.I*sp.diff(f, ys))/2
def dzb(f, j):
    xs, ys = [(x1, y1), (x2, y2)][j]
    return (sp.diff(f, xs) + sp.I*sp.diff(f, ys))/2
# complex 1-form sum a_j dz_j + b_j dzbar_j  -> real coefficients on dx1,dy1,dx2,dy2
def to_real(a, b):
    out = []
    for j in range(2):
        out += [a[j] + b[j], sp.I*(a[j] - b[j])]
    return out
def d1(beta):   # exterior derivative of real-coefficient 1-form, returns dict (a<b)
    return {(a, b): sp.simplify(sp.diff(beta[b], X[a]) - sp.diff(beta[a], X[b])) for a, b in itertools.combinations(range(4), 2)}
def dc(f):      # d^c f = i(dbar f - d f)
    return to_real([-sp.I*dz(f, j) for j in range(2)], [sp.I*dzb(f, j) for j in range(2)])

for name, q in [("z1^2", z1**2), ("z1 z2", z1*z2), ("i z1^2 + z2^2", sp.I*z1**2 + z2**2)]:
    q = sp.expand(q)
    p = sp.simplify(sp.im(q))
    beta = [sp.simplify(c) for c in to_real([sp.conjugate(q)*dz(L, j) for j in range(2)], [q*dzb(L, j) for j in range(2)])]
    eta = d1([sp.simplify(c) for c in dc(p*L)])
    dbeta = d1(beta)
    ok1 = all(sp.simplify(dbeta[k] - eta[k]) == 0 for k in eta)
    real = all(sp.simplify(sp.im(c)) == 0 for c in beta)
    # J on R^4: J d/dx = d/dy ; (1,1) iff eta(JX,JY) = eta(X,Y)
    M = sp.zeros(4, 4)
    for (a, b), v in eta.items(): M[a, b] = v; M[b, a] = -v
    Jm = sp.Matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])
    ok2 = sp.simplify(Jm.T*M*Jm - M) == sp.zeros(4, 4)
    sub = {x1: t*x1, y1: t*y1, x2: t*x2, y2: t*y2}
    ok3 = all(sp.simplify(c.subs(sub, simultaneous=True) * t - t**2 * c) == 0 for c in beta)  # beta coefficient scales t^1, dx scales t
    ok3e = all(sp.simplify(v.subs(sub, simultaneous=True) - v) == 0 for v in eta.values())     # eta coeff degree 0 => form degree 2
    # positivity: metric g_eta(X,Y) = eta(X, JY); Omega <-> identity metric (Omega = sum dx^dy) -> g = 2*I? compute both
    Om = sp.zeros(4, 4); Om[0, 1] = 1; Om[1, 0] = -1; Om[2, 3] = 1; Om[3, 2] = -1
    gO = Om*Jm; gE = M*Jm
    fE = sp.lambdify(X, gE, 'numpy'); gOn = np.array(gO, dtype=float)
    rng = np.random.default_rng(0); worst = 0.0
    for _ in range(20000):
        v = rng.normal(size=4); v /= np.linalg.norm(v)
        H = np.array(fE(*v), dtype=complex).real
        H = (H + H.T)/2
        ev = np.linalg.eigvalsh(np.linalg.solve(np.linalg.cholesky(gOn).T, np.linalg.solve(np.linalg.cholesky(gOn), H).T))
        worst = max(worst, abs(ev).max())
    print(f"q={name}: beta real {real}; d beta = eta {ok1}; eta (1,1) {ok2}; beta,eta weight-2 homogeneous {ok3 and ok3e};"
          f" max|eig(eta wrt Omega)| on S^3 ~ {worst:.4f} -> Omega+eps*eta > 0 for |eps| < {1/worst:.4f}")
    # sanity: symmetric metric of Omega positive
print("g_Omega =", np.array(gO, dtype=float).tolist())
