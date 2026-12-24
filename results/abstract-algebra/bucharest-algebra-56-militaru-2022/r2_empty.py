# Replay: python3 -I r2_empty.py
# Exact check that the 7-dimensional 4-algebra N7 below has NO Bernstein operator
# (Definition 2.1 of arXiv:2203.13627), over Q and over GF(3), GF(5).
# Basis order: a, b, s1, s2, s3, c, w.  Products (commutative, unlisted = 0):
#   a*a=s1, a*b=s2, b*b=s3, a*s1=c, b*s3=c, s1*s3=-2w, s2*s2=w.
import itertools, sympy as sp

n = 7
A, B, S1, S2, S3, C, W = range(n)
T = {}
def setp(i, j, vec):
    T[(i, j)] = vec; T[(j, i)] = vec
def e(k, coef=1):
    v = [0]*n; v[k] = coef; return v
setp(A, A, e(S1)); setp(A, B, e(S2)); setp(B, B, e(S3))
setp(A, S1, e(C)); setp(B, S3, e(C))
setp(S1, S3, e(W, -2)); setp(S2, S2, e(W))

def mul(x, y):
    r = [0]*n
    for (i, j), v in T.items():
        co = x[i]*y[j]
        if co != 0:
            for k in range(n):
                if v[k]: r[k] += co*v[k]
    return [sp.expand(t) for t in r]

X = sp.symbols('x0:7')
# 1) N7 is a 4-algebra: (x^2)^2 = 0 identically
x2 = mul(list(X), list(X))
assert all(sp.expand(t) == 0 for t in mul(x2, x2)), "not a 4-algebra"
print("N7 commutative, (x^2)^2 = 0 identically: OK")

O = sp.Matrix(n, n, lambda i, j: sp.Symbol(f'o{i}{j}'))
ov = list(O)
def app(M, x): return [sp.expand(sum(M[i, j]*x[j] for j in range(n))) for i in range(n)]
basis = [e(k) for k in range(n)]

# linear conditions  x^2 . Omega(x) = 0  (linear in the entries of Omega)
def lin_rows_poly():
    rows = []
    for comp in mul(x2, app(O, list(X))):
        for cf in sp.Poly(comp, *X).coeffs():
            rows.append([sp.Poly(cf, *ov).coeff_monomial(v) for v in ov])
    return rows
def lin_rows_points(p):
    # pointwise over GF(p): component r of x^2.Omega(x) = sum_{i,j} O_ij x_j (x^2 . e_i)_r
    rows = set()
    for pt in itertools.product(range(p), repeat=n):
        sq = [int(t) % p for t in mul(list(pt), list(pt))]
        prods = [[int(t) % p for t in mul(sq, basis[i])] for i in range(n)]
        for r in range(n):
            row = tuple((prods[i][r]*pt[j]) % p for i in range(n) for j in range(n))
            if any(row): rows.add(row)
    return [list(r) for r in rows]

def quad_eqs(Om):
    eqs = []
    for i in range(n):
        for j in range(i, n):
            lhs = [p + q for p, q in zip(mul(app(Om, basis[i]), app(Om, basis[j])), app(Om, mul(basis[i], basis[j])))]
            eqs += [sp.expand(l - r) for l, r in zip(lhs, mul(basis[i], basis[j]))]
    eqs += [sp.expand(t) for t in (Om*Om - Om)]
    return [q for q in eqs if q != 0]

def run(p, pointwise=True):
    rows = lin_rows_poly() if (p is None or not pointwise) else lin_rows_points(p)
    if p is not None: rows = [[int(t) % p for t in r] for r in rows]
    M = sp.Matrix(rows)
    if p is not None: M = M.applyfunc(lambda t: t % p)
    sol = sp.linsolve((M, sp.zeros(M.rows, 1)), ov) if p is None else None
    if p is None:
        (vec,) = list(sol)
        sub = dict(zip(ov, vec))
        free = sorted(set().union(*[sp.sympify(t).free_symbols for t in vec]), key=str)
        Om = O.subs(sub)
        G = sp.groebner(quad_eqs(Om), *free, order='grevlex')
    else:
        # nullspace mod p by Gaussian elimination
        A = [list(r) for r in rows]; m = len(ov); piv = []; r0 = 0
        for col in range(m):
            pr = next((r for r in range(r0, len(A)) if A[r][col] % p), None)
            if pr is None: continue
            A[r0], A[pr] = A[pr], A[r0]
            iv = pow(A[r0][col], -1, p); A[r0] = [(t*iv) % p for t in A[r0]]
            for r in range(len(A)):
                if r != r0 and A[r][col] % p:
                    f = A[r][col]; A[r] = [(x - f*y) % p for x, y in zip(A[r], A[r0])]
            piv.append(col); r0 += 1
        freecols = [c for c in range(m) if c not in piv]
        sub = {}
        for k, col in enumerate(piv):
            sub[ov[col]] = sum((-A[k][fc]) % p * ov[fc] for fc in freecols)
        Om = O.subs(sub)
        free = [ov[c] for c in freecols]
        G = sp.groebner(quad_eqs(Om), *free, order='grevlex', modulus=p)
    return len(free), list(G.exprs)

for p, pw in [(None, False), (3, True), (3, False), (5, False), (7, False), (11, False)]:
    nf, G = run(p, pw)
    lab = "Q (coefficientwise)" if p is None else (f"GF({p}) pointwise" if pw else f"char {p}, coefficientwise (any infinite field of char {p})")
    print("field", lab, ": free entries after linear conditions =", nf,
          "| reduced Groebner basis of remaining BO equations =", G if len(G) < 4 else G[:3])
