"""Independent numerics for ANALYSIS-1 (independent of numerics.py; own scattering solver).

R1  rho-ring and Kirchhoff ring: independent bond solver; unitarity of S_Gamma; completeness
    int_0^inf (2pi)^-1 sum_j |<psi_j,u>|^2 dk = ||u||^2 (checks the dk/2pi normalisation of (F2)).
R2  rho-ring L^1 -> L^infty kernel via the exact walk (multiple-scattering) formula, valid for
    scale-invariant couplings:  K_t(x,y) = (4 pi i t)^(-1/2) sum_w A_w exp(i L_w^2 / 4t).
    Hence sup_{x,y,t} t^(1/2)|K_t| <= (4pi)^(-1/2) sup_{x,y} sum_w |A_w|  (independent of a,b).
    Cross-check against the spectral integral int_0^inf e^{-i tau k^2} m_xy(k) dk at tau = t - i eps.
R3  Lower bound for the dispersion constant from a test function u (no domain condition needed):
    C >= t^(1/2) |<e^{-itH}u,u>| / ||u||_1^2.   u = sqrt(2/L) sin(2 pi N s/L) on the cycle, 0 on leads.
    Kirchhoff ring a=1, b=golden: N along near-resonant sequence -> lower bound grows (D_ac fails).
    rho-ring, same u: stays below the R2 upper bound.
Run:  .venv-umfst/bin/python -I check_numerics.py > check_numerics.log
"""
import numpy as np

rng = np.random.default_rng(0)
GOLD = (1 + 5 ** 0.5) / 2


def S_rho(rho):
    tau = np.sqrt(1 - rho ** 2)
    sx = np.array([[0, 1], [1, 0]], float)
    return np.block([[rho * sx, tau * np.eye(2)], [tau * np.eye(2), -rho * sx]])


def S_kirch(d):
    return 2.0 / d * np.ones((d, d)) - np.eye(d)


class Ring:
    """Two vertices v0, v1; arc a joins end 0 of both, arc b joins end 1 of both; ends 2.. leads.
    Same k-independent vertex S at both vertices. Bonds: 0 = a v0->v1, 1 = a v1->v0,
    2 = b v0->v1, 3 = b v1->v0. Arc coordinates x measured from v0."""

    def __init__(self, S, a, b):
        self.S, self.a, self.b = S, a, b
        self.nl = S.shape[0] - 2
        self.n = 2 * self.nl  # leads: index v*nl + j

    def solve(self, k):
        k = np.atleast_1d(np.asarray(k, float))
        S, nl = self.S, self.nl
        Ea, Eb = np.exp(1j * k * self.a), np.exp(1j * k * self.b)
        nk = k.size
        M = np.zeros((nk, 4, 4), complex)
        I4 = np.eye(4)
        # a0 = S00 a1 Ea + S01 a3 Eb + S0L c0 ; a2 = S10 a1 Ea + S11 a3 Eb + S1L c0
        # a1 = S00 a0 Ea + S01 a2 Eb + S0L c1 ; a3 = S10 a0 Ea + S11 a2 Eb + S1L c1
        M[:] = I4
        M[:, 0, 1] -= S[0, 0] * Ea; M[:, 0, 3] -= S[0, 1] * Eb
        M[:, 2, 1] -= S[1, 0] * Ea; M[:, 2, 3] -= S[1, 1] * Eb
        M[:, 1, 0] -= S[0, 0] * Ea; M[:, 1, 2] -= S[0, 1] * Eb
        M[:, 3, 0] -= S[1, 0] * Ea; M[:, 3, 2] -= S[1, 1] * Eb
        R = np.zeros((nk, 4, self.n), complex)
        for j in range(nl):
            R[:, 0, j] = S[0, 2 + j]; R[:, 2, j] = S[1, 2 + j]
            R[:, 1, nl + j] = S[0, 2 + j]; R[:, 3, nl + j] = S[1, 2 + j]
        A = np.linalg.solve(M, R)  # (nk, 4, n): bond out-amplitudes for unit incoming wave on lead j
        # lead outputs
        Sg = np.zeros((nk, self.n, self.n), complex)
        for i in range(nl):
            Sg[:, i, :] = S[2 + i, 0] * A[:, 1, :] * Ea[:, None] + S[2 + i, 1] * A[:, 3, :] * Eb[:, None]
            Sg[:, nl + i, :] = S[2 + i, 0] * A[:, 0, :] * Ea[:, None] + S[2 + i, 1] * A[:, 2, :] * Eb[:, None]
            for j in range(nl):
                Sg[:, i, j] += S[2 + i, 2 + j]
                Sg[:, nl + i, nl + j] += S[2 + i, 2 + j]
        return k, A, Sg, np.linalg.det(M)

    def psi(self, k, pos):
        """psi_j(k, pos) for all j; pos = ('a', x) | ('b', x) | ('L', lead_index, y)."""
        k, A, Sg, _ = self.solve(k)
        if pos[0] == 'a':
            x = pos[1]
            return A[:, 0, :] * np.exp(1j * k * x)[:, None] + A[:, 1, :] * np.exp(1j * k * (self.a - x))[:, None]
        if pos[0] == 'b':
            x = pos[1]
            return A[:, 2, :] * np.exp(1j * k * x)[:, None] + A[:, 3, :] * np.exp(1j * k * (self.b - x))[:, None]
        _, i, y = pos
        out = Sg[:, i, :] * np.exp(1j * k * y)[:, None]
        out[:, i] += np.exp(-1j * k * y)
        return out

    def overlap_sine(self, k, N):
        """<psi_j(k), u>, u = sqrt(2/L) sin(q s), s = x on arc a, s = L - x on arc b (=> -sin(q x))."""
        k, A, Sg, _ = self.solve(k)
        L = self.a + self.b
        q = 2 * np.pi * N / L
        amp = np.sqrt(2 / L)

        def J(lam, ell):
            small = np.abs(lam) < 1e-12
            lam_s = np.where(small, 1.0, lam)
            return np.where(small, ell, np.expm1(1j * lam_s * ell) / (1j * lam_s))

        def I(kap, ell):  # int_0^ell e^{i kap x} sin(q x) dx
            return (J(kap + q, ell) - J(kap - q, ell)) / 2j

        ova = np.conj(A[:, 0, :]) * I(-k, self.a)[:, None] + np.conj(A[:, 1, :]) * (np.exp(-1j * k * self.a) * I(k, self.a))[:, None]
        ovb = np.conj(A[:, 2, :]) * I(-k, self.b)[:, None] + np.conj(A[:, 3, :]) * (np.exp(-1j * k * self.b) * I(k, self.b))[:, None]
        return amp * (ova - ovb)


# ---------------------------------------------------------------- walks (scale-invariant only)
def walks(ring, xpos, ypos, tol=1e-13, Lmax=None, maxw=400000):
    """List of (A_w, L_w) such that G_k(x,y) = (i/2k) sum_w A_w e^{ik L_w} (multiple scattering)."""
    S, a, b, nl = ring.S, ring.a, ring.b, ring.nl
    lengths = {0: a, 1: b}

    def edge_of(v, e):  # edge id for end e at vertex v
        return ('arc', e) if e < 2 else ('lead', v * nl + (e - 2))

    def xedge(pos):
        return ('arc', 0) if pos[0] == 'a' else ('arc', 1) if pos[0] == 'b' else ('lead', pos[1])

    Ex, Ey = xedge(xpos), xedge(ypos)

    def dist_from_vertex(v, pos):  # distance from vertex v to point pos on an edge incident to v
        if pos[0] == 'L':
            return pos[2]
        ell = lengths[0 if pos[0] == 'a' else 1]
        return pos[1] if v == 0 else ell - pos[1]

    out = []
    if Ex == Ey:
        if pos_coord(xpos) is not None:
            out.append((1.0, abs(pos_coord(xpos) - pos_coord(ypos))))
    stack = []
    # emissions from y
    if ypos[0] == 'L':
        li = ypos[1]; v = li // nl; e = 2 + li % nl
        stack.append((v, e, 1.0, ypos[2]))
    else:
        e = 0 if ypos[0] == 'a' else 1
        ell = lengths[e]
        stack.append((0, e, 1.0, ypos[1]))
        stack.append((1, e, 1.0, ell - ypos[1]))
    while stack:
        v, ein, amp, length = stack.pop()
        for eo in range(S.shape[0]):
            s = S[eo, ein]
            if s == 0:
                continue
            am = amp * s
            if abs(am) < tol:
                continue
            ed = edge_of(v, eo)
            if ed == Ex:
                out.append((am, length + dist_from_vertex(v, xpos)))
            if eo < 2:
                stack.append((1 - v, eo, am, length + lengths[eo]))
            if len(out) > maxw:
                raise RuntimeError("too many walks")
    return out


def pos_coord(pos):
    return pos[1] if pos[0] in 'ab' else pos[2]


def K_walk(W, tau):
    A = np.array([w[0] for w in W]); L = np.array([w[1] for w in W])
    tau = np.atleast_1d(tau)
    return (4 * np.pi * 1j * tau) ** -0.5 * (A[None, :] * np.exp(1j * L[None, :] ** 2 / (4 * tau[:, None]))).sum(1)


def R1():
    print("R1  independent bond solver")
    for name, S in [("rho-ring rho=1/sqrt2", S_rho(2 ** -0.5)), ("Kirchhoff ring (1 lead/vertex)", S_kirch(3))]:
        G = Ring(S, 1.0, GOLD)
        k = rng.uniform(0.05, 60, 400)
        _, _, Sg, D = G.solve(k)
        un = np.abs(np.einsum('kji,kjl->kil', Sg.conj(), Sg) - np.eye(G.n)).max()
        print(f"    {name}: max|S^*S-I| = {un:.1e}; min|det(I-Sigma T)| on 400 random k in (0,60) = {np.abs(D).min():.4f}")
    # rho-ring determinant identity
    rho = 2 ** -0.5
    G = Ring(S_rho(rho), 1.0, GOLD)
    k = np.linspace(0.01, 40, 5001)
    D = G.solve(k)[3]
    print(f"    rho-ring: max|det - (1-rho^2 e^(ikL))^2| = {np.abs(D - (1 - rho**2 * np.exp(1j*k*(1+GOLD)))**2).max():.1e}"
          f"  => |det| >= (1-rho^2)^2 = {(1-rho**2)**2:.3f}")
    # completeness / normalisation check with u = cycle sine, N = 3
    for name, S in [("rho-ring", S_rho(rho)), ("Kirchhoff", S_kirch(3))]:
        G = Ring(S, 1.0, GOLD)
        k = np.linspace(1e-6, 4000, 4_000_001)
        m = (np.abs(G.overlap_sine(k, 3)) ** 2).sum(1) / (2 * np.pi)
        tot = np.trapezoid(m, k)
        tail = m[-1] * k[-1]  # m ~ c/k^2 tail estimate
        print(f"    {name}: int_0^4000 m_u dk = {tot:.5f} (+ tail ~{tail:.1e}); ||u||^2 = 1  [N=3; Kirchhoff has no"
              f" eigenvalue at irrational ratio]")


def R2():
    print("R2  rho-ring kernel via exact walk formula  K_t = (4 pi i t)^-1/2 sum_w A_w e^{i L_w^2/4t}")
    for rho in [0.3, 2 ** -0.5, 0.9]:
        for (a, b) in [(1.0, GOLD), (1.0, 1e-3), (0.37, 25.0)]:
            G = Ring(S_rho(rho), a, b)
            pts = [('a', s * a) for s in (0.0, 0.31, 0.77)] + [('b', s * b) for s in (0.13, 0.5, 1.0)] + \
                  [('L', i, y) for i in range(4) for y in (0.0, 0.4, 3.0)]
            best_abs, best_t = 0.0, 0.0
            ts = np.geomspace(1e-3, 1e4, 300)
            for x in pts:
                for y in pts:
                    W = walks(G, x, y, tol=1e-12)
                    sA = sum(abs(w[0]) for w in W)
                    best_abs = max(best_abs, sA)
                    val = (np.sqrt(ts) * np.abs(K_walk(W, ts))).max()
                    best_t = max(best_t, val)
            print(f"    rho={rho:.3f} a={a:g} b={b:g}: sup_xy sum|A_w| = {best_abs:.4f}  -> bound (4pi)^-1/2 * that = "
                  f"{best_abs/np.sqrt(4*np.pi):.4f};  sampled sup t^1/2|K_t| = {best_t:.4f}")
    # cross-check walk formula against spectral integral at complex time tau = t - i eps
    rho = 2 ** -0.5
    G = Ring(S_rho(rho), 1.0, GOLD)
    k = np.linspace(1e-7, 60, 600001)
    for (x, y) in [(('a', 0.3), ('b', 0.9)), (('L', 0, 0.5), ('L', 3, 1.2)), (('a', 0.6), ('a', 0.2)), (('L', 1, 0.0), ('b', 1.4))]:
        px, py = G.psi(k, x), G.psi(k, y)
        m = (px * py.conj()).sum(1) / (2 * np.pi)
        W = walks(G, x, y, tol=1e-15)
        for tau in [0.7 - 0.05j, 3.0 - 0.02j]:
            spec = np.trapezoid(np.exp(-1j * tau * k ** 2) * m, k)
            wk = K_walk(W, tau)[0]
            print(f"    x={x}, y={y}, tau={tau}: spectral {spec:.6f}  walk {wk:.6f}  |diff|={abs(spec-wk):.1e}")


def resonance(G, k0):
    z = k0 - 1e-4j
    for _ in range(80):
        h = 1e-8
        fz = detM(G, z)
        dz = fz / ((detM(G, z + h) - fz) / h)
        z -= dz
        if abs(dz) < 1e-14:
            break
    return z


def detM(G, z):
    S = G.S
    Ea, Eb = np.exp(1j * z * G.a), np.exp(1j * z * G.b)
    M = np.eye(4, dtype=complex)
    M[0, 1] -= S[0, 0] * Ea; M[0, 3] -= S[0, 1] * Eb
    M[2, 1] -= S[1, 0] * Ea; M[2, 3] -= S[1, 1] * Eb
    M[1, 0] -= S[0, 0] * Ea; M[1, 2] -= S[0, 1] * Eb
    M[3, 0] -= S[1, 0] * Ea; M[3, 2] -= S[1, 1] * Eb
    return np.linalg.det(M)


def R3():
    print("R3  lower bound C >= sup_t t^1/2 |<e^{-itH}u,u>| / ||u||_1^2, u = cycle sine (a=1, b=golden)")
    L = 1 + GOLD
    u1 = (2 / np.pi) * np.sqrt(2 * L)
    Kir = Ring(S_kirch(3), 1.0, GOLD)
    for N in [4, 17, 72, 305, 1292]:
        q = 2 * np.pi * N / L
        z = resonance(Kir, q)
        gam = -z.imag
        c = 2 * z.real * gam  # |e^{-itk_r^2}| = e^{-ct}
        tmax = 6 / c
        h = min(gam / 25, np.pi / (tmax * q) / 25)
        Delta = min(0.5, 4000 * gam)
        npts = int(2 * Delta / h) + 1
        k = np.linspace(z.real - Delta, z.real + Delta, npts)
        mass, tvals, fvals = 0.0, np.geomspace(0.05 / c, tmax, 60), np.zeros(60, complex)
        # chunked integration
        for s in range(0, npts, 400000):
            kk = k[s:s + 400001]
            m = (np.abs(Kir.overlap_sine(kk, N)) ** 2).sum(1) / (2 * np.pi)
            mass += np.trapezoid(m, kk)
            fvals += np.array([np.trapezoid(np.exp(-1j * t * (kk ** 2 - z.real ** 2)) * m, kk) for t in tvals])
        lb = np.sqrt(tvals) * (np.abs(fvals) - (1 - mass)) / u1 ** 2
        i = lb.argmax()
        eps = np.sqrt(2 / L) * abs(np.sin(2 * np.pi * N / L))
        print(f"    Kirchhoff N={N:5d}: k_r={z.real:.4f}{z.imag:+.2e}i  eps={eps:.2e}  window mass={mass:.6f}"
              f" ({npts} pts)  max_t LB = {lb[i]:.3f} at t={tvals[i]:.3g}  (resonance model (2ce)^-1/2/||u||_1^2 = "
              f"{(2*c*np.e)**-0.5/u1**2:.3f})")
    # rho-ring with the same u
    Gr = Ring(S_rho(2 ** -0.5), 1.0, GOLD)
    for N in [17, 72]:
        q = 2 * np.pi * N / L
        Delta = 40.0
        tvals = np.geomspace(0.01, 50, 60)
        h = np.pi / (tvals[-1] * (q + Delta)) / 20
        npts = int(2 * Delta / h) + 1
        k = np.linspace(max(1e-6, q - Delta), q + Delta, npts)
        fvals = np.zeros(60, complex); mass = 0.0
        for s in range(0, npts, 400000):
            kk = k[s:s + 400001]
            m = (np.abs(Gr.overlap_sine(kk, N)) ** 2).sum(1) / (2 * np.pi)
            mass += np.trapezoid(m, kk)
            fvals += np.array([np.trapezoid(np.exp(-1j * t * (kk ** 2 - q ** 2)) * m, kk) for t in tvals])
        val = np.sqrt(tvals) * (np.abs(fvals) + (1 - mass)) / u1 ** 2  # upper estimate of the ratio
        print(f"    rho-ring N={N}: window mass={mass:.5f}; max_t t^1/2|<e^-itH u,u>|/||u||_1^2 <= {val.max():.3f}"
              f" (t in [0.01,50]); decays: value at t=50: {val[-1]:.3f}")


if __name__ == "__main__":
    import sys
    which = sys.argv[1:] or ["R1", "R2", "R3"]
    for w in which:
        globals()[w]()
