"""Exact certificate (python3 -IS, standard library only, run from any directory).

Setting.  Parseval frame sum_i c_i P_i = I on C^3, Gurvits weights w_T = c_i c_j c_k D_T (D_T = Gram determinant of the triple),
dual variables Y_i >= 0 with Y_i P_i = 0.   For a per-triple bound UB(T; Y):
        r(frame, UB) = sup_Y  sum_T w_T UB(T; Y) / sum_i c_i tr Y_i .
loss(B; Y) = sum_a <u_a|Y_a|u_a> for an orthonormal basis B = (u_a) labelled by the triple.   EX(T; Y) = min over all bases.
Branches:  P = loss(polar basis);  P{pq} = min over rotations of the polar basis in the column plane (p, q);
           A{s}{pq} = the same from the anchored basis at s;   L_s = A{s}{the two columns other than s} = min over all bases that
           contain psi_s (basis-free).      G1+ = min of the 3 P{pq} and the 9 A{s}{pq}.   Core-3 = min(L_0, L_1, L_2).
           Core-4 = min(P, L_s).  Core-6 = min(P{pq}, L_s).  Core-9 = min A{s}{pq}.  F1 = P.  G1 = min P{pq}.

THEOREM A (flagged tetrahedron: e1, (1, sqrt2 w^k, 0)/sqrt3 for k = 0, 1, 2 with weights 1/2, and the flag e3 with weight 1).
        r = (4 - sqrt6)/20 for G1+, Core-3, Core-4, Core-6 and Core-9, so v_crit = 1 - 3 r = (8 + 3 sqrt6)/20.
   lower bound: at Y* (Y_a = p (Pi_E - P_a) + q |e3><e3| on the four tetrahedron rays, Y_flag = 0, p = (6 + sqrt6)/20, q = (4 - sqrt6)/20)
                every one of the 12 branches of G1+ is >= q on every weighted triple (10 tight, 2 slack); the other cores are >= G1+
                at Y* because each of their branches is one of the 12 or is P >= P{pq}.
   (the comment "l_a ~ psi_a - kappa e^{-i phi} psi_b" below uses kappa = (1 - sqrt(1 - t^2))/t, t^2 = pair overlap^2: 1/3 here, 1/4 in A')
   upper bound: on each weighted triple {a, b, flag} the mixture  (1 - 2q) x polar basis (l_a, l_b, e3)  +  q x (psi_a; b <- e3; flag <- a')
                +  q x (a <- e3; psi_b; flag <- b')  (weights w_T across triples) satisfies the kernel-leakage lock
                K_i N_i K_i <= q c_i K_i for every ray.  The first basis contains the flag (an instance of L_flag, of P{ab} and of
                A{flag}{ab}), the other two contain psi_a resp. psi_b (instances of L_a, L_b).  Hence sum_T w_T UB <= q sum c_i tr Y_i.
THEOREM A' (flagged trine, n = 4: (1,0,0), (-1, +-sqrt3, 0)/2 with weights 2/3, flag e3 with weight 1).  Same statement and proof with
        r = (5 - 2 sqrt3)/26,  v_crit = (11 + 6 sqrt3)/26.   In both cases r = s/(2(1 + s)), s = 1 - sqrt(1 - t^2).
THEOREM B (Hesse SIC, weights 1/3).   r = (1 - t_3)/3 with t_3 = (1 + 4 cos(pi/9))/6, for F1, F4, G1, G1+, Core-4, Core-6 and EX.
   F1:   K_i (sum_{T contains i} w_T |u_i^T><u_i^T|) K_i = ((1 - t_3)/9) K_i exactly, so sum_T w_T F1(T; Y) = ((1 - t_3)/3) sum c_i tr Y_i
         for EVERY Y (u^T = polar basis of T).
   EX:   for every weighted triple, Lambda_T = sum_a P_a |u_a><u_a| is Hermitian with Lambda_T >= P_a for all a, hence
         max_B sum_a <u_a|P_a|u_a> <= tr Lambda_T = polar value, i.e. the polar basis is optimal at the isotropic Y_i = K_i.
         So r(EX) >= r(F1); every bound listed lies between EX and F1 pointwise.

Arithmetic: real number fields Q[x]/(m) with x an isolated real root (m = x^4 - 10x^2 + 1, x = sqrt2 + sqrt3;  m = 64x^6 - 96x^4 + 36x^2 - 3,
x = cos(pi/18)), elements are rational coefficient vectors; equalities are identities in the quotient ring (sound for any m);
signs of non-zero elements are decided by rational interval evaluation (the script aborts if an interval straddles 0)."""
from fractions import Fraction as Fr
from itertools import combinations
import sys
class Field:
    def __init__(s, m, lo, hi):
        lead = Fr(m[-1]); s.m = [Fr(c)/lead for c in m]; s.d = d = len(m) - 1; s.red = []; cur = [-c for c in s.m[:-1]]
        for _ in range(d - 1): s.red.append(cur); top = cur[-1]; cur = [(cur[i-1] if i else Fr(0)) - top*s.m[i] for i in range(d)]
        ev = lambda x: sum(c*x**k for k, c in enumerate(s.m)); lo, hi = Fr(lo), Fr(hi); assert ev(lo)*ev(hi) < 0
        for _ in range(260):
            mid = (lo + hi)/2
            if ev(mid) == 0: lo = hi = mid; break
            if ev(lo)*ev(mid) < 0: hi = mid
            else: lo = mid
        s.lo, s.hi = lo, hi; assert lo > 0; s.zero = (Fr(0),)*d
    def mul(s, a, b):
        d = s.d; t = [Fr(0)]*(2*d - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y: t[i+j] += x*y
        out = t[:d]
        for k in range(d, 2*d - 1):
            if t[k]:
                rk = s.red[k-d]
                for i in range(d): out[i] += t[k]*rk[i]
        return tuple(out)
    def inv(s, a):
        d = s.d; cols = []; cur = tuple(a); x = (Fr(0), Fr(1)) + (Fr(0),)*(d - 2)
        for j in range(d): cols.append(cur); cur = s.mul(cur, x)
        M = [[cols[j][i] for j in range(d)] + [Fr(1 if i == 0 else 0)] for i in range(d)]
        for c in range(d):
            p = next(r for r in range(c, d) if M[r][c] != 0); M[c], M[p] = M[p], M[c]; pv = M[c][c]; M[c] = [v/pv for v in M[c]]
            for r in range(d):
                if r != c and M[r][c] != 0: f = M[r][c]; M[r] = [v - f*w for v, w in zip(M[r], M[c])]
        out = tuple(M[i][d] for i in range(d)); assert s.mul(out, a) == (Fr(1),) + (Fr(0),)*(d - 1); return out
    def sign(s, a):
        if not any(a): return 0
        L = U = Fr(0)
        for c in reversed(a): L, U = L*s.lo + c if L >= 0 else L*s.hi + c, U*s.hi + c if U >= 0 else U*s.lo + c
        if L > 0: return 1
        if U < 0: return -1
        raise SystemExit("FAIL: sign undecided")
class E:
    """element re + i im of F(i)."""
    __slots__ = ("F", "re", "im")
    def __init__(s, F, re, im=None): s.F = F; s.re = re; s.im = F.zero if im is None else im
    def __add__(s, o): return E(s.F, tuple(a + b for a, b in zip(s.re, o.re)), tuple(a + b for a, b in zip(s.im, o.im)))
    def __sub__(s, o): return E(s.F, tuple(a - b for a, b in zip(s.re, o.re)), tuple(a - b for a, b in zip(s.im, o.im)))
    def __neg__(s): return E(s.F, tuple(-a for a in s.re), tuple(-a for a in s.im))
    def __mul__(s, o):
        if not isinstance(o, E): o = Fr(o); return E(s.F, tuple(a*o for a in s.re), tuple(a*o for a in s.im))
        m = s.F.mul; z = s.F.zero; rr = m(s.re, o.re) if any(s.re) and any(o.re) else z; ii = m(s.im, o.im) if any(s.im) and any(o.im) else z
        ri = m(s.re, o.im) if any(s.re) and any(o.im) else z; ir = m(s.im, o.re) if any(s.im) and any(o.re) else z
        return E(s.F, tuple(a - b for a, b in zip(rr, ii)), tuple(a + b for a, b in zip(ri, ir)))
    def conj(s): return E(s.F, s.re, tuple(-a for a in s.im))
    def rinv(s): assert not any(s.im); return E(s.F, s.F.inv(s.re))
    def iszero(s): return not any(s.re) and not any(s.im)
    def __eq__(s, o): return s.re == o.re and s.im == o.im
    def sign(s): assert not any(s.im), "not real"; return s.F.sign(s.re)
def const(F, q): return E(F, (Fr(q),) + (Fr(0),)*(F.d - 1))
def poly(F, coeffs): return E(F, tuple(Fr(c) for c in coeffs) + (Fr(0),)*(F.d - len(coeffs)))
# ---- 3-vectors and 3x3 matrices over E ----
def inner(u, v): return u[0].conj()*v[0] + u[1].conj()*v[1] + u[2].conj()*v[2]
def outer(u, v): return [[a*b.conj() for b in v] for a in u]
def madd(A, B): return [[a + b for a, b in zip(r, q)] for r, q in zip(A, B)]
def msub(A, B): return [[a - b for a, b in zip(r, q)] for r, q in zip(A, B)]
def mscal(A, x): return [[a*x for a in r] for r in A]
def mmul(A, B): return [[A[i][0]*B[0][j] + A[i][1]*B[1][j] + A[i][2]*B[2][j] for j in range(3)] for i in range(3)]
def tr(A): return A[0][0] + A[1][1] + A[2][2]
def meq(A, B): return all(a == b for r, q in zip(A, B) for a, b in zip(r, q))
def herm(A): return all(A[i][j] == A[j][i].conj() for i in range(3) for j in range(3))
def det(A): return A[0][0]*(A[1][1]*A[2][2] - A[1][2]*A[2][1]) - A[0][1]*(A[1][0]*A[2][2] - A[1][2]*A[2][0]) + A[0][2]*(A[1][0]*A[2][1] - A[1][1]*A[2][0])
def minors(A):
    out = [A[i][i] for i in range(3)] + [A[i][i]*A[j][j] - A[i][j]*A[j][i] for i, j in ((0, 1), (0, 2), (1, 2))] + [det(A)]; return out
def psd(A):
    """Hermitian 3x3 is PSD iff all 7 principal minors are >= 0.  Returns (ok, number of minors that are exactly zero)."""
    assert herm(A); sg = [x.sign() for x in minors(A)]; return all(v >= 0 for v in sg), sg.count(0)
def pd(A): assert herm(A); return A[0][0].sign() > 0 and (A[0][0]*A[1][1] - A[0][1]*A[1][0]).sign() > 0 and det(A).sign() > 0
def proj(F, u): n = inner(u, u); return mscal(outer(u, u), n.rinv())
def ident(F): return [[const(F, 1 if i == j else 0) for j in range(3)] for i in range(3)]
def zeros(F): return [[const(F, 0)]*3 for _ in range(3)]
CHECKS = [0]
def ok(cond, what):
    CHECKS[0] += 1
    if not cond: raise SystemExit("FAIL: " + what)
# =====================================================================================================================
def theorem_A():
    F = Field([1, 0, -10, 0, 1], 3, 4); th = poly(F, [0, 1]); th3 = th*th*th                    # theta = sqrt2 + sqrt3
    s2 = (th3 - th*9)*Fr(1, 2); s3 = (th*11 - th3)*Fr(1, 2); s6 = s2*s3; one = const(F, 1); zero = const(F, 0); I = E(F, F.zero, one.re)
    ok(s2*s2 == const(F, 2) and s3*s3 == const(F, 3) and s2.sign() > 0 and s3.sign() > 0, "sqrt2, sqrt3")
    w = (I*s3 - one)*Fr(1, 2); ok(w*w*w == one and not (w == one), "omega")
    tet = [[one, zero, zero]] + [[one, s2*wk, zero] for wk in (one, w, w*w)] + [[zero, zero, one]]          # unnormalised
    tri = [[one, zero, zero], [-one, s3, zero], [-one, -s3, zero], [zero, zero, one]]
    flagged(F, "A: flagged tetrahedron", tet, [Fr(1, 2)]*4 + [Fr(1)], Fr(1, 3), const(F, 3) - s6, (const(F, 4) - s6)*Fr(1, 20), (const(F, 8) + s6*3)*Fr(1, 20), "(4 - sqrt6)/20", "(8 + 3 sqrt6)/20")
    flagged(F, "A': flagged trine", tri, [Fr(2, 3)]*3 + [Fr(1)], Fr(1, 4), const(F, 4) - s3*2, (const(F, 5) - s3*2)*Fr(1, 26), (const(F, 11) + s3*6)*Fr(1, 26), "(5 - 2 sqrt3)/26", "(11 + 6 sqrt3)/26")
def flagged(F, name, rays, c, tsq, kt, q, vcrit, qs, vs):
    """flag e3 (last ray) + equiangular rays in e3^perp with overlap^2 = tsq;  kt = kappa/t with kappa = (1 - sqrt(1 - tsq))/t."""
    one = const(F, 1); n = len(rays); m = n - 1; nw = m*(m - 1)//2
    ok((kt*tsq - one)*(kt*tsq - one) == const(F, 1 - tsq) and (one - kt*tsq).sign() > 0, "kappa t = 1 - sqrt(1 - t^2)")
    P = [proj(F, r) for r in rays]; Id = ident(F); K = [msub(Id, p) for p in P]
    S = zeros(F)
    for i in range(n): S = madd(S, mscal(P[i], c[i]))
    ok(meq(S, Id), "Parseval")
    p = const(F, Fr(1, 2)) - q; ok(p.sign() > 0 and q.sign() > 0, "p, q > 0")
    ok(one - q*3 == vcrit, "v_crit = 1 - 3 r")
    e3 = rays[m]; E3 = P[m]; PiE = msub(Id, E3)
    Y = [madd(mscal(msub(PiE, P[a]), p), mscal(E3, q)) for a in range(m)] + [zeros(F)]
    tot = const(F, 0)
    for i in range(n):
        ok(meq(mmul(Y[i], P[i]), zeros(F)) and psd(Y[i])[0], "Y* feasible"); tot = tot + tr(Y[i])*c[i]
    ok(tot == one, "Y* normalised: sum c_i tr Y_i = 1")
    # Gurvits weights
    wts = {}; sw = const(F, 0)
    for T in combinations(range(n), 3):
        G = [[inner(rays[a], rays[b]) for b in T] for a in T]; nn = inner(rays[T[0]], rays[T[0]])*inner(rays[T[1]], rays[T[1]])*inner(rays[T[2]], rays[T[2]])
        D = det(G)*nn.rinv(); wT = D*(c[T[0]]*c[T[1]]*c[T[2]]); sw = sw + wT
        if not wT.iszero(): wts[T] = wT; ok(D == const(F, 1 - tsq) and T[2] == m, "weighted triples are {a, b, flag} with D = 1 - t^2")
    ok(sw == one and len(wts) == nw, "sum of Gurvits weights = 1; weighted triples = pairs of in-plane rays with the flag")
    def branch(Q, T, pl):
        """returns (L, disc) with branch value = X + (tau - sqrt(disc))/2 and  value >= q  iff  L := 2(X - q) + tau >= 0 and L^2 >= disc."""
        pp, qq = pl; o = 3 - pp - qq; Pi = madd(Q[pp], Q[qq]); Dl = msub(Y[T[pp]], Y[T[qq]]); A = mmul(mmul(Pi, Dl), Pi); tau = tr(A)
        X = tr(mmul(Q[o], Y[T[o]])) + tr(mmul(Pi, Y[T[qq]])); disc = tr(mmul(A, A))*2 - tau*tau; return (X - q)*2 + tau, disc
    N = [zeros(F) for _ in range(n)]; ntight = nslack = 0
    for T, wT in wts.items():
        a, b, f = T; ra, rb = rays[a], rays[b]; g = inner(ra, rb); na = inner(ra, ra); nb = inner(rb, rb)        # g = <a|b> unnormalised
        ok(g*g.conj() == na*nb*tsq, "pair overlap^2 = t^2")
        # polar basis: l_a ~ psi_a - kappa e^{-i phi} psi_b, l_b ~ psi_b - kappa e^{i phi} psi_a   (psi normalised, <psi_a|psi_b> = t e^{i phi}, t = 1/sqrt3)
        # with unnormalised rays r = sqrt(n) psi:  l_a ~ r_a - kappa sqrt3 conj(g)/n_b r_b,  l_b ~ r_b - kappa sqrt3 g/n_a r_a   (then rescaled so that the norms agree)
        la = [x - y*(kt*g.conj()*nb.rinv()) for x, y in zip(ra, rb)]; lb = [(y - x*(kt*g*na.rinv()))*1 for x, y in zip(ra, rb)]
        # normalise the rays' scale: work with la/sqrt(na), lb/sqrt(nb): norms^2 are <la|la>/na and <lb|lb>/nb
        nla = inner(la, la)*na.rinv(); nlb = inner(lb, lb)*nb.rinv(); ok(nla == nlb and inner(la, lb).iszero() and inner(la, e3).iszero() and inner(lb, e3).iszero(), "Lowdin pair orthogonal, equal norms")
        # U^* Psi restricted to the pair, up to the common positive factor 1/sqrt(nla): M = [[<la|ra>/na, <la|rb>/sqrt(na nb)], [<lb|ra>/sqrt(na nb), <lb|rb>/nb]]
        m11 = inner(la, ra)*na.rinv(); m22 = inner(lb, rb)*nb.rinv(); x12 = inner(la, rb); x21 = inner(lb, ra)
        ok(not any(m11.im) and not any(m22.im) and m11.sign() > 0 and m22.sign() > 0 and x12 == x21.conj() and (m11*m22*(na*nb) - x12*x21).sign() > 0, "U^* Psi Hermitian positive definite: (l_a, l_b, e3) is the polar basis")
        Qpol = [proj(F, la), proj(F, lb), E3]
        ap = [y - x*(g*na.rinv()) for x, y in zip(ra, rb)]; bp = [x - y*(g.conj()*nb.rinv()) for x, y in zip(ra, rb)]       # a' = P_a^perp psi_b, b' = P_b^perp psi_a
        ok(inner(ap, ra).iszero() and inner(ap, e3).iszero() and inner(bp, rb).iszero() and inner(bp, e3).iszero(), "projected pairs already orthogonal: anchored bases need no Lowdin step")
        QA = [P[a], proj(F, ap), E3]; QB = [proj(F, bp), P[b], E3]; QF = Qpol                                           # anchored at a, at b, at the flag (= polar)
        for Q in (Qpol, QA, QB):
            ok(meq(madd(madd(Q[0], Q[1]), Q[2]), Id) and all(meq(mmul(x, x), x) and tr(x) == one for x in Q), "start basis is an orthonormal basis")
        for Q in (Qpol, QA, QB, QF):                                                                                     # 3 + 9 = the 12 branches of G1+
            for pl in ((0, 1), (0, 2), (1, 2)):
                L, disc = branch(Q, T, pl); gap = L*L - disc; ok(L.sign() >= 0 and gap.sign() >= 0, "branch >= q at Y*")
                if gap.iszero(): ntight += 1
                else: nslack += 1
        # primal mixture: (1 - 2q) polar + q (psi_a; b <- e3; flag <- a') + q (a <- e3; psi_b; flag <- b')
        Ba = [P[a], E3, proj(F, ap)]; Bb = [E3, P[b], proj(F, bp)]
        ok(meq(madd(Ba[1], Ba[2]), K[a]) and meq(madd(Bb[0], Bb[2]), K[b]) and meq(madd(Qpol[0], Qpol[1]), K[f]), "mixture bases contain psi_a, psi_b, flag: instances of L_a, L_b, L_flag")
        for Q, wgt in ((Qpol, one - q*2), (Ba, q), (Bb, q)):
            for pos, i in enumerate(T): N[i] = madd(N[i], mscal(mmul(mmul(K[i], Q[pos]), K[i]), wT*wgt))
    ok(ntight == 10*nw and nslack == 2*nw, "10 tight and 2 slack branches on each weighted triple (4 x 3 evaluated, anchored-at-flag = polar)")
    nz = []
    for i in range(n):
        good, z = psd(msub(mscal(K[i], q*c[i]), N[i])); ok(good, "lock: K_i N_i K_i <= q c_i K_i"); nz.append(z)
    print("THEOREM %s verified: r = %s and v_crit = %s for G1+, Core-3, Core-4, Core-6, Core-9" % (name, qs, vs))
    print("   lower bound: 12 branches x %d triples at Y*: %d tight, %d slack, none below r" % (nw, ntight, nslack))
    print("   upper bound: %d bases, lock slack matrices PSD on all %d rays (zero principal minors per ray: %s)" % (3*nw, n, nz))
def theorem_B():
    F = Field([-3, 0, 36, 0, -96, 0, 64], Fr(9, 10), 1); cc = poly(F, [0, 1]); one = const(F, 1); zero = const(F, 0); I = E(F, F.zero, one.re)   # cc = cos(pi/18)
    s3 = cc*cc*cc*8 - cc*6; ok(s3*s3 == const(F, 3) and s3.sign() > 0, "sqrt3 = 2 cos(pi/6) = 8c^3 - 6c")
    w = (I*s3 - one)*Fr(1, 2); w2 = w*w; ok(w2*w == one, "omega")
    t3 = (cc*cc*8 - const(F, 3))*Fr(1, 6)                                                    # (1 + 4 cos(pi/9))/6, cos(pi/9) = 2c^2 - 1
    c9 = cc*cc*2 - one; ok(c9*c9*c9*8 - c9*6 - one == zero and (c9 - const(F, Fr(9, 10))).sign() > 0, "2c^2 - 1 = cos(pi/9): root of 8y^3 - 6y - 1 above 0.9")
    lam = (one - t3)*Fr(1, 9); pw = [one, w, w2]
    rays = []
    for a in range(3):
        for b in range(3):
            v = [zero, pw[b], -pw[(2*b) % 3]]; rays.append([v[(j - a) % 3] for j in range(3)])
    n = 9; Id = ident(F); P = [mscal(outer(r, r), Fr(1, 2)) for r in rays]; K = [msub(Id, p) for p in P]; S = zeros(F)
    for i in range(n): S = madd(S, mscal(P[i], Fr(1, 3)))
    ok(meq(S, Id), "Hesse: Parseval with c_i = 1/3")
    for i, j in combinations(range(n), 2): g = inner(rays[i], rays[j]); ok(g*g.conj() == one, "Hesse: SIC overlaps 1/4")
    e1 = cc*2; e2 = cc*cc*2 - const(F, Fr(3, 4)); e3 = s3*Fr(1, 8)          # elementary symmetric functions of cos 10, cos 50, cos 70 (degrees)
    M = [zeros(F) for _ in range(n)]; sw = zero; nT = 0; nzero = 0
    for T in combinations(range(n), 3):
        G = [[inner(rays[a], rays[b])*Fr(1, 2) for b in T] for a in T]; D = det(G); ok(not any(D.im), "D real")
        if D.iszero(): nzero += 1; continue
        ok(D == const(F, Fr(3, 8)), "D_T = 3/8"); wT = Fr(1, 27)*Fr(3, 8); sw = sw + const(F, wT); nT += 1
        Gh = mscal(G, Fr(1, 2))                                              # G/2 has eigenvalues cos^2 of 10, 50, 70 degrees
        A = madd(Gh, mscal(Id, e2)); dA = det(A); adj = [[(A[(j+1) % 3][(i+1) % 3]*A[(j+2) % 3][(i+2) % 3] - A[(j+1) % 3][(i+2) % 3]*A[(j+2) % 3][(i+1) % 3]) for j in range(3)] for i in range(3)]
        Ainv = mscal(adj, dA.rinv()); ok(meq(mmul(A, Ainv), Id), "inverse")
        H = mmul(madd(mscal(Gh, e1), mscal(Id, e3)), Ainv)                   # H' = (e1 G/2 + e3)(G/2 + e2)^{-1}
        ok(meq(mmul(H, H), Gh) and pd(H), "H'^2 = G/2 and H' positive definite: sqrt(2) H' = G^{1/2}")
        dH = det(H); adjH = [[(H[(j+1) % 3][(i+1) % 3]*H[(j+2) % 3][(i+2) % 3] - H[(j+1) % 3][(i+2) % 3]*H[(j+2) % 3][(i+1) % 3]) for j in range(3)] for i in range(3)]
        Sm = mscal(adjH, dH.rinv()); ok(meq(mmul(H, Sm), Id), "H'^{-1}")
        # polar basis u_a = sum_b psi_b (G^{-1/2})_{ba} = (1/2) sum_b f_b S_{ba}   (psi_b = f_b/sqrt2, G^{-1/2} = S/sqrt2)
        U = [[rays[T[0]][k]*Sm[0][a] + rays[T[1]][k]*Sm[1][a] + rays[T[2]][k]*Sm[2][a] for k in range(3)] for a in range(3)]
        Q = [mscal(outer(u, u), Fr(1, 4)) for u in U]
        ok(all(inner(U[a], U[b]) == const(F, 4 if a == b else 0) for a in range(3) for b in range(3)), "polar basis orthonormal")
        Lam = zeros(F)
        for a in range(3): M[T[a]] = madd(M[T[a]], mscal(Q[a], wT)); Lam = madd(Lam, mmul(P[T[a]], Q[a]))
        for a in range(3): ok(psd(msub(Lam, P[T[a]]))[0], "Lambda_T >= P_a")
    ok(sw == one and nT == 72 and nzero == 12, "Hesse: 72 weighted triples (w = 1/72), 12 collinear, weights sum to 1")
    for i in range(n): ok(meq(mmul(mmul(K[i], M[i]), K[i]), mscal(K[i], lam)), "K_i M_i K_i = ((1 - t_3)/9) K_i")
    ok((t3 - const(F, Fr(79312, 100000))).sign() > 0 and (const(F, Fr(79313, 100000)) - t3).sign() > 0, "t_3 in (0.79312, 0.79313)")
    print("THEOREM B verified: Hesse, r = (1 - t_3)/3, t_3 = (1 + 4 cos(pi/9))/6, for F1 (identically in Y) and for EX <= G1+, G1, F4, Core-4, Core-6 <= F1")
    print("   72 polar bases exact; Lambda_T >= P_a on all 216 (triple, ray) pairs; K_i M_i K_i = ((1 - t_3)/9) K_i on all 9 rays")
if __name__ == "__main__":
    theorem_A(); theorem_B(); print("ALL CHECKS PASSED (%d)" % CHECKS[0])
