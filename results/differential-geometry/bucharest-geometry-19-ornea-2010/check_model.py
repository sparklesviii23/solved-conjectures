# Replay: python3 -I check_model.py
# Exact check of the model (h_{2n-1} + R, J_st, omega = e^{01} + sum x^k ^ y^k, theta = lambda e^0):
# Jacobi, integrability, d theta = 0, d omega = theta ^ omega, psi = tr(J ad) = 0, nilpotency,
# Lee field U = lambda e0 central.  Basis order e0 = T, e1 = Z, then (X_k, Y_k); J e0 = e1, J X_k = Y_k.
import sympy as sp, itertools
lam = sp.symbols('lambda', positive=True)
def model(n):
    m = 2*n
    C = [[[0]*m for _ in range(m)] for _ in range(m)]
    for k in range(n-1):
        X, Y = 2+2*k, 3+2*k
        C[X][Y][1] = lam; C[Y][X][1] = -lam                 # [X_k, Y_k] = lambda Z
    J = sp.zeros(m)
    for k in range(n): J[2*k+1, 2*k] = 1; J[2*k, 2*k+1] = -1
    W = sp.zeros(m)
    for k in range(n): W[2*k, 2*k+1] = 1; W[2*k+1, 2*k] = -1
    th = [lam] + [0]*(m-1)
    br = lambda X, Y: [sum(X[i]*Y[j]*C[i][j][k] for i in range(m) for j in range(m)) for k in range(m)]
    E = [[1 if i == j else 0 for i in range(m)] for j in range(m)]
    Jv = lambda X: list(J*sp.Matrix(X))
    ok = True
    for a, b, c in itertools.product(range(m), repeat=3):
        jac = [sp.simplify(p+q+r) for p, q, r in zip(br(E[a], br(E[b], E[c])), br(E[b], br(E[c], E[a])), br(E[c], br(E[a], E[b])))]
        ok &= all(t == 0 for t in jac)
        # d omega (X,Y,Z) = -w([X,Y],Z) + w([X,Z],Y) - w([Y,Z],X)
        w = lambda P, Q: (sp.Matrix(P).T*W*sp.Matrix(Q))[0]
        dw = -w(br(E[a], E[b]), E[c]) + w(br(E[a], E[c]), E[b]) - w(br(E[b], E[c]), E[a])
        tw = th[a]*W[b, c] - th[b]*W[a, c] + th[c]*W[a, b]
        ok &= sp.simplify(dw - tw) == 0
    for a, b in itertools.product(range(m), repeat=2):
        N = [p-q-r-s for p, q, r, s in zip(br(Jv(E[a]), Jv(E[b])), Jv(br(Jv(E[a]), E[b])), Jv(br(E[a], Jv(E[b]))), br(E[a], E[b]))]
        ok &= all(sp.simplify(t) == 0 for t in N)
        ok &= sum(th[k]*br(E[a], E[b])[k] for k in range(m)) == 0
    ad = lambda i: sp.Matrix(m, m, lambda k, j: C[i][j][k])
    psi = [sp.simplify((J*ad(i)).trace()) for i in range(m)]
    nil = all((ad(i)**m).is_zero_matrix for i in range(m))
    central = all(t == 0 for j in range(m) for t in br(E[0], E[j]))
    return ok, psi, nil, central
for n in (2, 3, 4):
    ok, psi, nil, central = model(n)
    print('n=%d  Jacobi+Nijenhuis+LCK: %s  psi=%s  nilpotent: %s  U central: %s' % (n, ok, psi, nil, central))
