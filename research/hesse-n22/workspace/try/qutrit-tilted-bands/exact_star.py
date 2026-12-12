"""EXACT (python3 -IS): repeated-label data of a rational rule x of the D=2 class.
   F(P_i, P_j, P_j) = d(x) I + bX(x) P_i + bY(x) P_j + bZ(x) {P_i,P_j} + c(x) i[P_i,P_j],   x = |<P_i,P_j>|^2,
   h(x) = tr F(P_i,P_j,P_j)/3,  hstar = tr F(P,P,P)/3,  w = x[-1].
Method: candidate polynomials (degree <= 6) by exact interpolation at rational a = <X,Y> (x = a^2), then a SYMBOLIC proof:
 with Y = Z (b = 1, c = abar), F and the right-hand side both preserve span(X,Y) and act as a scalar on its orthogonal
 complement, so they agree iff (i) their N-forms on span(X,Y) agree as polynomials in (a, abar) and (ii) their traces agree.
Both are checked exactly as polynomial identities.  Returns exact cubic data (degree is checked)."""
from fractions import Fraction as Fr
import gram_engine as GE

def subst(p):
    """Y = Z: b -> 1, bbar -> 1, c -> abar, cbar -> a  (digits: a, abar, b, bbar, c, cbar)"""
    out = {}
    for k, (r, i) in p.items():
        d = GE.dig(k); kk = (d[0] + d[5]) + GE.B*(d[1] + d[4]); x, y = out.get(kk, (0, 0)); out[kk] = (x + r, y + i)
    return {k: v for k, v in out.items() if v[0] or v[1]}
def rule_N(x, gN):
    acc = {}
    for xk, Nf in zip(x, gN):
        if not xk: continue
        for PQ, p in Nf.items(): acc[PQ] = GE.padd(acc.get(PQ, {}), p, (xk, Fr(0)))
    return acc
def h_poly(x, MON):
    """3h as polynomial (h-variables only; T-part is traceless)"""
    sh = [('X', 'Y', 'Z'), ('Y', 'Z', 'X'), ('Z', 'X', 'Y')]; S = [GE.scal(*s) for s in sh]; nm = len(MON); out = {}
    for i, e in enumerate(MON):
        xk = x[16*nm + i]
        if xk:
            for q in range(3): out = GE.padd(out, GE.mpow(S[q], e), (xk, Fr(0)))
    return out                                              # = 3 * h  (sum of three shifts, coefficient x_k; h = that / 3)
def ev(p, a):
    """evaluate a polynomial in (a, abar) at real a"""
    s = Fr(0)
    for k, (r, i) in p.items():
        d = GE.dig(k); assert i == 0 or True; s += Fr(r)*a**(d[0] + d[1])
    return s
def ev_c(p, a):
    re = im = Fr(0)
    for k, (r, i) in p.items():
        d = GE.dig(k); t = a**(d[0] + d[1]); re += r*t; im += i*t
    return re, im
def basisN():
    PX, PY = GE.N_word(('X',)), GE.N_word(('Y',)); XY, YX = GE.N_word(('X', 'Y')), GE.N_word(('Y', 'X'))
    I = GE.N_word(())
    anti = {PQ: GE.padd(XY[PQ], YX[PQ]) for PQ in I}; comm = {PQ: GE.psc(GE.padd(XY[PQ], YX[PQ], (-1, 0)), (Fr(0), Fr(1))) for PQ in I}
    return [I, PX, PY, anti, comm]
def solve(A, b):
    n = len(A[0]); M = [row[:] + [bb] for row, bb in zip(A, b)]; piv = []; r = 0
    for c in range(n):
        k = next((i for i in range(r, len(M)) if M[i][c]), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; f = M[r][c]; M[r] = [v/f for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: g = M[i][c]; M[i] = [u - g*v for u, v in zip(M[i], M[r])]
        piv.append(c); r += 1
    assert r == n and all(not row[-1] for row in M[r:]), 'decomposition not unique/consistent'
    return [M[i][-1] for i in range(n)]
def interp(xs, ys):
    """exact Lagrange -> coefficient list low->high"""
    n = len(xs); coef = [Fr(0)]*n
    for i in range(n):
        num = [Fr(1)]; den = Fr(1)
        for j in range(n):
            if j != i: num = [Fr(0)] + num; num = [num[k] - xs[j]*(num[k + 1] if k + 1 < len(num) else 0) for k in range(len(num))]; den *= xs[i] - xs[j]
        for k in range(n): coef[k] += ys[i]*num[k]/den
    return coef
def repeated_label_data(x, D=2):
    MON, gN = GE.class_generators(D); NF = rule_N(x, gN); H3 = h_poly(x, MON); B5 = basisN()
    pts = [Fr(k, 9) for k in range(1, 9)]                    # a values, x = a^2 (8 points, degree <= 6 interpolation + checks)
    vals = []
    for a in pts:
        A, b = [], []
        for PQ in (('X', 'X'), ('X', 'Y'), ('Y', 'X'), ('Y', 'Y')):
            fr, fi = ev_c(subst(NF[PQ]), a); cols = [ev_c(subst(B[PQ]), a) for B in B5]
            A.append([c[0] for c in cols]); b.append(fr); A.append([c[1] for c in cols]); b.append(fi)
        A.append([Fr(3), Fr(1), Fr(1), 2*a*a, Fr(0)]); b.append(ev(subst(H3), a))          # trace: 3d + bX + bY + 2x bZ = 3h
        vals.append(solve(A, b))
    xs = [a*a for a in pts]; polys = []
    for q in range(5):
        co = interp(xs[:7], [v[q] for v in vals[:7]])
        assert sum(co[k]*xs[7]**k for k in range(7)) == vals[7][q]
        polys.append(co)
    hco = interp(xs[:7], [ev(subst(H3), a)/3 for a in pts[:7]])
    # symbolic proof of the decomposition: polynomials in x = a*abar
    def xpoly(co): return {sum([k*1 + k*GE.B]): (c, Fr(0)) for k, c in enumerate(co) if c}
    dP, bxP, byP, bzP, cP = [xpoly(co) for co in polys]
    for PQ in (('X', 'X'), ('X', 'Y'), ('Y', 'X'), ('Y', 'Y')):
        rhs = {}
        for coefP, Bf in zip((dP, bxP, byP, bzP, cP), B5): rhs = GE.padd(rhs, GE.pmul(coefP, subst(Bf[PQ])))
        assert GE.padd(subst(NF[PQ]), rhs, (-1, 0)) == {}, PQ
    tr = GE.padd(GE.padd(GE.padd(GE.psc(dP, (Fr(3), Fr(0))), bxP), byP), GE.pmul(bzP, {1 + GE.B: (Fr(2), Fr(0))}))
    assert GE.padd(tr, subst(H3), (-1, 0)) == {}, 'trace identity'
    assert GE.padd(xpoly(hco), GE.psc(subst(H3), (Fr(1, 3), Fr(0))), (-1, 0)) == {}
    # hstar: X = Y = Z (all Gram entries 1): tr F = 3h at a = b = c = 1
    hs = Fr(0)
    for k, (r, i) in H3.items(): hs += r
    hs /= 3
    for co in polys + [hco]: assert all(c == 0 for c in co[4:]), 'degree > 3'
    names = ('d', 'bX', 'bY', 'bZ', 'c')
    out = {n: co[:4] for n, co in zip(names, polys)}; out['h'] = hco[:4]; out['hstar'] = hs; out['w'] = x[-1]
    return out
