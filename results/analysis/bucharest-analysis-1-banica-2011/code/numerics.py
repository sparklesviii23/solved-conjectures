"""Numerics for ANALYSIS-1 (Banica-Ignat 1103.0429, Section 5).  Illustration only, not proof.

Conventions: on every edge end, coordinate y >= 0 points away from the vertex,
u = a_in e^{-iky} + a_out e^{iky}, outgoing derivative d = u'(0) = ik(a_out - a_in).
Vertex condition A u + B d = 0  ->  a_out = S(k) a_in,  S(k) = -(A+ikB)^{-1}(A-ikB).

Checks:
 N1  Fresnel constant C_F = sup_{a<b} |int_a^b e^{-is^2} ds|.
 N2  Kirchhoff ring with two leads, arcs a=1, b=beta: resonance widths Gamma_E = 2 Re k |Im k|
     of the resonance closest to the real axis in dyadic k-windows, for
     beta = golden ratio (badly approximable) and a Liouville-type beta.
 N3  Exact quasimode residual for the Kirchhoff ring (Theorem 2(c)): eta = |k2^2-k1^2|.
 N4  rho-ring (degree-4 vertices, S_II = rho*sigma_x): ||S_II|| = rho, unitarity of S_Gamma,
     Wiener norm on T^2 of the scattering amplitudes (FFT estimate).
 N5  Line with two delta' interactions: resonance widths -> 0 (trapping at high energy).
"""
import numpy as np
from numpy.linalg import det, solve, norm, svd
from scipy.special import fresnel
from scipy.optimize import minimize_scalar

np.set_printoptions(precision=5, suppress=True)

# ---------------- N1 ----------------
def N1():
    # int_0^x e^{-is^2} ds = sqrt(pi/2) [C(x sqrt(2/pi)) - i S(x sqrt(2/pi))]
    x = np.linspace(-60, 60, 400001)
    S, C = fresnel(x * np.sqrt(2 / np.pi))
    F = np.sqrt(np.pi / 2) * (C - 1j * S)
    # sup over a<b of |F(b)-F(a)|: diameter of the curve; compute via convex hull approx
    pts = np.stack([F.real, F.imag], 1)[::20]
    from scipy.spatial import ConvexHull
    h = pts[ConvexHull(pts).vertices]
    d = np.sqrt(((h[:, None, :] - h[None, :, :]) ** 2).sum(-1)).max()
    print(f"N1  C_F (diameter of Fresnel curve) ~= {d:.4f}  (|int_R e^(-is^2)| = sqrt(pi) = {np.sqrt(np.pi):.4f})")

# ---------------- generic bond-scattering machinery ----------------
def kirchhoff_S(d):
    return 2.0 / d * np.ones((d, d)) - np.eye(d)

class Graph:
    """vertices: list of (list of end labels); internal edges: (v,i, w,j, length); leads: (v,i)."""
    def __init__(self, Sfun, edges, leads):
        self.Sfun = Sfun      # Sfun(v,k) -> vertex S-matrix (d_v x d_v)
        self.edges = edges    # list of (v, iv, w, iw, L)
        self.leads = leads    # list of (v, iv)
        # bonds: 2 per edge; bond 2e: v->w (starts at end (v,iv)), bond 2e+1: w->v
        self.bonds = []
        for (v, iv, w, iw, L) in edges:
            self.bonds.append((v, iv, w, iw, L))
            self.bonds.append((w, iw, v, iv, L))

    def U(self, k):
        """a_out(bonds) = U(k) a_out(bonds) + (lead source); U = Sigma T."""
        nb = len(self.bonds)
        U = np.zeros((nb, nb), complex)
        for bp, (v, iv, _, _, _) in enumerate(self.bonds):       # outgoing bond bp starts at (v,iv)
            Sv = self.Sfun(v, k)
            for b, (_, _, w, iw, L) in enumerate(self.bonds):    # bond b ends at (w,iw)
                if w == v:
                    U[bp, b] += Sv[iv, iw] * np.exp(1j * k * L)
        return U

    def smatrix(self, k):
        nb, nl = len(self.bonds), len(self.leads)
        U = self.U(k)
        src = np.zeros((nb, nl), complex)
        for bp, (v, iv, _, _, _) in enumerate(self.bonds):
            Sv = self.Sfun(v, k)
            for j, (w, iw) in enumerate(self.leads):
                if w == v:
                    src[bp, j] += Sv[iv, iw]
        a = solve(np.eye(nb) - U, src)          # bond amplitudes for incoming unit wave in lead j
        S = np.zeros((nl, nl), complex)
        for i, (v, iv) in enumerate(self.leads):
            Sv = self.Sfun(v, k)
            for j, (w, iw) in enumerate(self.leads):
                if w == v:
                    S[i, j] += Sv[iv, iw]
            for b, (_, _, w, iw, L) in enumerate(self.bonds):
                if w == v:
                    S[i, :] += Sv[iv, iw] * np.exp(1j * k * L) * a[b, :]
        return S, a

    def secular(self, k):
        return det(np.eye(len(self.bonds)) - self.U(k))

def ring(a, b, Sv):
    # vertices 0,1; ends at each vertex: 0 = arc a, 1 = arc b, 2.. = leads
    edges = [(0, 0, 1, 0, a), (0, 1, 1, 1, b)]
    d = Sv.shape[0]
    leads = [(v, i) for v in (0, 1) for i in range(2, d)]
    return Graph(lambda v, k: Sv, edges, leads)

def newton_zero(f, z0, it=60):
    z = z0
    for _ in range(it):
        h = 1e-7
        fz = f(z)
        dz = fz / ((f(z + h) - fz) / h)
        z = z - dz
        if abs(dz) < 1e-13:
            break
    return z

# ---------------- N2 ----------------
def widths_ring(beta, Kmax=2000.0):
    G = ring(1.0, beta, kirchhoff_S(3))
    f = lambda k: G.secular(k)
    out = []
    K = 4.0
    while K < Kmax:
        # near-resonances: real minima of |det| close to near-coincidences k ~ 2 pi m, 2 pi n/beta (and pi-odd)
        best = None
        for m in range(int(K / np.pi), int(2 * K / np.pi) + 1):
            k0 = np.pi * m             # k*a in pi Z ; need k*b near pi Z with same parity
            n = np.round(k0 * beta / np.pi)
            if (int(n) - m) % 2:
                continue
            err = abs(k0 * beta / np.pi - n)
            if best is None or m * err < best[0]:
                best = (m * err, k0)
        if best is None:
            K *= 2; continue
        k0 = best[1]
        # refine: minimize |det| on real line near k0 then Newton into complex plane
        r = minimize_scalar(lambda x: abs(f(x)), bounds=(k0 - 0.5, k0 + 0.5), method="bounded",
                            options={"xatol": 1e-12})
        z = newton_zero(f, r.x - 1e-3j)
        out.append((K, z.real, z.imag, 2 * z.real * abs(z.imag), best[0]))
        K *= 2
    return out

def N2():
    golden = (1 + 5 ** 0.5) / 2
    # Liouville-type: beta = 1 + sum 10^{-j!}, truncated (double precision ~ 1 + 0.1 + 0.01 + 1e-6)
    liou = 1 + 0.1 + 0.01 + 1e-6
    for name, beta in [("golden", golden), ("Liouville-type 1.110001", liou)]:
        print(f"N2  Kirchhoff ring a=1, b={beta:.9f} ({name}):")
        print("      window K   Re k_res        Im k_res      |Im k^2|=2Re|Im| (=Gamma/2)  m*||m beta/..||")
        for row in widths_ring(beta):
            print("     %8.0f  %12.5f  %14.6e  %12.5e  %10.3e" % row)

# ---------------- N3 ----------------
def N3():
    """Cycle-sine quasimode of Theorem 2 (two lead points, arcs a=1, b=beta, L=a+b):
    u = sqrt(2/L) sin(2 pi N s/L) on the cycle, tails eps*cos(ky)chi(y/R), R=1/eps, eps=|u(p2)|.
    Theorem-2 bound: ||(H-k^2)u|| <= C (k eps^{3/2} + eps^3), ||u||_1 bounded. Print k*eps^{3/2} along
    Dirichlet-good N (convergent denominators of a/L)."""
    golden = (1 + 5 ** 0.5) / 2
    for name, beta in [("golden", golden), ("sqrt2", 2 ** 0.5)]:
        L = 1 + beta
        x = 1 / L
        rows = []
        for N in range(1, 10 ** 6):
            if abs(N * x - round(N * x)) * N < 0.5:
                k = 2 * np.pi * N / L
                eps = np.sqrt(2 / L) * abs(np.sin(2 * np.pi * N * x))
                rows.append((N, k, eps, k * eps ** 1.5))
        print(f"N3  cycle-sine quasimodes, ring a=1,b={name}: N, k, eps=max|phi(p)|, k*eps^1.5 (->0 means (D_ac) fails)")
        for r in rows[-6:]:
            print("     N=%7d k=%10.2f eps=%.3e k*eps^1.5=%.3e" % r)

# ---------------- N4 ----------------
def N4(rho=1 / np.sqrt(2)):
    tau = np.sqrt(1 - rho ** 2)
    sx = np.array([[0, 1], [1, 0]])
    Sv = np.block([[rho * sx, tau * np.eye(2)], [tau * np.eye(2), -rho * sx]])
    print(f"N4  rho-ring: S_v symmetric={np.allclose(Sv, Sv.T)}, S_v^2=I: {np.allclose(Sv @ Sv, np.eye(4))},"
          f" ||S_II|| = {svd(Sv[:2,:2], compute_uv=False)[0]:.4f}")
    P = (np.eye(4) - Sv) / 2
    print(f"     coupling A=P, B=I-P: P^2=P {np.allclose(P@P,P)}, rank(A,B)={np.linalg.matrix_rank(np.hstack([P,np.eye(4)-P]))}")
    G = ring(1.0, np.sqrt(2.0), Sv)
    ks = np.linspace(0.01, 50, 2000)
    un = max(norm(G.smatrix(k)[0].conj().T @ G.smatrix(k)[0] - np.eye(4)) for k in ks[::50])
    mind = min(abs(G.secular(k)) for k in ks)
    print(f"     max ||S^*S - I|| on samples = {un:.2e};  min_k |det(I-U(k))| on [0,50] = {mind:.4f}")
    # Wiener norm on T^2: S_Gamma as a function of (theta1, theta2) (scale-invariant => k enters only via phases)
    N = 128
    th = 2 * np.pi * np.arange(N) / N
    vals = np.zeros((N, N, 4, 4), complex)
    for i, t1 in enumerate(th):
        for j, t2 in enumerate(th):
            Gt = ring(t1, t2, Sv)            # k=1 with lengths theta -> phases e^{i theta}
            vals[i, j] = Gt.smatrix(1.0)[0]
    co = np.fft.fft2(vals, axes=(0, 1)) / N ** 2
    W = np.abs(co).sum(axis=(0, 1))
    print(f"     Wiener norms sum_m |hat S_ij(m)| on T^2 (N={N}): max_ij = {W.max():.4f}  (sup|S_ij|<=1)")
    tail = np.abs(co)[N//4:3*N//4].sum() + np.abs(co)[:, N//4:3*N//4].sum()
    print(f"     coefficient mass with |m_i|>=N/4 (aliasing/decay check) = {tail:.2e}")

# ---------------- N5 ----------------
def deltaprime_S(beta, k):
    # ends ordered (lead, cavity); d_c + d_l = 0 ; u_c - u_l - beta d_c = 0
    A = np.array([[0, 0], [-1, 1]], complex)
    B = np.array([[1, 1], [0, -beta]], complex)
    return -solve(A + 1j * k * B, A - 1j * k * B)

def N5(beta=1.0, ell=1.0):
    print(f"N5  line with two delta' (beta={beta}, distance {ell}): resonances near k = pi n/ell")
    f = lambda k: 1 - (deltaprime_S(beta, k)[1, 1] ** 2) * np.exp(2j * k * ell)
    for n in [5, 10, 20, 40, 80, 160, 320]:
        z = newton_zero(f, np.pi * n / ell - 0.01j)
        print(f"     n={n:4d}: k_res = {z.real:10.4f} {z.imag:+.3e}i   Gamma_E = {2*z.real*abs(z.imag):.4e}"
              f"   (heuristic 4/(beta^2 k ell) = {4/(beta**2*z.real*ell):.4e})")
    # sanity: unitarity of single delta' S
    Sk = deltaprime_S(beta, 3.0)
    print(f"     single delta' S unitary: {np.allclose(Sk.conj().T @ Sk, np.eye(2))}; |transmission| at k=100: "
          f"{abs(deltaprime_S(beta,100.0)[0,1]):.4e}")

if __name__ == "__main__":
    N1(); N2(); N3(); N4(); N5()

# ---------------- N6 ----------------
def cycle_with_leads(s, L):
    """Kirchhoff cycle of length L, one lead attached at each position s_j (s_0=0<s_1<...<L)."""
    m = len(s)
    pos = list(s) + [L]
    # vertex j has ends: 0 = edge to j+1 (start), 1 = edge from j-1 (end), 2 = lead
    edges = [(j, 0, (j + 1) % m, 1, pos[j + 1] - pos[j]) for j in range(m)]
    leads = [(j, 2) for j in range(m)]
    S3 = kirchhoff_S(3)
    return Graph(lambda v, k: S3, edges, leads)

def N6(seed=1, Nmax=4000):
    rng = np.random.default_rng(seed)
    golden = (1 + 5 ** 0.5) / 2
    cases = [("m=2 golden", np.array([0.0, 1.0]), 1 + golden)]
    for m in (2, 3, 4):
        s = np.concatenate([[0.0], np.sort(rng.uniform(0, 1, m - 1))])
        cases.append((f"m={m} random", s, 1.0))
    print("N6  Kirchhoff cycle, one lead at each of m points.  Gamma = -2 Im(k^2) of narrowest resonance per window,")
    print("    FGR = 2k(m-|sum_j e^{2iks_j}|)/L at k=2 pi N/L (Fermi golden rule, heuristic); min over N in window")
    for name, s, L in cases:
        G = cycle_with_leads(s, L)
        f = lambda k: G.secular(k)
        print(f"    {name}: s/L = {np.round(s/L,6)}")
        N0 = 4
        while N0 < Nmax:
            Ns = np.arange(N0, 2 * N0)
            k = 2 * np.pi * Ns / L
            fgr = 2 * k * (len(s) - np.abs(np.exp(2j * np.outer(k, s)).sum(1))) / L
            i = np.argmin(fgr)
            kN = k[i]
            z = newton_zero(f, kN - 1j * fgr[i] / (4 * kN) - 1e-9j)
            gam = -4 * z.real * z.imag
            print(f"      N in [{N0},{2*N0}): k={kN:9.3f} FGR_min={fgr[i]:.3e}  exact Gamma={gam:.3e}  (Re k_res={z.real:.4f})")
            N0 *= 2

if __name__ == "__main__":
    N6()
