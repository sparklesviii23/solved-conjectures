"""n = 4 Parseval frames in C^3: explicit real model, basis library, and the rigorous lock check (outward-rounded float intervals).
Standard library only.  Imported by gen_n4.py (certificate search) and inlined into verify_n4.py (the python3 -IS verifier).

MODEL.  A four-ray Parseval frame is the row set of a 4x3 isometry V; V V^* = I - |z><z| for a unit z in C^4; ray phases make z >= 0 and
a relabelling makes z_1 <= z_2 <= z_3 <= z_4.  Identify C^3 with z^perp in C^4:  sqrt(c_i) psi_i = d_i = e_i - z_i z,  c_i = 1 - z_i^2.
The triple T_l omitting ray l has Gurvits weight w = z_l^2.   psi_i^perp = { y : y_i = 0, y perp zeta_i },  zeta_i = (z_j)_{j != i}.

LIBRARY for T_l = {a, b, c} (every basis contains one frame ray, so each is an instance of the basis-free branch L_a of Core-3 / Core-4):
   n_ab  = (z_l e_c - z_c e_l)/sqrt(z_l^2 + z_c^2)                                  unit normal to psi_a, psi_b
   e_b|a = ((z_c^2+z_l^2) e_b - z_b (z_c e_c + z_l e_l))/sqrt((z_c^2+z_l^2)(1-z_a^2))   direction of P_a^perp psi_b
   G(a,b):  a <- psi_a, b <- e_b|a, c <- n_ab         S(a,b):  a <- psi_a, b <- n_ab, c <- e_b|a          (6 + 6 bases)
   B(a):    a <- psi_a, (b, c) <- the orthonormal pair symmetric about the bisectors of e_b|a and -e_c|a      (3 bases)
   X(a):    a <- psi_a, b and c <- any orthonormal completion; its leakage on b and c is bounded by 1         (3 "crude" entries)
LOCK.  For weights q >= 0 on the library entries of each triple (sum 1 per triple), ray i satisfies K_i N_i K_i <= tau c_i K_i iff the form
   B_i = tau I_3 - sum_{l != i} (z_l^2/(1 - z_i^2)) sum_m q_{l,m} u u^T      (u = the vector labelled i, coordinate i dropped; X: u u^T -> I)
is >= 0 on zeta_i^perp, iff   tr(B)|zeta|^2 - zeta^T B zeta >= 0   and   zeta^T adj(B) zeta >= 0.
Then for every Y:  sum_T w_T min(L_i, L_j, L_k)(T; Y) <= sum_T w_T sum_m q_m loss(basis_m; Y) = sum_i tr(Y_i N_i) <= tau sum_i c_i tr Y_i."""
import math
INF = math.inf
class Iv:
    """closed interval with outward rounding: every operation widens the correctly rounded result by one ulp on each side."""
    __slots__ = ("lo", "hi")
    def __init__(s, lo, hi=None): s.lo = lo; s.hi = lo if hi is None else hi
    def __add__(s, o):
        if isinstance(o, Dn): return NotImplemented
        if not isinstance(o, Iv): o = Iv(o)
        return Iv(math.nextafter(s.lo + o.lo, -INF), math.nextafter(s.hi + o.hi, INF))
    __radd__ = __add__
    def __neg__(s): return Iv(-s.hi, -s.lo)
    def __sub__(s, o):
        if isinstance(o, Dn): return NotImplemented
        if not isinstance(o, Iv): o = Iv(o)
        return Iv(math.nextafter(s.lo - o.hi, -INF), math.nextafter(s.hi - o.lo, INF))
    def __rsub__(s, o): return Iv(o) - s
    def __mul__(s, o):
        if isinstance(o, Dn): return NotImplemented
        if not isinstance(o, Iv): o = Iv(o)
        p = (s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi); return Iv(math.nextafter(min(p), -INF), math.nextafter(max(p), INF))
    __rmul__ = __mul__
    def sq(s):
        a, b = s.lo*s.lo, s.hi*s.hi; lo = 0. if s.lo <= 0 <= s.hi else math.nextafter(min(a, b), -INF); return Iv(max(lo, 0.), math.nextafter(max(a, b), INF))
    def __truediv__(s, o):
        if isinstance(o, Dn): return NotImplemented
        if not isinstance(o, Iv): o = Iv(o)
        if o.lo <= 0 <= o.hi: raise ZeroDivisionError
        p = (s.lo/o.lo, s.lo/o.hi, s.hi/o.lo, s.hi/o.hi); return Iv(math.nextafter(min(p), -INF), math.nextafter(max(p), INF))
    def __rtruediv__(s, o): return Iv(o)/s
    def sqrt(s):
        if s.lo <= 0: raise ZeroDivisionError
        return Iv(math.nextafter(math.sqrt(s.lo), -INF), math.nextafter(math.sqrt(s.hi), INF))
class Dn:
    """first-order automatic differentiation over intervals: value v (Iv) and gradient g (three Iv) with respect to (z_1, z_2, z_3)."""
    __slots__ = ("v", "g")
    def __init__(s, v, g=None): s.v = v if isinstance(v, Iv) else Iv(v); s.g = [Iv(0.)]*3 if g is None else g
    def __add__(s, o):
        if not isinstance(o, Dn): return Dn(s.v + o, s.g)
        return Dn(s.v + o.v, [a + b for a, b in zip(s.g, o.g)])
    __radd__ = __add__
    def __neg__(s): return Dn(-s.v, [-a for a in s.g])
    def __sub__(s, o):
        if not isinstance(o, Dn): return Dn(s.v - o, s.g)
        return Dn(s.v - o.v, [a - b for a, b in zip(s.g, o.g)])
    def __rsub__(s, o): return Dn(o - s.v, [-a for a in s.g])
    def __mul__(s, o):
        if not isinstance(o, Dn): return Dn(s.v*o, [a*o for a in s.g])
        return Dn(s.v*o.v, [a*o.v + b*s.v for a, b in zip(s.g, o.g)])
    __rmul__ = __mul__
    def sq(s): return Dn(s.v.sq(), [a*s.v*2. for a in s.g])
    def __truediv__(s, o):
        if not isinstance(o, Dn): return Dn(s.v/o, [a/o for a in s.g])
        q = s.v/o.v; return Dn(q, [(a - q*b)/o.v for a, b in zip(s.g, o.g)])
    def __rtruediv__(s, o): return Dn(o)/s
    def sqrt(s): r = s.v.sqrt(); return Dn(r, [a/(r*2.) for a in s.g])
def sq(x): return x*x if isinstance(x, float) or isinstance(x, int) else x.sq()
def rt(x):
    if not (isinstance(x, float) or isinstance(x, int)): return x.sqrt()
    if x <= 0: raise ZeroDivisionError
    return math.sqrt(x)
ENTRIES = [("G", 0, 1), ("G", 0, 2), ("G", 1, 0), ("G", 1, 2), ("G", 2, 0), ("G", 2, 1), ("S", 0, 1), ("S", 0, 2), ("S", 1, 0), ("S", 1, 2), ("S", 2, 0), ("S", 2, 1),
           ("B", 0, 0), ("B", 1, 0), ("B", 2, 0), ("X", 0, 0), ("X", 1, 0), ("X", 2, 0)]            # positions inside the sorted triple
def nvec(z, a, b, c, l):
    r = rt(sq(z[l]) + sq(z[c])); v = [0.]*4; v[c] = z[l]/r; v[l] = -(z[c]/r); return v
def evec(z, a, b, c, l):
    m = sq(z[c]) + sq(z[l]); r = rt(m*(m + sq(z[b]))); v = [0.]*4; v[b] = m/r; v[c] = -(z[b]*z[c]/r); v[l] = -(z[b]*z[l]/r); return v
def entry(z, T, l, e):
    """returns {ray: vector or 'I' (crude) } for the non-anchor rays of entry e on triple T (omitted ray l); raises ZeroDivisionError if singular."""
    kind, pa, pb = e; a = T[pa]
    if kind == "X": return {T[p]: "I" for p in range(3) if p != pa}
    if kind in ("G", "S"):
        b = T[pb]; c = T[3 - pa - pb]; ev = evec(z, a, b, c, l); nv = nvec(z, a, b, c, l); return {b: ev, c: nv} if kind == "G" else {b: nv, c: ev}
    # bisector pair in psi_a^perp, in the orthonormal frame f1 = e_l|a (direction of P_a^perp e_l), f2 = (z_c e_b - z_b e_c)/sqrt(z_b^2+z_c^2):
    #   e_b|a = (cb, sb), e_c|a = (cc, sc) with cb = -z_b z_l/sqrt(m_b m), sb = z_c sqrt(c_a)/sqrt(m m_b), cc = -z_c z_l/sqrt(m_c m), sc = -z_b sqrt(c_a)/sqrt(m m_c),
    #   m_b = z_c^2+z_l^2, m_c = z_b^2+z_l^2, m = z_b^2+z_c^2.   With S = theta_b + theta_c in (-pi/2, pi/2):  u_c at angle S/2 + pi/4, u_b at S/2 + 3 pi/4.
    #   (u_b, u_c) is orthonormal for ANY value of the angle; the choice makes angle(u_b, e_b|a) = angle(u_c, e_c|a).  No cancellation as z_l -> 0.
    b, c = [T[p] for p in range(3) if p != pa]; mb = sq(z[c]) + sq(z[l]); mc = sq(z[b]) + sq(z[l]); m = sq(z[b]) + sq(z[c]); ca = m + sq(z[l]); rca = rt(ca)
    rb = rt(m*mb); rc = rt(m*mc); cb = -(z[b]*z[l]/rb); sb = z[c]*rca/rb; cc = -(z[c]*z[l]/rc); sc = -(z[b]*rca/rc)
    C = cb*cc - sb*sc; Sg = sb*cc + cb*sc; ch = rt((1 + C)/2); sh = Sg/(2*ch)
    h = math.sqrt(0.5); h = h if isinstance(ch, float) else Iv(math.nextafter(h, -INF), math.nextafter(h, INF)); cp_ = (ch - sh)*h; sp = (ch + sh)*h
    r1 = rt(m*ca); f1 = [0.]*4; f1[l] = m/r1; f1[b] = -(z[l]*z[b]/r1); f1[c] = -(z[l]*z[c]/r1); r2 = rt(m); f2 = [0.]*4; f2[b] = z[c]/r2; f2[c] = -(z[b]/r2)
    return {b: [cp_*y - sp*x for x, y in zip(f1, f2)], c: [cp_*x + sp*y for x, y in zip(f1, f2)]}
TRIPLES = [((1, 2, 3), 0), ((0, 2, 3), 1), ((0, 1, 3), 2), ((0, 1, 2), 3)]
def forms(z, tau, W, one=None):
    """W[t] = {entry index: weight} (weights sum to 1 per triple).  Returns for each ray i the pair (t1, t2) of the two lock quantities."""
    out = []; B = [[[0.]*3 for _ in range(3)] for _ in range(4)]; one = [1 - sq(z[i]) for i in range(4)] if one is None else one
    for t, (T, l) in enumerate(TRIPLES):
        for ei, q in W[t].items():
            if q == 0: continue
            for i, u in entry(z, T, l, ENTRIES[ei]).items():
                co = [j for j in range(4) if j != i]; f = sq(z[l])/one[i]*q
                for p in range(3):
                    if u == "I": B[i][p][p] = B[i][p][p] + f
                    else:
                        for r in range(3): B[i][p][r] = B[i][p][r] + f*u[co[p]]*u[co[r]]
    for i in range(4):
        M = [[(tau if p == r else 0.) - B[i][p][r] for r in range(3)] for p in range(3)]; ze = [z[j] for j in range(4) if j != i]
        zBz = sum(ze[p]*M[p][r]*ze[r] for p in range(3) for r in range(3)); t1 = (M[0][0] + M[1][1] + M[2][2])*one[i] - zBz
        adj = [[M[(r+1) % 3][(p+1) % 3]*M[(r+2) % 3][(p+2) % 3] - M[(r+1) % 3][(p+2) % 3]*M[(r+2) % 3][(p+1) % 3] for r in range(3)] for p in range(3)]
        t2 = sum(ze[p]*adj[p][r]*ze[r] for p in range(3) for r in range(3)); out.append((t1, t2))
    return out
def zbox(lo, hi):
    """interval z for the box [lo, hi] in (z_1, z_2, z_3); returns None if 1 - sum z_i^2 is not certified positive."""
    z = [Iv(lo[k], hi[k]) for k in range(3)]; r = 1 - (z[0].sq() + z[1].sq() + z[2].sq())
    if r.lo <= 0: return None
    return z + [r.sqrt()], [1 - z[0].sq(), 1 - z[1].sq(), 1 - z[2].sq(), z[0].sq() + z[1].sq() + z[2].sq()]        # c_4 = 1 - z_4^2 = z_1^2 + z_2^2 + z_3^2
def outside(lo, hi):
    """True if the box certifiably misses the domain 0 <= z_1 <= z_2 <= z_3 <= z_4, sum z_i^2 = 1."""
    if lo[0] > hi[1] or lo[1] > hi[2]: return True
    a = Iv(lo[0], hi[0]).sq() + Iv(lo[1], hi[1]).sq() + Iv(lo[2], hi[2]).sq(); return (1 - a - Iv(lo[2]).sq()).hi < 0       # z_4^2 < z_3^2 on the whole box
def mats(z, W, one):
    """for each ray i: (S, fx) with S = sum f v v^T (4x4, upper triangle as dict), v = u - u_i d_i/c_i the projection of u onto psi_i^perp
    (u perp z, so <u, d_i> = u_i), f = z_l^2 q / c_i, and fx = the sum of f over crude entries (whose leakage operator is <= K_i)."""
    S = [{(p, r): 0. for p in range(4) for r in range(p, 4)} for _ in range(4)]; fx = [0.]*4
    for t, (T, l) in enumerate(TRIPLES):
        for ei, q in W[t].items():
            for i, u in entry(z, T, l, ENTRIES[ei]).items():
                f = sq(z[l])/one[i]*q
                if u == "I": fx[i] = fx[i] + f; continue
                k = u[i]/one[i]; v = [u[j] + k*z[i]*z[j] - (k if j == i else 0.) for j in range(4)]; fv = [f*x for x in v]
                for p in range(4):
                    for r in range(p, 4): S[i][(p, r)] = S[i][(p, r)] + fv[p]*v[r]
    return S, fx
def posdef(M):
    """interval Gaussian elimination on a symmetric 4x4 interval matrix (list of lists of Iv): True if all pivots are certified > 0,
    which implies that every symmetric matrix inside is positive definite."""
    A = [row[:] for row in M]
    for k in range(4):
        if A[k][k].lo <= 0: return False
        for p in range(k + 1, 4):
            m = A[p][k]/A[k][k]
            for r in range(p, 4): A[p][r] = A[p][r] - m*A[k][r]; A[r][p] = A[p][r]
    return True
def check(lo, hi, tau, W):
    """rigorous: True only if the lock with weights W holds at tau for every z in the box (on the unit sphere).
    Lock for ray i  <=>  (tau - fx) I - S >= 0 on R^4 (S is supported on psi_i^perp, the crude part is <= fx K_i).
    Each entry is enclosed in mean-value form, value(centre) + sum_k (d/dz_k)(box) (z_k - centre_k), with gradients from interval
    automatic differentiation (z_4 = sqrt(1 - z_1^2 - z_2^2 - z_3^2) differentiated through); then interval Gaussian elimination."""
    zc = zbox(lo, hi)
    if zc is None: return False
    ce = [(a + b)/2 for a, b in zip(lo, hi)]; hw = [Iv(-max(c - a, b - c), max(c - a, b - c)) for a, b, c in zip(lo, hi, ce)]
    try:
        z0 = zbox(ce, ce); S0, x0 = mats(z0[0], W, z0[1])
        zd = [Dn(Iv(lo[k], hi[k]), [Iv(1. if j == k else 0.) for j in range(3)]) for k in range(3)]; s2 = zd[0].sq() + zd[1].sq() + zd[2].sq()
        Sd, xd = mats(zd + [(1 - s2).sqrt()], W, [1 - zd[0].sq(), 1 - zd[1].sq(), 1 - zd[2].sq(), s2])
    except ZeroDivisionError: return False
    def enc(a0, a1):
        if not isinstance(a1, Dn): return Iv(a0) if not isinstance(a0, Iv) else a0
        return a0 + a1.g[0]*hw[0] + a1.g[1]*hw[1] + a1.g[2]*hw[2]
    for i in range(4):
        d = tau - enc(x0[i], xd[i]); M = [[None]*4 for _ in range(4)]
        for p in range(4):
            for r in range(p, 4): e = enc(S0[i][(p, r)], Sd[i][(p, r)]); M[p][r] = M[r][p] = (d - e) if p == r else -e
        if not posdef(M): return False
    return True
def check_det(lo, hi, tau, W):
    """rigorous: True only if the lock with weights W holds at tau for every z in the box (that lies on the sphere).
    Mean-value form: f(z) in f(centre) + sum_k (df/dz_k)(box) (z_k - centre_k), gradients by interval automatic differentiation
    (z_4 = sqrt(1 - z_1^2 - z_2^2 - z_3^2) is differentiated through)."""
    zc = zbox(lo, hi)
    if zc is None: return False
    ce = [(a + b)/2 for a, b in zip(lo, hi)]; hw = [Iv(-max(c - a, b - c), max(c - a, b - c)) for a, b, c in zip(lo, hi, ce)]
    try:
        z0 = zbox(ce, ce); f0 = forms(z0[0], tau, W, z0[1])
        zd = [Dn(Iv(lo[k], hi[k]), [Iv(1. if j == k else 0.) for j in range(3)]) for k in range(3)]; s2 = zd[0].sq() + zd[1].sq() + zd[2].sq()
        fd = forms(zd + [(1 - s2).sqrt()], tau, W, [1 - zd[0].sq(), 1 - zd[1].sq(), 1 - zd[2].sq(), s2])
    except ZeroDivisionError: return False
    for (a0, b0), (a1, b1) in zip(f0, fd):
        for p0, p1 in ((a0, a1), (b0, b1)):
            if (p0 + p1.g[0]*hw[0] + p1.g[1]*hw[1] + p1.g[2]*hw[2]).lo < 0: return False
    return True
def check_naive(lo, hi, tau, W):
    zc = zbox(lo, hi)
    if zc is None: return False
    try: f = forms(zc[0], tau, W, zc[1])
    except ZeroDivisionError: return False
    return all(t1.lo >= 0 and t2.lo >= 0 for t1, t2 in f)
def usable(lo, hi):
    """entries of each triple that are non-singular on the whole box."""
    zc = zbox(lo, hi); out = []
    for T, l in TRIPLES:
        ok = set()
        for ei, e in enumerate(ENTRIES):
            try: entry(zc[0], T, l, e); ok.add(ei)
            except ZeroDivisionError: pass
        out.append(ok)
    return out
def parse(ks, K):
    for t in range(4):
        if any(k < 0 for _, k in ks[t]) or sum(k for _, k in ks[t]) != K: raise SystemExit("FAIL: weights")
    return [{ei: Iv(k)/Iv(K) for ei, k in ks[t]} for t in range(4)]
def walk(node, lo, size, tau, K, stat, W=None):
    """verifies a certificate tree on the cube lo + [0, size]^3; raises SystemExit on any failure.
    node: "O" (outside the domain) | "I" (leaf certified with the weights inherited from the nearest ancestor that carries some)
          | ["C", weights] (leaf with its own weights) | ["S", weights or 0, 8 children] (split; weights are passed down)."""
    hi = [x + size for x in lo]
    if node == "O":
        if not outside(lo, hi): raise SystemExit("FAIL: box claimed outside the domain is not")
        stat[0] += 1; return
    if node == "I" or node[0] == "C":
        if node != "I": W = parse(node[1], K)
        if W is None or not check(lo, hi, tau, W): raise SystemExit("FAIL: lock not certified on a leaf")
        stat[1] += 1; return
    if node[0] != "S" or len(node) != 10: raise SystemExit("FAIL: malformed tree")
    if node[1] != 0: W = parse(node[1], K)
    h = size/2; stat[2] += 1; k = 2
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): walk(node[k], [lo[0] + a*h, lo[1] + b*h, lo[2] + c*h], h, tau, K, stat, W); k += 1
