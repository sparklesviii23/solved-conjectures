# Replay: python3 -I r2_classes.py
# Exact checks for the two infinite families of Bernstein operators in answer.md.
#  (A) N4 on k^4, basis e1,e2,e3,w:  e1*e2 = w, e3*e3 = w.   Omega_c, invariant disc = c mod squares.
#  (B) N5 on k^5, basis e1,e2,e3,z1,z2: e1*e2 = e2*e2 = z1, e1*e3 = e3*e3 = z2
#      (x*y = p1(x,y) z1 + p2(x,y) z2, p1 = 2x1x2 + x2^2, p2 = 2x1x3 + x3^2).
#      Omega_a (b = 0), invariant triple [t1:t2:t3] = [-a^2 : -(1+a)^2 : 0] up to scale and permutation.
# Also: random exact equivalences Omega' = f Omega f^-1 - 2 L_v0 (Definition 2.10) preserve the invariants.
import random, sympy as sp
random.seed(1)

def algebra(n, prod):  # prod(x, y) -> list, bilinear symmetric
    return prod

def check_4alg(n, mul):
    X = sp.symbols(f'x0:{n}')
    x2 = mul(list(X), list(X))
    return all(sp.expand(t) == 0 for t in mul(x2, x2))

def is_BO(n, mul, O):
    X = sp.symbols(f'x0:{n}'); Y = sp.symbols(f'y0:{n}')
    x, y = sp.Matrix(X), sp.Matrix(Y)
    ok_idem = sp.simplify(O*O - O) == sp.zeros(n, n)
    x2 = mul(list(X), list(X))
    ok1 = all(sp.expand(t) == 0 for t in mul(x2, list(O*x)))
    lhs = [p + q for p, q in zip(mul(list(O*x), list(O*y)), list(O*sp.Matrix(mul(list(X), list(Y)))))]
    ok2 = all(sp.expand(l - r) == 0 for l, r in zip(lhs, mul(list(X), list(Y))))
    return ok_idem and ok1 and ok2

# ---------- (A) ----------
def mulA(x, y):
    return [0, 0, 0, sp.expand(x[0]*y[1] + x[1]*y[0] + x[2]*y[2])]
c = sp.Symbol('c')
OA = sp.Matrix([[1, -c/2, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]])
print("(A) N4 is a 4-algebra:", check_4alg(4, mulA), "| Omega_c in BO for all c:", is_BO(4, mulA, OA))
Gq = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])  # Gram of q(x)=beta(x,x)/w on N/N^2

def invA(O):
    P = O[:3, :3]
    K = P.nullspace()
    Kb = sp.Matrix.hstack(*K)
    return sp.factor((Kb.T*Gq*Kb).det()) if Kb.shape[1] == 2 else None
print("(A) invariant disc(q|ker P) of Omega_c =", invA(OA))

def sqfree_class(r):
    r = sp.Rational(r); s = sp.sign(r); num, den = abs(r.p), r.q
    v = num*den
    f = sp.factorint(v); return s*sp.prod([p for p, e in f.items() if e % 2])

def random_sim3():
    # random similitude g of q = 2x1x2 + x3^2 : products of reflections and scalings, exact rationals
    g = sp.eye(3)
    for _ in range(3):
        v = sp.Matrix([random.randint(-3, 3) for _ in range(3)])
        qv = (v.T*Gq*v)[0]
        if qv == 0: continue
        R = sp.eye(3) - 2*v*(v.T*Gq)/qv
        g = R*g
    lam = random.choice([1, 2, 3, -1])
    return lam*g, lam**2   # g^T Gq g = h Gq with h = lam^2
def autA():
    g, h = random_sim3()
    assert sp.simplify(g.T*Gq*g - h*Gq) == sp.zeros(3, 3)
    s = sp.Matrix([[random.randint(-2, 2) for _ in range(3)]])
    f = sp.zeros(4, 4); f[:3, :3] = g; f[3, :3] = s; f[3, 3] = h
    return f
def Lmat(n, mul, v):
    cols = [mul([int(i == j) for i in range(n)], list(v)) for j in range(n)]
    return sp.Matrix.hstack(*[sp.Matrix(col) for col in cols])
def equiv_step(n, mul, O, f):
    O1 = f*O*f.inv()
    # v0 must satisfy O1(v0) = v0 + v0^2 (so that Omega'(v0) = v0 - v0^2): v0 = u - u^2, u in Im O1
    u = O1*sp.Matrix([random.randint(-3, 3) for _ in range(n)])
    v0 = u - sp.Matrix(mul(list(u), list(u)))
    assert sp.simplify(O1*v0 - v0 - sp.Matrix(mul(list(v0), list(v0)))) == sp.zeros(n, 1)
    O2 = O1 - 2*Lmat(n, mul, v0)
    assert sp.simplify(O2*v0 - v0 + sp.Matrix(mul(list(v0), list(v0)))) == sp.zeros(n, 1)
    return O2
okA = True
for cv in [1, 2, 3, -1, 5, 6]:
    O = OA.subs(c, cv)
    for _ in range(3):
        O2 = equiv_step(4, mulA, O, autA())
        okA &= is_BO(4, mulA, O2) and sqfree_class(invA(O2)) == sqfree_class(cv)
print("(A) random equivalences keep BO and disc mod squares:", okA)

# ---------- (B) ----------
Q1 = sp.Matrix([[0, 1, 0], [1, 1, 0], [0, 0, 0]]); Q2 = sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 1]])
def mulB(x, y):
    xv, yv = sp.Matrix(x[:3]), sp.Matrix(y[:3])
    return [0, 0, 0, sp.expand((xv.T*Q1*yv)[0]), sp.expand((xv.T*Q2*yv)[0])]
a, b = sp.symbols('a b')
# Omega: P(e1)=e1, P(e2+a e1)=0, P(e3+b e1)=0 ; identity on W
P = sp.Matrix([[1, -a, -b], [0, 0, 0], [0, 0, 0]])
OB = sp.zeros(5, 5); OB[:3, :3] = P; OB[3, 3] = 1; OB[4, 4] = 1
print("(B) N5 is a 4-algebra:", check_4alg(5, mulB), "| Omega_{a,b} in BO for all a,b:", is_BO(5, mulB, OB))
lam, mu = sp.symbols('lam mu')
print("(B) D_N(lam,mu) = det(lam Q1 + mu Q2) =", sp.factor((lam*Q1 + mu*Q2).det()))
def DOm(O):
    K = sp.Matrix.hstack(*O[:3, :3].nullspace())
    return sp.expand((K.T*(lam*Q1 + mu*Q2)*K).det())
D = DOm(OB)
tr = [sp.factor(D.subs({lam: 1, mu: 0})), sp.factor(D.subs({lam: 0, mu: 1})), sp.factor(D.subs({lam: 1, mu: -1}))]
print("(B) D_Omega =", sp.factor(D), "| triple at roots (1:0),(0:1),(1:-1) =", tr)
def triple_class(t):
    # canonical form of [t1:t2:t3] up to permutation and common scalar: sorted tuple of ratios over nonzero pivot
    best = None
    import itertools
    for perm in itertools.permutations(t):
        piv = next((p for p in perm if p != 0), None)
        key = tuple(sp.nsimplify(p/piv) for p in perm)
        key = tuple(sorted(key, key=lambda r: (sp.Rational(r).p, sp.Rational(r).q)))
        best = key if best is None or str(key) < str(best) else best
    return best
def autB():
    # automorphisms from the S3 symmetry permuting y1,y2 (q1<->q2) composed with y-scalings preserving the pencil
    s = random.choice([1, 2, -3])
    g = s*sp.eye(3)
    if random.random() < 0.5:
        g = g*sp.Matrix([[1, 0, 0], [0, 0, 1], [0, 1, 0]])  # e2 <-> e3 (z1 <-> z2)
    if random.random() < 0.5:
        g = g*sp.Matrix([[1, 0, 0], [-2, -1, 0], [0, 0, 1]])  # e1 -> e1-2e2, e2 -> -e2 (fixes p1, p2)
    # find h with beta(gx,gy) = h beta(x,y): q1,q2 transform within the pencil
    H = sp.Matrix(2, 2, sp.symbols('h0:4'))
    eqs = list(g.T*Q1*g - (H[0, 0]*Q1 + H[1, 0]*Q2)) + list(g.T*Q2*g - (H[0, 1]*Q1 + H[1, 1]*Q2))
    sol = sp.solve(eqs, list(H), dict=True)[0]
    H = H.subs(sol)
    f = sp.zeros(5, 5); f[:3, :3] = g; f[3:, 3:] = H; f[3:, :3] = sp.Matrix(2, 3, lambda i, j: random.randint(-2, 2))
    X = sp.symbols('x0:5'); Y = sp.symbols('y0:5')
    fx, fy = f*sp.Matrix(X), f*sp.Matrix(Y)
    assert all(sp.expand(p - q) == 0 for p, q in zip(f*sp.Matrix(mulB(list(X), list(Y))), mulB(list(fx), list(fy))))
    return f
def trip(O):
    Dd = DOm(O)
    return [Dd.subs({lam: 1, mu: 0}), Dd.subs({lam: 0, mu: 1}), Dd.subs({lam: 1, mu: -1})]
okB = True
for av in [1, 2, 3, sp.Rational(1, 2), 5]:
    O = OB.subs({a: av, b: 0})
    k0 = triple_class(trip(O))
    for _ in range(3):
        O2 = equiv_step(5, mulB, O, autB())
        okB &= is_BO(5, mulB, O2) and triple_class(trip(O2)) == k0
print("(B) random equivalences keep BO and the triple class:", okB)
vals = {av: triple_class(trip(OB.subs({a: av, b: 0}))) for av in [1, 2, 3, 4, sp.Rational(1, 2), sp.Rational(1, 3), -2, 7]}
print("(B) triple classes for a in {1,2,3,4,1/2,1/3,-2,7}:", len(set(vals.values())), "distinct")
