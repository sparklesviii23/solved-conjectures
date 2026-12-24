"""ALGEBRA-13: bicrossed product of two commutative Hopf algebras k^X, k^Y
obtained as the cocycle twist E = (k^{X x Y})_J of the function algebra,
J = 1(x)1 - (1/2)(1-s)(x)(1-t) in k[X] (x) k[Y], s in X, t in Y involutions.

Everything is exact over Q (fractions).  Usage:
  python -I twist.py            # X = Y = S3 (main example)
  python -I twist.py control    # X = S3, Y = C2 (control: must be meta-abelian)
Checks:
  * E is an associative unital bialgebra with antipode (exact).
  * A = k^X and H = k^Y are commutative Hopf subalgebras, m: A(x)H -> E bijective.
  * matched pair (A,H,>,<) recovered from the factorisation; axioms (1)-(6),
    module axioms, coalgebra-map axioms, and (7) checked exactly.
  * commutator ideal C, E_ab = E/C, coinvariants D = E^{co E_ab}; is D commutative?
"""
import sys, itertools
from fractions import Fraction as F

# ---------- groups ----------
def S3():
    els = list(itertools.permutations(range(3)))
    return els
def C2():
    return [(0, 1), (1, 0)]
def pmul(p, q):  # (p*q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(len(q)))
def pinv(p):
    r = [0]*len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)

control = len(sys.argv) > 1 and sys.argv[1] == 'control'
X = S3(); Y = C2() if control else S3()
eX = tuple(range(3)); eY = tuple(range(len(Y[0])))
sX = (1, 0, 2)                      # transposition in X
tY = (1, 0) if control else (1, 0, 2)  # involution in Y
G = [(x, y) for x in X for y in Y]
idx = {g: i for i, g in enumerate(G)}
n = len(G)
def gm(a, b): return (pmul(a[0], b[0]), pmul(a[1], b[1]))
def gi(a): return (pinv(a[0]), pinv(a[1]))
e = (eX, eY)

# ---------- twist J in k[G](x)k[G] (dict on pairs) ----------
s = (sX, eY); t = (eX, tY)
# J = 1(x)1 - 1/2 (1-s)(x)(1-t)
J = {}
def add(d, k, v):
    d[k] = d.get(k, 0) + v
    if d[k] == 0: del d[k]
add(J, (e, e), F(1));
for (u, cu) in [(e, 1), (s, -1)]:
    for (v, cv) in [(e, 1), (t, -1)]:
        add(J, (u, v), F(-1, 2)*cu*cv)
def tmul(P, Q):
    R = {}
    for (a, b), c in P.items():
        for (a2, b2), c2 in Q.items():
            add(R, (gm(a, a2), gm(b, b2)), c*c2)
    return R
JJ = tmul(J, J)
assert JJ == {(e, e): F(1)}, "J^2 != 1"
Jinv = J
# twist cocycle condition (J(x)1)(Delta(x)id)J = (1(x)J)(id(x)Delta)J
def t3mul(P, Q):
    R = {}
    for k, c in P.items():
        for k2, c2 in Q.items():
            add(R, tuple(gm(a, b) for a, b in zip(k, k2)), c*c2)
    return R
L = t3mul({(a, b, e): c for (a, b), c in J.items()}, {(a, a, b): c for (a, b), c in J.items()})
Rr = t3mul({(e, a, b): c for (a, b), c in J.items()}, {(a, b, b): c for (a, b), c in J.items()})
assert L == Rr, "twist condition fails"

# ---------- E = (k^G)_J : basis e_z (delta functions) ----------
# <e_a . e_b, z> = coeff of a(x)b in J (z(x)z) J^{-1}
M = {}  # M[(a,b)] = dict z -> coeff
for z in G:
    Dz = tmul(tmul(J, {(z, z): F(1)}), Jinv)
    for (a, b), c in Dz.items():
        M.setdefault((idx[a], idx[b]), {})[idx[z]] = c
def mul(u, v):  # u, v dense lists
    r = [F(0)]*n
    for i, ui in enumerate(u):
        if ui == 0: continue
        for j, vj in enumerate(v):
            if vj == 0: continue
            for k, c in M.get((i, j), {}).items():
                r[k] += ui*vj*c
    return r
def basis(i):
    v = [F(0)]*n; v[i] = F(1); return v
one = [F(1)]*n
E = [basis(i) for i in range(n)]
# unit, associativity (on basis)
for i in range(n):
    assert mul(one, E[i]) == E[i] and mul(E[i], one) == E[i]
prod = [[mul(E[i], E[j]) for j in range(n)] for i in range(n)]
def mulb(u, v):
    r = [F(0)]*n
    for i, ui in enumerate(u):
        if ui == 0: continue
        for j, vj in enumerate(v):
            if vj == 0: continue
            pij = prod[i][j]
            for k in range(n):
                if pij[k]: r[k] += ui*vj*pij[k]
    return r
for i in range(n):
    for j in range(n):
        for k in range(n):
            assert mulb(prod[i][j], E[k]) == mulb(E[i], prod[j][k])
print("E: dim", n, "associative, unital: OK")
# coproduct Delta(e_z) = sum_{ab=z} e_a (x) e_b ; check multiplicativity on basis
def Delta(i):
    z = G[i]; return {(idx[a], idx[gm(gi(a), z)]): F(1) for a in G}
def Dmul(P, Q):
    R = {}
    for (i, j), c in P.items():
        for (k, l), d in Q.items():
            pi, pj = prod[i][k], prod[j][l]
            for a in range(n):
                if pi[a] == 0: continue
                for b in range(n):
                    if pj[b] == 0: continue
                    add(R, (a, b), c*d*pi[a]*pj[b])
    return R
def Dvec(v):
    R = {}
    for i, c in enumerate(v):
        if c:
            for k, d in Delta(i).items(): add(R, k, c*d)
    return R
for i in range(n):
    for j in range(n):
        assert Dvec(prod[i][j]) == Dmul(Delta(i), Delta(j))
eps = [F(1) if G[i] == e else F(0) for i in range(n)]
for i in range(n):
    for j in range(n):
        assert sum(a*b for a, b in zip(prod[i][j], eps)) == eps[i]*eps[j]
# antipode of a cocycle twist: S_J(x) = U(x1) S(x2) U^{-1}(x3), U = J(1)S(J(2)) ... verify instead
# that the linear map S solving m(S(x)(x)1)Delta = eps 1 exists: solve convolution inverse of id.
print("E: bialgebra (Delta multiplicative, eps multiplicative): OK")

# ---------- linear algebra over Q ----------
def rref(rows):
    rows = [r[:] for r in rows]; piv = []; R = []
    for r in rows:
        for (pc, pr) in zip(piv, R):
            if r[pc]:
                f = r[pc]; r = [a - f*b for a, b in zip(r, pr)]
        nz = next((k for k, a in enumerate(r) if a), None)
        if nz is None: continue
        f = r[nz]; r = [a/f for a in r]
        for m_ in range(len(R)):
            if R[m_][nz]:
                g = R[m_][nz]; R[m_] = [a - g*b for a, b in zip(R[m_], r)]
        piv.append(nz); R.append(r)
    return R, piv
def inspan(v, R, piv):
    r = v[:]
    for pc, pr in zip(piv, R):
        if r[pc]:
            f = r[pc]; r = [a - f*b for a, b in zip(r, pr)]
    return not any(r)

# antipode: solve S on basis from  sum S(x1) x2 = eps(x) 1  (convolution inverse of id)
# unknown matrix S (n x n): sum_{a} S(e_a) e_{a^{-1}z} = eps(e_z) 1.
# Use S_J formula check: just verify existence by solving linear system.
import sympy
Ssym = sympy.Matrix(n, n, lambda i, j: sympy.Symbol(f's{i}_{j}'))
# build equations sparsely: for each z: sum_a sum_k S[k,a] * prod[k][idx(a^{-1}z)] = eps_z * one
eqs = []
rowsA = []; rhs = []
for zi, z in enumerate(G):
    for out in range(n):
        coeffs = {}
        for a in G:
            ai = idx[a]; bi = idx[gm(gi(a), z)]
            for k in range(n):
                c = prod[k][bi][out]
                if c: coeffs[(k, ai)] = coeffs.get((k, ai), 0) + c
        row = [F(0)]*(n*n)
        for (k, ai), c in coeffs.items(): row[k*n + ai] = c
        rowsA.append(row); rhs.append(eps[zi]*one[out])
Aug = [r + [b] for r, b in zip(rowsA, rhs)]
R_, piv_ = rref(Aug)
assert n*n not in piv_, "no antipode"
print("E: antipode exists (left convolution inverse of id solvable): OK")

# ---------- subalgebras A = k^X, H = k^Y ----------
# A: functions on G constant on fibres of G->X ; basis a_x = sum_y e_(x,y)
Ab = [[F(1) if G[i][0] == x else F(0) for i in range(n)] for x in X]
Hb = [[F(1) if G[i][1] == y else F(0) for i in range(n)] for y in Y]
RA, pA = rref(Ab); RH, pH = rref(Hb)
for u in Ab:
    for v in Ab:
        w = mulb(u, v); assert inspan(w, RA, pA); assert w == mulb(v, u)
for u in Hb:
    for v in Hb:
        w = mulb(u, v); assert inspan(w, RH, pH); assert w == mulb(v, u)
prods = [mulb(u, v) for u in Ab for v in Hb]
Rp, pp = rref(prods)
assert len(Rp) == n, "A(x)H -> E not bijective"
print("A=k^X, H=k^Y: commutative Hopf subalgebras; multiplication A(x)H -> E bijective: OK")
comm = any(mulb(E[i], E[j]) != mulb(E[j], E[i]) for i in range(n) for j in range(n))
print("E noncommutative:", comm)

# ---------- matched pair from the factorisation ----------
# coordinates of x in basis {a_x h_y}
Pm = prods  # index (xi, yi) -> vector ; solve coordinates
import sympy as sp
Pmat = sp.Matrix([[sp.Rational(c.numerator, c.denominator) for c in v] for v in Pm]).T  # n x n
Pinv = Pmat.inv()
def coords(v):
    vv = sp.Matrix([sp.Rational(c.numerator, c.denominator) for c in v])
    c = Pinv*vv
    return {(i // len(Y), i % len(Y)): F(int(sp.fraction(c[i])[0]), int(sp.fraction(c[i])[1])) for i in range(n) if c[i] != 0}
nX, nY = len(X), len(Y)
# T[(hy, ax)] = coordinates of h_y . a_x  in basis a_x' h_y'
T = {(yi, xi): coords(mulb(Hb[yi], Ab[xi])) for yi in range(nY) for xi in range(nX)}
# A coalgebra on basis a_x (delta functions of X): Delta a_x = sum_{x1 x2 = x} a_x1 (x) a_x2
# (h1 |> a1)(x)(h2 <| a2) = T(h(x)a)  ==> h |> a = (id(x)eps)T, h <| a = (eps(x)id)T
eXi = X.index(eX); eYi = Y.index(eY)
def lact(yi, xi):  # h_y |> a_x  in A (coordinates over x')
    r = [F(0)]*nX
    for (xp, yp), c in T[(yi, xi)].items():
        if yp == eYi: r[xp] += c
    return r
def ract(yi, xi):  # h_y <| a_x in H
    r = [F(0)]*nY
    for (xp, yp), c in T[(yi, xi)].items():
        if xp == eXi: r[yp] += c
    return r
# NOTE: notation of the source: h |> a in A is written h  ⊲ a; h <| a in H is h ⊳ a.
# Verify T(h(x)a) = sum (h1 ⊲ a1) (x) (h2 ⊳ a2)   [the defining relation (7) for (1#h)(a#1)]
def DX(xi):
    x = X[xi]; return [(X.index(a), X.index(pmul(pinv(a), x))) for a in X]
def DY(yi):
    y = Y[yi]; return [(Y.index(a), Y.index(pmul(pinv(a), y))) for a in Y]
for yi in range(nY):
    for xi in range(nX):
        R = {}
        for (y1, y2) in DY(yi):
            for (x1, x2) in DX(xi):
                la = lact(y1, x1); ra = ract(y2, x2)
                for p, c in enumerate(la):
                    if c:
                        for q, d in enumerate(ra):
                            if d: add(R, (p, q), c*d)
        assert R == T[(yi, xi)], "relation (7) fails"
# module axioms, unit axioms (3), coalgebra-map axioms (1),(2), compatibilities (4),(5),(6)
def Avec_mul(u, v): return [u[i]*v[i] for i in range(nX)]   # k^X pointwise
def Hvec_mul(u, v): return [u[i]*v[i] for i in range(nY)]
def lactv(hv, av):
    r = [F(0)]*nX
    for yi, c in enumerate(hv):
        if c:
            for xi, d in enumerate(av):
                if d:
                    la = lact(yi, xi)
                    for p in range(nX): r[p] += c*d*la[p]
    return r
def ractv(hv, av):
    r = [F(0)]*nY
    for yi, c in enumerate(hv):
        if c:
            for xi, d in enumerate(av):
                if d:
                    ra = ract(yi, xi)
                    for p in range(nY): r[p] += c*d*ra[p]
    return r
bA = lambda i: [F(1) if k == i else F(0) for k in range(nX)]
bH = lambda i: [F(1) if k == i else F(0) for k in range(nY)]
oneA = [F(1)]*nX; oneH = [F(1)]*nY
epsA = lambda v: v[eXi]; epsH = lambda v: v[eYi]
ok = True
for yi in range(nY):
    for zi in range(nY):
        for xi in range(nX):
            # left module: (h g) ⊲ a = h ⊲ (g ⊲ a)
            ok &= lactv(Hvec_mul(bH(yi), bH(zi)), bA(xi)) == lactv(bH(yi), lact(zi, xi))
    for xi in range(nX):
        ok &= lact(yi, xi) == lactv(bH(yi), bA(xi))
        ok &= epsA(lact(yi, xi)) == epsH(bH(yi))*epsA(bA(xi))   # (2) counit
        ok &= epsH(ract(yi, xi)) == epsH(bH(yi))*epsA(bA(xi))   # (1) counit
        for wi in range(nX):
            # right module: h ⊳ (a b) = (h ⊳ a) ⊳ b
            ok &= ractv(bH(yi), Avec_mul(bA(xi), bA(wi))) == ractv(ract(yi, xi), bA(wi))
    ok &= lactv(bH(yi), oneA) == [epsH(bH(yi))*c for c in oneA]   # (3)
for xi in range(nX):
    ok &= ractv(oneH, bA(xi)) == [epsA(bA(xi))*c for c in oneH]   # (3)
for v in [oneH]:
    for xi in range(nX): ok &= lactv(oneH, bA(xi)) == bA(xi)
for xi in range(nX): ok &= ractv(bH(eYi) if False else oneH, oneA) == oneH
# coalgebra maps (1),(2): Delta(h ⊲ a) = h1⊲a1 (x) h2⊲a2 ; Delta(h ⊳ a) similarly
def DeltaA(v):
    R = {}
    for xi, c in enumerate(v):
        if c:
            for k in DX(xi): add(R, k, c)
    return R
def DeltaH(v):
    R = {}
    for yi, c in enumerate(v):
        if c:
            for k in DY(yi): add(R, k, c)
    return R
for yi in range(nY):
    for xi in range(nX):
        R1 = {}; R2 = {}; R6l = {}; R6r = {}
        for (y1, y2) in DY(yi):
            for (x1, x2) in DX(xi):
                la1, la2 = lact(y1, x1), lact(y2, x2)
                ra1, ra2 = ract(y1, x1), ract(y2, x2)
                for p in range(nX):
                    for q in range(nX):
                        if la1[p]*la2[q]: add(R1, (p, q), la1[p]*la2[q])
                for p in range(nY):
                    for q in range(nY):
                        if ra1[p]*ra2[q]: add(R2, (p, q), ra1[p]*ra2[q])
                # (6): g1 ⊳ a1 (x) g2 ⊲ a2 = g2 ⊳ a2 (x) g1 ⊲ a1
                for p in range(nY):
                    for q in range(nX):
                        if ra1[p]*la2[q]: add(R6l, (p, q), ra1[p]*la2[q])
                        if ra2[p]*la1[q]: add(R6r, (p, q), ra2[p]*la1[q])
        ok &= R1 == DeltaA(lact(yi, xi))
        ok &= R2 == DeltaH(ract(yi, xi))
        ok &= R6l == R6r
# (4) g ⊲ (ab) = (g1 ⊲ a1) ((g2 ⊳ a2) ⊲ b) ; (5) (gh) ⊳ a = (g ⊳ (h1 ⊲ a1)) (h2 ⊳ a2)
for yi in range(nY):
    for xi in range(nX):
        for wi in range(nX):
            lhs = lact(yi, X.index(X[xi])) if False else lactv(bH(yi), Avec_mul(bA(xi), bA(wi)))
            rhs = [F(0)]*nX
            for (y1, y2) in DY(yi):
                for (x1, x2) in DX(xi):
                    rhs = [r + c for r, c in zip(rhs, Avec_mul(lact(y1, x1), lactv(ract(y2, x2), bA(wi))))]
            ok &= lhs == rhs
        for zi in range(nY):
            lhs = ractv(Hvec_mul(bH(yi), bH(zi)), bA(xi))
            rhs = [F(0)]*nY
            for (z1, z2) in DY(zi):
                for (x1, x2) in DX(xi):
                    rhs = [r + c for r, c in zip(rhs, Hvec_mul(ractv(bH(yi), lact(z1, x1)), ract(z2, x2)))]
            ok &= lhs == rhs
print("matched pair axioms (1)-(6), module axioms, relation (7):", "OK" if ok else "FAIL")
triv_l = all(lact(yi, xi) == [epsH(bH(yi))*c for c in bA(xi)] for yi in range(nY) for xi in range(nX))
triv_r = all(ract(yi, xi) == [epsA(bA(xi))*c for c in bH(yi)] for yi in range(nY) for xi in range(nX))
print("left action ⊲ trivial:", triv_l, "; right action ⊳ trivial:", triv_r)

# ---------- commutator ideal, E_ab, derived coinvariants ----------
gens = []
for i in range(n):
    for j in range(i+1, n):
        c = [a - b for a, b in zip(prod[i][j], prod[j][i])]
        if any(c): gens.append(c)
RC, pC = rref(gens)
while True:
    new = []
    for v in RC:
        for i in range(n):
            new.append(mulb(E[i], v)); new.append(mulb(v, E[i]))
    R2_, p2_ = rref(RC + new)
    if len(R2_) == len(RC): break
    RC, pC = R2_, p2_
dimC = len(RC)
print("commutator ideal dim", dimC, "; dim E_ab =", n - dimC)
# coinvariants: x with (id (x) q) Delta(x) = x (x) 1  mod E (x) C
# q = projection killing span(RC); pick complement coordinates: non-pivot columns
nonpiv = [k for k in range(n) if k not in pC]
def reduce(v):
    r = v[:]
    for pc, pr in zip(pC, RC):
        if r[pc]:
            f = r[pc]; r = [a - f*b for a, b in zip(r, pr)]
    return [r[k] for k in nonpiv]
redb = [reduce(E[i]) for i in range(n)]
red1 = reduce(one)
# unknown x = sum x_z e_z ; condition: sum_z x_z [ sum_{ab=z} e_a (x) red(e_b) - e_z (x) red(1) ] = 0
m_ = len(nonpiv)
rows = []
for a in range(n):
    for k in range(m_):
        row = [F(0)]*n
        for zi, z in enumerate(G):
            b = idx[gm(gi(G[a]), z)]
            row[zi] += redb[b][k]
        row[a] -= red1[k]
        rows.append(row)
Rk, pk = rref(rows)
free = [k for k in range(n) if k not in pk]
D = []
for f_ in free:
    v = [F(0)]*n; v[f_] = F(1)
    for pc, pr in zip(pk, Rk): v[pc] = -pr[f_]
    D.append(v)
print("dim derived coinvariants D = E^{co E_ab}:", len(D))
Dcomm = all(mulb(u, v) == mulb(v, u) for u in D for v in D)
print("D commutative:", Dcomm)
# is D a subalgebra (sanity) and is it a subcoalgebra (Hopf subalgebra)?
RD, pD = rref(D)
print("D closed under product:", all(inspan(mulb(u, v), RD, pD) for u in D for v in D))

# ---------- explicit description of D and an explicit noncommuting pair ----------
Lsub = [g for g in G if all(gm(g, h) == gm(h, g) for h in [s, t]) and False] or None
# grouplikes of E* commuting with J: s, t generate L = <s> x <t>; D should be k^{G/L}
Lgrp = [e, s, t, gm(s, t)]
cosets = []
seen = set()
for g in G:
    if g in seen: continue
    c = frozenset(gm(g, l) for l in Lgrp); seen |= c; cosets.append(c)
chi = [[F(1) if G[i] in c else F(0) for i in range(n)] for c in cosets]
Rchi, pchi = rref(chi)
same = len(Rchi) == len(D) and all(inspan(v, Rchi, pchi) for v in D)
print("D = span of indicator functions of left cosets gL, L=<s>x<t>:", same, "(", len(cosets), "cosets )")
def name(g):
    return "(" + "".join(map(str, g[0])) + "," + "".join(map(str, g[1])) + ")"
found = None
for i in range(len(cosets)):
    for j in range(i+1, len(cosets)):
        u, v = mulb(chi[i], chi[j]), mulb(chi[j], chi[i])
        if u != v: found = (i, j, u, v); break
    if found: break
if found:
    i, j, u, v = found
    rep = lambda c: sorted(name(g) for g in c)
    print("noncommuting pair: chi_P chi_Q != chi_Q chi_P with")
    print("  P =", rep(cosets[i])); print("  Q =", rep(cosets[j]))
    diff = {name(G[k]): str(u[k]-v[k]) for k in range(n) if u[k] != v[k]}
    print("  [chi_P, chi_Q] has", len(diff), "nonzero coefficients, e.g.", dict(list(diff.items())[:4]))
    print("  coefficient denominators:", sorted({(u[k]-v[k]).denominator for k in range(n) if u[k] != v[k]}),
          "numerators:", sorted({abs((u[k]-v[k]).numerator) for k in range(n) if u[k] != v[k]}))
# grouplikes of E* = algebra maps E -> k: check the 4 points of L are characters and E_ab = k^L
for l in Lgrp:
    li = idx[l]
    assert all(prod[a][b][li] == (1 if a == li and b == li else 0) for a in range(n) for b in range(n)), "evaluation at l not multiplicative"
print("evaluations at the 4 points of L are algebra maps E -> k (so E_ab = k^L, dim 4): OK")

# ---------- closed form of the matched pair (generalised double) ----------
# tau(a_x, h_y) = <a_x (x) h_y, J> ; claimed: h ⊲ a = tau(a1,h1) a2 tau(a3,h2), h ⊳ a = tau(a1,h1) h2 tau(a2,h3)
def tau(xi, yi):
    return sum((c for (u, v), c in J.items() if u == (X[xi], eY) and v == (eX, Y[yi])), F(0))
def D3X(xi):
    x = X[xi]; return [(X.index(a), X.index(b), X.index(pmul(pinv(pmul(a, b)), x))) for a in X for b in X]
def D3Y(yi):
    y = Y[yi]; return [(Y.index(a), Y.index(b), Y.index(pmul(pinv(pmul(a, b)), y))) for a in Y for b in Y]
okf = True
for yi in range(nY):
    for xi in range(nX):
        la = [F(0)]*nX; ra = [F(0)]*nY
        for (x1, x2, x3) in D3X(xi):
            for (y1, y2) in DY(yi):
                la[x2] += tau(x1, y1)*tau(x3, y2)
        for (x1, x2) in DX(xi):
            for (y1, y2, y3) in D3Y(yi):
                ra[y2] += tau(x1, y1)*tau(x2, y3)
        okf &= la == lact(yi, xi) and ra == ract(yi, xi)
print("closed form of ⊲, ⊳ via the skew pairing tau (generalised double):", "OK" if okf else "FAIL")
print("tau nonzero values:", {(''.join(map(str, X[i])), ''.join(map(str, Y[j]))): str(tau(i, j)) for i in range(nX) for j in range(nY) if tau(i, j)})
# hand formula on D: (f.g)(z) = f(z)g(z) - 1/2 (f(z)-f(sz)) (g(z)-g(tz)) for right-L-invariant f,g
okh = True
for u in chi:
    for v in chi:
        w = mulb(u, v)
        for zi, z in enumerate(G):
            fz, fsz = u[zi], u[idx[gm(s, z)]]; gz, gtz = v[zi], v[idx[gm(t, z)]]
            okh &= w[zi] == fz*gz - F(1, 2)*(fz - fsz)*(gz - gtz)
print("hand product formula on D:", "OK" if okh else "FAIL")
