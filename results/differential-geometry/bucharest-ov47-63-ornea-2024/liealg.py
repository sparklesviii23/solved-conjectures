# Lie-algebra tools for OV Question 47.63, part 3 (n >= 3 search).
# Hermitian Lie algebra on R^{2n}: standard J (J e_{2k-1} = e_{2k}), standard metric,
# omega = sum e^{2k-1,2k}. Brackets C[i,j,:] = [e_i,e_j].
# Chern-Ricci form of the invariant metric: rho = c0 * d(Im beta), d sigma = beta ^ sigma,
# sigma = zeta_1 ^ ... ^ zeta_n, zeta_k = e^{2k-1} + i e^{2k}. c0 is calibrated on the Hopf
# surface R + su(2) so that rho = -a d^c theta with a = -n/2 (proof.md normalisation),
# d^c theta := d(theta o J).
import numpy as np, itertools

def Jmat(m):
    J = np.zeros((m, m))
    for k in range(m // 2):
        J[2*k+1, 2*k] = 1.0   # J e_{2k} = e_{2k+1} (0-based)
        J[2*k, 2*k+1] = -1.0
    return J

def omega(m):
    w = np.zeros((m, m))
    for k in range(m // 2):
        w[2*k, 2*k+1] = 1; w[2*k+1, 2*k] = -1
    return w

def br(C, X, Y):
    return np.einsum('i,j,ijk->k', X, Y, C)

def d1(C, a):            # (d a)(e_i,e_j) = -a([e_i,e_j])
    return -np.einsum('ijk,k->ij', C, a)

def d2(C, b):            # (d b)(X,Y,Z) = -b([X,Y],Z) + b([X,Z],Y) - b([Y,Z],X)
    T = -np.einsum('ijk,kl->ijl', C, b)
    return T - T.transpose(0, 2, 1) + T.transpose(2, 0, 1)

def wedge11(a, b):       # (a^b)(X,Y) = a(X)b(Y)-a(Y)b(X)
    return np.outer(a, b) - np.outer(b, a)

def wedge12(a, b):       # (a^b)(X,Y,Z) = a(X)b(Y,Z) - a(Y)b(X,Z) + a(Z)b(X,Y)
    return (np.einsum('i,jk->ijk', a, b) - np.einsum('j,ik->ijk', a, b)
            + np.einsum('k,ij->ijk', a, b))

def nijenhuis(C, J):
    m = J.shape[0]; E = np.eye(m); out = []
    for i in range(m):
        for j in range(i+1, m):
            X, Y = E[i], E[j]
            N = (br(C, J@X, J@Y) - J@br(C, J@X, Y) - J@br(C, X, J@Y) - br(C, X, Y))
            out.append(N)
    return np.concatenate(out)

def jacobi(C):
    m = C.shape[0]
    T = np.einsum('ijk,klm->ijlm', C, C)   # [[e_i,e_j],e_l]
    S = T + T.transpose(1, 2, 0, 3) + T.transpose(2, 0, 1, 3)
    return S.ravel()

def ad(C, X):            # matrix of ad_X: column j = [X,e_j]
    return np.einsum('i,ijk->kj', X, C)

def killing_solv(C):     # Cartan: solvable iff B(g,[g,g]) = 0
    m = C.shape[0]; E = np.eye(m)
    A = [ad(C, E[i]) for i in range(m)]
    B = np.array([[np.trace(A[i] @ A[j]) for j in range(m)] for i in range(m)])
    return np.einsum('ij,klj->ikl', B, C).ravel()

def beta_vec(C):
    """b_j with d sigma (Zbar_j, Z_1..Z_n) = b_j, sigma(Z_1..Z_n)=1; returns Im(beta) as real 1-form."""
    m = C.shape[0]; n = m // 2; E = np.eye(m)
    Z = [0.5*(E[2*k] - 1j*E[2*k+1]) for k in range(n)]
    Zb = [0.5*(E[2*k] + 1j*E[2*k+1]) for k in range(n)]
    zeta = [E[2*k] + 1j*E[2*k+1] for k in range(n)]
    Cc = C.astype(complex)
    def sig(vs):
        return np.linalg.det(np.array([[zeta[k] @ v for v in vs] for k in range(n)]))
    def dsig(vs):        # (d sigma)(V_0..V_n)
        tot = 0
        for i in range(len(vs)):
            for l in range(i+1, len(vs)):
                rest = [vs[r] for r in range(len(vs)) if r not in (i, l)]
                tot += (-1)**(i+l) * sig([np.einsum('i,j,ijk->k', vs[i], vs[l], Cc)] + rest)
        return tot
    b = [dsig([Zb[j]] + Z) for j in range(n)]
    beta = sum(b[j]*np.conj(zeta[j]) for j in range(n))   # beta = sum b_j zetabar_j
    return np.imag(beta)

C0 = None
def rho(C):
    return C0 * d1(C, beta_vec(C))

def dc_theta(C, th, J):
    return d1(C, th @ J)     # (theta o J)(X) = theta(J X): row vector th @ J

def hopf_surface():
    C = np.zeros((4, 4, 4))
    def s(i, j, k, v=1.0): C[i, j, k] += v; C[j, i, k] -= v
    s(2, 3, 1); s(3, 1, 2); s(1, 2, 3)   # su(2) on e2,e3,e4 (0-based 1,2,3)
    return C

def calibrate():
    global C0
    C = hopf_surface(); J = Jmat(4); w = omega(4)
    th = np.array([1.0, 0, 0, 0])
    assert np.allclose(d2(C, w), wedge12(th, w)), 'Hopf LCK'
    assert np.allclose(nijenhuis(C, J), 0) and np.allclose(jacobi(C), 0)
    r = d1(C, beta_vec(C)); dct = dc_theta(C, th, J)
    # want rho = -a dc theta with a = -n/2 = -1, i.e. rho = dct
    k = np.nonzero(np.abs(dct) > 1e-9)
    ratio = r[k] / dct[k]
    assert np.allclose(ratio, ratio[0])
    C0 = 1.0 / ratio[0]
    return C0, dct

calibrate()

def a_exponent(C, th, J):
    """Return (a, residual): best a with rho = -a dc theta; residual of the fit."""
    r = rho(C); dct = dc_theta(C, th, J)
    den = np.sum(dct*dct)
    if den < 1e-14: return None, np.linalg.norm(r)
    a = -np.sum(r*dct)/den
    return a, np.linalg.norm(r + a*dct)

if __name__ == '__main__':
    print('calibration constant c0 =', C0)
    # Test: Inoue S^0 Lie algebra (almost abelian, n=2): A = diag(lam, -lam/2 +/- i b) on (f1, V)
    for (lam, b) in [(1.0, 0.7), (2.0, -0.3)]:
        m = 4; C = np.zeros((m, m, m))
        A = np.zeros((3, 3)); A[0, 0] = lam; A[1:, 1:] = np.array([[-lam/2, -b], [b, -lam/2]])
        for x in range(3):
            for y in range(3):
                C[0, 1+x, 1+y] += A[y, x]; C[1+x, 0, 1+y] -= A[y, x]
        J = Jmat(m); w = omega(m)
        # LCK with theta = t e^1 (0-based e^0): solve dω = θ^ω for t
        best = None
        for t in np.linspace(-3, 3, 6001):
            th = np.zeros(m); th[0] = t
            res = np.linalg.norm(d2(C, w) - wedge12(th, w))
            if best is None or res < best[0]: best = (res, t)
        th = np.zeros(m); th[0] = best[1]
        print('Inoue S0 test lam=%g b=%g: LCK res %.1e theta=%g Nij %.1e Jac %.1e solv %.1e  a=' % (
            lam, b, best[0], best[1], np.linalg.norm(nijenhuis(C, J)), np.linalg.norm(jacobi(C)),
            np.linalg.norm(killing_solv(C))), a_exponent(C, th, J))
