"""Planted-ray + antipodal Bloch-sphere bound.

Conventions (archive): contact tuple = unit rays psi_a, weights c_a with sum c_a P_a = I_3,
PSD costs A_a with A_a psi_a = 0, s_a = tr A_a.  A basis (u_1,u_2,u_3) with labels (a_1,a_2,a_3)
passes at v iff sum_r [ alpha s_{a_r} - <u_r, A_{a_r} u_r> ] >= 0, alpha = (1-v)/3.

For fixed u and labels (a; j, k) the best orthonormal pair (x, x_perp) in u^perp has cost
   <u,A_a u> + (tr B_j + tr B_k)/2 - sqrt(2 tr M^2 - (tr M)^2)/2,
   B = compression to u^perp, M = B_j - B_k,
and the largest v passed by this triple is 1 - 3 cost / (s_a + s_j + s_k).
"""
import numpy as np

def plane_basis(u):
    # 3x2 isometry onto u^perp
    q, _ = np.linalg.qr(np.column_stack([u, np.eye(3, dtype=complex)]))
    return q[:, 1:3]

def v_at(u, A, s, detail=False):
    """largest v with Psi_v(u) >= 0, and the arg triple."""
    u = u / np.linalg.norm(u)
    n = len(A)
    W = plane_basis(u)
    B = np.einsum('pi,npq,qj->nij', W.conj(), A, W)           # n x 2 x 2
    cu = np.real(np.einsum('p,npq,q->n', u.conj(), A, u))     # <u A_a u>
    tb = np.real(B[:, 0, 0] + B[:, 1, 1])
    M = B[:, None] - B[None, :]
    t = tb[:, None] - tb[None, :]
    trM2 = np.real(np.einsum('jkab,jkba->jk', M, M))
    rad = np.sqrt(np.maximum(2 * trM2 - t * t, 0.0))
    pc = (tb[:, None] + tb[None, :]) / 2 - rad / 2            # pair cost (j,k)
    cost = cu[:, None, None] + pc[None]
    S = s[:, None, None] + s[None, :, None] + s[None, None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        vv = np.where(S > 1e-300, 1 - 3 * cost / S, np.where(cost <= 1e-15, 1.0, -np.inf))
    idx = np.unravel_index(np.argmax(vv), vv.shape)
    return (vv[idx], idx) if detail else vv[idx]

def directions(psi):
    n = len(psi)
    D = [(('ray', i), psi[i]) for i in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            nrm = np.cross(psi[i], psi[j]).conj()            # orthogonal to both (Hermitian sense)
            if np.linalg.norm(nrm) > 1e-9:
                D.append((('normal', i, j), nrm / np.linalg.norm(nrm)))
    return D

def v_bloch(psi, A, s=None, detail=False, kinds=('ray', 'normal')):
    A = np.asarray(A)
    if s is None:
        s = np.real(np.einsum('nii->n', A))
    best = (-np.inf, None, None)
    for tag, u in directions(psi):
        if tag[0] not in kinds:
            continue
        v, idx = v_at(u, A, s, detail=True)
        if v > best[0]:
            best = (v, tag, idx)
    return best if detail else best[0]

def v_true_local(psi, A, s, trials=200, seed=0):
    """float lower estimate of the true projective visibility: max over ALL unit u of v_at (Nelder-Mead)."""
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed)
    f = lambda x: -v_at(x[:3] + 1j * x[3:], A, s)
    best = -np.inf
    starts = [np.concatenate([d.real, d.imag]) for _, d in directions(psi)]
    starts += [rng.normal(size=6) for _ in range(trials)]
    for x0 in starts:
        r = minimize(f, x0, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-13, 'maxiter': 4000})
        best = max(best, -r.fun)
    return best

# ---------- fixtures ----------
w = np.exp(2j * np.pi / 3)

def hesse():
    base = [(0, 1, -1), (0, 1, -w), (0, 1, -w * w)]
    return np.array([np.roll(b, k) for k in range(3) for b in base], dtype=complex) / np.sqrt(2)

def proj(p):
    return np.outer(p, p.conj())

def iso_costs(psi, s=None):
    n = len(psi)
    s = np.ones(n) if s is None else np.asarray(s, float)
    return np.array([s[i] * (np.eye(3) - proj(psi[i])) / 2 for i in range(n)])

def shared_tuple():
    """m = 63/100 tuple of qutrit-moment-profile/moments/shared_tuple.py, rebuilt as vectors."""
    flux = [.48, .35, .63]; eig = [.48, .50, .49]; small = .63
    psi = []; A = []; c = []
    for g in range(3):
        d = [0., 0., 0.]
        d[(g + 1) % 3] = flux[(g + 1) % 3]
        d[(g + 2) % 3] = 1 - flux[(g + 2) % 3]
        t = sum(d)
        for k in range(3):
            p = np.zeros(3, complex); q = np.zeros(3, complex)
            a, b = d[(g + 1) % 3] / t, d[(g + 2) % 3] / t
            p[(g + 1) % 3] = np.sqrt(a); p[(g + 2) % 3] = np.sqrt(b) * w ** k
            q[(g + 1) % 3] = np.sqrt(b); q[(g + 2) % 3] = -np.sqrt(a) * w ** k
            eg = np.zeros(3, complex); eg[g] = 1
            psi.append(p); c.append(t / 3)
            A.append((1 - eig[g]) * proj(eg) + eig[g] * proj(q))
    c = np.array(c); s = np.full(9, (3 - small * c[0]) / (3 - c[0])); s[0] = small
    A = np.array([s[i] * A[i] for i in range(9)])
    return np.array(psi), A, s, c

def check_tuple(psi, A, c, tol=1e-9):
    F = sum(ci * proj(p) for ci, p in zip(c, psi))
    e1 = np.abs(F - np.eye(3)).max()
    e2 = max(np.abs(a @ p).max() for a, p in zip(A, psi))
    e3 = min(np.linalg.eigvalsh(a).min() for a in A)
    assert e1 < tol and e2 < tol and e3 > -tol, (e1, e2, e3)

if __name__ == '__main__':
    H = hesse(); c9 = np.full(9, 1 / 3)
    A = iso_costs(H); check_tuple(H, A, c9)
    s = np.ones(9)
    for kinds in (('ray',), ('normal',), ('ray', 'normal')):
        print('Hesse iso', kinds, v_bloch(H, A, s, detail=True, kinds=kinds))
    print('  targets: (3+sqrt6)/8 =', (3 + 6 ** .5) / 8, ' (1+sqrt3)/4 =', (1 + 3 ** .5) / 4,
          ' t3 =', (1 + 4 * np.cos(np.pi / 9)) / 6)
    print('  true (float local max over all u):', v_true_local(H, A, s, trials=40))
    psi, A, s, c = shared_tuple(); check_tuple(psi, A, c)
    print('sum c s', (c * s).sum())
    for kinds in (('ray',), ('normal',), ('ray', 'normal')):
        print('m=63/100 tuple', kinds, v_bloch(psi, A, s, detail=True, kinds=kinds))
    print('  true (float):', v_true_local(psi, A, s, trials=40))
    R = np.load('../../qutrit-clock-84-test/reducible-limit/record_frame.npy')
    print(R.shape, np.abs(np.linalg.norm(R, axis=1) - 1).max())
    A = iso_costs(R); check_tuple(R, A, c9, tol=1e-6); s = np.ones(9)
    for kinds in (('ray',), ('normal',), ('ray', 'normal')):
        print('record frame iso', kinds, v_bloch(R, A, s, detail=True, kinds=kinds))
    print('  true (float):', v_true_local(R, A, s, trials=40))
