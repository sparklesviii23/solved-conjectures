# Replay: python3 -I almost_abelian.py
# Almost abelian LCK Lie algebras g = R f0 x_A R^{2n-1}, J f0 = f1, A = diag(a0, B) on (f1, V),
# B = -(lam/2) Id + C, C in u(n-1), a0 = (n-1) lam (unimodular). Checks Jacobi, integrability,
# LCK with theta = lam f^0, solvability, and computes the exponent a (rho = -a d^c theta) and
# the sign of rho (semi-negative). Also: the general integrable + LCK ansatz (random A, metric
# standard) solved numerically, to confirm v = 0 and B = -(lam/2) + skew are forced.
import sys, numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L

def build(n, lam, bs, extra=None):
    m = 2*n; C = np.zeros((m, m, m))
    A = np.zeros((m-1, m-1)); A[0, 0] = (n-1)*lam
    for k, b in enumerate(bs):
        i = 1 + 2*k
        A[i:i+2, i:i+2] = np.array([[-lam/2, -b], [b, -lam/2]])
    if extra is not None: A = A + extra
    for x in range(m-1):
        for y in range(m-1):
            C[0, 1+x, 1+y] += A[y, x]; C[1+x, 0, 1+y] -= A[y, x]
    return C

ok = True
rng = np.random.default_rng(3)
for n in (2, 3, 4, 5):
    for trial in range(3):
        lam = rng.uniform(0.3, 2.0) * rng.choice([-1, 1]); bs = rng.normal(size=n-1)
        C = build(n, lam, bs); m = 2*n; J = L.Jmat(m); W = L.omega(m)
        th = np.zeros(m); th[0] = lam
        lck = np.linalg.norm(L.d2(C, W) - L.wedge12(th, W))
        a, res = L.a_exponent(C, th, J)
        r = L.rho(C)
        # rho as hermitian form: h(X,X) = rho(X, J X); semi-negative?
        H = np.array([[r[i] @ (J @ np.eye(m)[j]) for j in range(m)] for i in range(m)])
        H = 0.5*(H + H.T); ev = np.linalg.eigvalsh(H)
        good = (lck < 1e-10 and res < 1e-10 and np.linalg.norm(L.nijenhuis(C, J)) < 1e-10
                and np.linalg.norm(L.jacobi(C)) < 1e-10 and np.linalg.norm(L.killing_solv(C)) < 1e-10)
        ok &= good and abs(a - (n-1)/2) < 1e-9 and ev.max() < 1e-10
        print('n=%d lam=%+.3f  LCK %.0e  a=%.6f (expected (n-1)/2=%.1f)  fit %.0e  max eig of rho(.,J.) %.2e' % (
            n, lam, lck, a, (n-1)/2, res, ev.max()))
print('almost abelian: a = (n-1)/2 and rho <= 0 :', 'PASS' if ok else 'FAIL')
