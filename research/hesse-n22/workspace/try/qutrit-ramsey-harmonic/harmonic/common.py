"""Shared float helpers: fixtures, CP^2 quadrature, harmonic truncation on Sym^D."""
import numpy as np, itertools, math
from fractions import Fraction as F

W = np.exp(2j*np.pi/3)

def hesse_tuple():
    """Isotropic Hesse contact tuple: rays, weights c=1/3, costs (I-P)/2, traces 1."""
    rays = []
    for sh in range(3):
        for k in range(3):
            v = np.zeros(3, complex); v[(sh+1) % 3] = 1; v[(sh+2) % 3] = -W**k
            rays.append(v/np.sqrt(2))
    rays = np.array(rays)
    A = np.array([(np.eye(3)-np.outer(r, r.conj()))/2 for r in rays])
    return rays, np.full(9, 1/3), A

def m63_tuple():
    """The archived m=63/100 tuple (qutrit-moment-profile/moments/shared_tuple.py), rebuilt as vectors."""
    u = [0.48, 0.35, 0.63]; e = [0.48, 0.50, 0.49]
    rays = []; c = []; A = []
    for g in range(3):
        d = [0.0, 0.0, 0.0]
        d[(g+1) % 3] = u[(g+1) % 3]; d[(g+2) % 3] = 1-u[(g+2) % 3]
        tot = sum(d)
        for k in range(3):
            v = np.zeros(3, complex)
            v[(g+1) % 3] = np.sqrt(d[(g+1) % 3]/tot); v[(g+2) % 3] = W**k*np.sqrt(d[(g+2) % 3]/tot)
            rays.append(v); c.append(tot/3)
            eg = np.zeros(3); eg[g] = 1
            P = np.outer(v, v.conj()); E = np.outer(eg, eg)
            A.append((1-e[g])*E + e[g]*(np.eye(3)-E-P))
    c = np.array(c); s = np.full(9, (3-0.63*c[0])/(3-c[0])); s[0] = 0.63
    A = np.array([si*Ai for si, Ai in zip(s, A)])
    return np.array(rays), c, A

def check_tuple(rays, c, A):
    S = sum(ci*np.outer(r, r.conj()) for ci, r in zip(c, rays))
    assert np.allclose(S, np.eye(3)), S
    for r, Ai in zip(rays, A):
        assert np.allclose(Ai@r, 0) and np.linalg.eigvalsh(Ai).min() > -1e-12

def phi(Uc, A, t):
    """Uc: (...,3) unit vectors. Returns max_a (t s_a - <u,A_a u>)."""
    s = np.trace(A, axis1=1, axis2=2).real
    q = np.einsum('...i,aij,...j->...a', Uc.conj(), A, Uc).real
    return (t*s - q).max(-1)

def haar_vectors(n, rng):
    z = rng.normal(size=(n, 3))+1j*rng.normal(size=(n, 3))
    return z/np.linalg.norm(z, axis=1)[:, None]

def haar_unitaries(n, rng):
    z = rng.normal(size=(n, 3, 3))+1j*rng.normal(size=(n, 3, 3))
    q, r = np.linalg.qr(z)
    d = np.einsum('nii->ni', r); return q*(d/abs(d))[:, None, :]

# ---- quadrature on CP^2 ----
def cp2_nodes(na, nb, nth):
    """Yield chunks (vectors (m,3), weights (m,)) of a product rule; total weight 1."""
    xa, wa = np.polynomial.legendre.leggauss(na); a = (xa+1)*np.pi/4; wa = wa*np.pi/4*4*np.cos(a)*np.sin(a)**3
    xb, wb = np.polynomial.legendre.leggauss(nb); b = (xb+1)*np.pi/4; wb = wb*np.pi/4*2*np.cos(b)*np.sin(b)
    th = 2*np.pi*np.arange(nth)/nth
    B, T1, T2 = np.meshgrid(b, th, th, indexing='ij')
    WB = np.meshgrid(wb, th, th, indexing='ij')[0]/nth**2
    for ai, wi in zip(a, wa):
        v = np.stack([np.full(B.shape, np.cos(ai)), np.sin(ai)*np.cos(B)*np.exp(1j*T1), np.sin(ai)*np.sin(B)*np.exp(1j*T2)], -1)
        yield v.reshape(-1, 3), (wi*WB).ravel()

# ---- Sym^D machinery ----
def multi(D):
    return [(i, j, D-i-j) for i in range(D+1) for j in range(D+1-i)]

def symvec(Uc, D, idx=None):
    """Orthonormal-basis coordinates of u^{(x)D} in Sym^D: sqrt(D!/alpha!) u^alpha. Shape (...,N)."""
    idx = idx or multi(D)
    pw = [Uc[..., [k]]**np.arange(D+1) for k in range(3)]
    out = np.empty(Uc.shape[:-1]+(len(idx),), complex)
    for n, (i, j, k) in enumerate(idx):
        out[..., n] = math.sqrt(math.factorial(D)/(math.factorial(i)*math.factorial(j)*math.factorial(k)))*pw[0][..., i]*pw[1][..., j]*pw[2][..., k]
    return out

def toeplitz(fun, D, na=40, nb=40, nth=48):
    """Q = N * int fun(w) |v(w)><v(w)| dw on Sym^D."""
    idx = multi(D); N = len(idx); Q = np.zeros((N, N), complex)
    for v, w in cp2_nodes(na, nb, nth):
        V = symvec(v, D, idx)
        Q += (V*(w*fun(v))[:, None]).T @ V.conj()
    return N*Q

def berezin_b(D, k):
    return F(math.factorial(D)*math.factorial(D+2), math.factorial(D-k)*math.factorial(D+k+2))

class Truncator:
    """Solves 'lower symbol of C = harmonic truncation to degree <= D2 of fun' from the Toeplitz matrix Q."""
    def __init__(self, D):
        self.D = D; idx = multi(D); self.idx = idx; N = len(idx); self.N = N
        blocks = {}
        for g, al in enumerate(idx):
            for d, be in enumerate(idx):
                blocks.setdefault(tuple(x-y for x, y in zip(al, be)), []).append((g, d))
        lf = [math.lgamma(n+1) for n in range(2*D+3)]
        la = [sum(lf[x] for x in al) for al in idx]
        self.blocks = []
        bvals = np.array([float(berezin_b(D, k)) for k in range(D+1)])
        self.maxdev = 0
        for wt, pairs in blocks.items():
            m = len(pairs); G = np.zeros((m, m))
            for p, (g, d) in enumerate(pairs):
                for q, (a, b) in enumerate(pairs):
                    tot = [x+y for x, y in zip(idx[b], idx[g])]
                    G[p, q] = N*2*math.exp(2*lf[D]-0.5*(la[a]+la[b]+la[g]+la[d])+sum(lf[x] for x in tot)-lf[2*D+2])
            ev, vec = np.linalg.eigh(G)
            ks = np.abs(np.log(ev)[:, None]-np.log(bvals)[None, :]).argmin(1)
            self.maxdev = max(self.maxdev, np.abs(ev/bvals[ks]-1).max())
            self.blocks.append((np.array(pairs), vec, ks, bvals[ks]))
    def solve(self, Q, D2):
        C = np.zeros_like(Q)
        for pairs, vec, ks, bv in self.blocks:
            q = Q[pairs[:, 0], pairs[:, 1]]
            co = vec.T @ q
            co = np.where(ks <= D2, co/bv, 0)
            C[pairs[:, 0], pairs[:, 1]] = vec @ co
        return C
    def component_norms(self, Q):
        """Squared L2 norms of harmonic components f_k."""
        out = np.zeros(self.D+1)
        for pairs, vec, ks, bv in self.blocks:
            co = vec.T @ Q[pairs[:, 0], pairs[:, 1]]
            np.add.at(out, ks, np.abs(co)**2/bv)
        return out/self.N

def lower(C, Uc, D, idx=None):
    V = symvec(Uc, D, idx)
    return np.einsum('...a,ab,...b->...', V.conj(), C, V).real
