"""Finite exact checks for answer.md (local model S = A^2, rank 1, T-equivariant K-theory).
Run:  python3 -I verify.py > verify.log
All arithmetic is exact (sympy Rationals, or sympy symbols where marked SYMBOLIC)."""
import sys, random, itertools, time
import sympy as sp
sys.path.insert(0, '.')
from hilb_a2 import *
from sympy.polys.matrices import DomainMatrix
DM = lambda rows: DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(sp.QQ)

T0 = time.time()
random.seed(20261224)
NUMPTS = [(sp.Rational(2, 7), sp.Rational(5, 3)), (sp.Rational(-3, 11), sp.Rational(13, 4))]


def maxabs(M):
    return max([abs(v) for v in M.values()] + [0])


def iszero(M, symbolic=False):
    if symbolic:
        return all(sp.cancel(v) == 0 for v in M.values())
    return all(v == 0 for v in M.values())


print("== C1 tangent spaces (n<=6) ==")
ok1 = all(sum(Tan(l).values()) == 2 * n and all(v > 0 for v in Tan(l).values()) and (0, 0) not in Tan(l)
          for n in range(7) for l in partitions(n))
TSd = {(-1, 0): 1, (0, -1): 1}
qinv = {(-1, -1): 1}
ok2 = True; ok3 = True; cnt = 0
for n in range(7):
    for lam in partitions(n):
        for mu, a in addable(lam):
            A = cadd(Tan(lam), TSd, Vvir(lam, a))                       # Z_1 inside P(V) over (F,x)
            B = cadd(Tan(mu), TSd, cscale(cmul(U(mu), {(-a[0] - 1, -a[1] - 1): 1}), -1), cscale(ONE, -1))  # inside P(W'^v w) over (F',x)
            ok2 &= (A == B) and check_tangent(lam, a)
            for nu, b in addable(mu):
                T = TZ2(lam, a, b); cnt += 1
                ok3 &= all(v > 0 for v in T.values()) and (0, 0) not in T and sum(T.values()) == 2 * n + 3
print("T_lam honest of dim 2n:", ok1)
print("T Z_1: both descriptions (4.9)/(4.11) agree, honest, dim 2n+2:", ok2)
print("T^vir Z._2 honest of dim 2n+3 at all", cnt, "fixed flags:", ok3)

print("== C2 [e_d, f_d'] = (1-q1)(1-q2)(h+_{d+d'} - h-_{-d-d'})/(1-1/q) ==")


def ef_check(d, dp, n, t1, t2, symbolic=False):
    q = t1 * t2
    E = e_matrix(d, n, t1, t2); F = f_matrix(dp, n, t1, t2)
    L = lin((-1, compose(F, E)))
    if n > 0:
        L = lin((1, L), (1, compose(e_matrix(d, n - 1, t1, t2), f_matrix(dp, n - 1, t1, t2))))
    R = {}
    k = d + dp
    for lam in partitions(n):
        c = cmul(U(lam), cadd({(-1, -1): 1}, cscale(ONE, -1)))
        val = 0
        if k >= 0:
            val += series_coeffs(c, t1, t2, k, True)[k]
        if k <= 0:
            val -= series_coeffs(c, t1, t2, -k, False)[-k]
        R[(lam, lam)] = (1 - t1) * (1 - t2) * val / (1 - 1 / q)
    return iszero(lin((1, L), (-1, R)), symbolic)


res = all(ef_check(d, dp, n, *pt) for pt in NUMPTS for n in range(5) for d in range(-2, 3) for dp in range(-2, 3))
print("numeric (2 points), n<=4, |d|,|d'|<=2:", res)
s1, s2 = sp.symbols('q1 q2')
res = all(ef_check(d, dp, n, s1, s2, True) for n in range(3) for d in range(-1, 2) for dp in range(-1, 2))
print("SYMBOLIC q1,q2, n<=2, |d|,|d'|<=1:", res)

print("== C3 shuffle relations, kernel method ==")


def zeta_f(t1, t2):
    q = t1 * t2
    return lambda x: (1 - x * t1) * (1 - x * t2) / ((1 - x) * (1 - x * q))


def Sym(f, k, pt):
    return sum(f(*[pt[i] for i in p]) for p in itertools.permutations(range(k)))


def randpts(k, N):
    return [tuple(sp.Rational(random.randint(2, 199), random.randint(2, 199)) * (1 if random.random() < .5 else -1)
                  for _ in range(k)) for _ in range(N)]


def kernel_test(gens, k, nmax, t1, t2, label, Npts):
    pts = randpts(k, Npts)
    Mx = DM([[Sym(f, k, p) for (_, f, _) in gens] for p in pts])
    kerM = Mx.nullspace()
    ker = [[kerM[i, j].element for j in range(kerM.shape[1])] for i in range(kerM.shape[0])]
    ker = [[sp.Rational(int(x.numerator), int(x.denominator)) for x in v] for v in ker]
    rank = Mx.rank()
    cache = {}
    bad = 0
    for v in ker:
        for n in range(nmax + 1):
            tot = {}
            for c, (g, _, opf) in zip(v, gens):
                if c != 0:
                    if (g, n) not in cache:
                        cache[(g, n)] = opf(n)
                    tot = lin((1, tot), (c, cache[(g, n)]))
            bad += (not iszero(tot))
    print(f"{label}: {len(gens)} generators, rank {rank} (sampled at {Npts} points), kernel dim {len(ker)}, "
          f"relations failing on K(Hilb^n), n<={nmax}: {bad}")
    return ker, cache


for (t1, t2) in NUMPTS[:1]:
    q = t1 * t2
    z = zeta_f(t1, t2)
    R = range(-1, 3)
    # degree 2: E_(d1,d2) (flag correspondence Z._2) and products E_a*E_b
    gens = []
    for d1, d2 in itertools.product(R, R):
        gens.append((('E2', d1, d2), (lambda a, b, d1=d1, d2=d2: a ** d1 * b ** d2 / (1 - b * q / a) * z(a / b)),
                     (lambda n, d1=d1, d2=d2: e2_matrix(d1, d2, n, t1, t2))))
    for i, j in itertools.product(R, R):
        gens.append((('EE', i, j), (lambda a, b, i=i, j=j: a ** i * b ** j * z(a / b)),
                     (lambda n, i=i, j=j: compose(e_matrix(i, n + 1, t1, t2), e_matrix(j, n, t1, t2)))))
    kernel_test(gens, 2, 3, t1, t2, "deg 2, e-side (E_(d1,d2), E_i*E_j), d in [-1,2]", 60)
    # rank check: is every E_(d1,d2) in the F-span of the products (within the sample)?
    pts = randpts(2, 60)
    Mpp = DM([[Sym(f, 2, p) for (g, f, _) in gens if g[0] == 'EE'] for p in pts])
    Mall = DM([[Sym(f, 2, p) for (g, f, _) in gens] for p in pts])
    print("   rank(products only) =", Mpp.rank(), " rank(all) =", Mall.rank())
    # f-side, degree 2 products: S^op, F_i*F_j <-> f_i o f_j with the opposite product
    gensf = []
    for i, j in itertools.product(R, R):
        gensf.append((('FF', i, j), (lambda a, b, i=i, j=j: a ** i * b ** j * z(b / a)),
                      (lambda n, i=i, j=j: compose(f_matrix(i, n, t1, t2), f_matrix(j, n + 1, t1, t2)))))
    kernel_test(gensf, 2, 3, t1, t2, "deg 2, f-side (F_i*F_j), d in [-1,2]", 40)
    # degree 3: products E_a*E_b*E_c (contains the cubic relations)
    R3 = range(-1, 2)
    gens3 = []
    for a, b, c in itertools.product(R3, R3, R3):
        gens3.append((('EEE', a, b, c),
                      (lambda x, y, w, a=a, b=b, c=c: x ** a * y ** b * w ** c * z(x / y) * z(x / w) * z(y / w)),
                      (lambda n, a=a, b=b, c=c: compose(e_matrix(a, n + 2, t1, t2),
                                                        compose(e_matrix(b, n + 1, t1, t2), e_matrix(c, n, t1, t2))))))
    kernel_test(gens3, 3, 2, t1, t2, "deg 3, e-side (E_a*E_b*E_c), a,b,c in [-1,1]", 60)
    R4 = range(-1, 3)
    gens4 = [g for g in []]
    for a, b, c in itertools.product(R4, R4, R4):
        gens4.append((('EEE', a, b, c),
                      (lambda x, y, w, a=a, b=b, c=c: x ** a * y ** b * w ** c * z(x / y) * z(x / w) * z(y / w)),
                      (lambda n, a=a, b=b, c=c: compose(e_matrix(a, n + 2, t1, t2),
                                                        compose(e_matrix(b, n + 1, t1, t2), e_matrix(c, n, t1, t2))))))
    kernel_test(gens4, 3, 2, t1, t2, "deg 3, e-side (E_a*E_b*E_c), a,b,c in [-1,2]", 120)

print("== C4 the displayed identity on p.6 of the source ==")
z1, z2 = sp.symbols('z1 z2'); q = s1 * s2
zs = zeta_f(s1, s2)
S2 = lambda f: f(z1, z2) + f(z2, z1)
E2s = lambda d1, d2: S2(lambda a, b: a ** d1 * b ** d2 / (1 - b * q / a) * zs(a / b))
EEs = lambda i, j: S2(lambda a, b: a ** i * b ** j * zs(a / b))
lhs = EEs(0, 1) - EEs(1, 0)
print("E(0)*E(1)-E(1)*E(0) - (1-q1)(1-q2)E_(0,1) == 0 :", sp.cancel(lhs - (1 - s1) * (1 - s2) * E2s(0, 1)) == 0)
print("E(0)*E(1)-E(1)*E(0) - (1-q1)(1-q2)E_(1,0) == 0 :", sp.cancel(lhs - (1 - s1) * (1 - s2) * E2s(1, 0)) == 0)
for n in range(3):
    C = compose(e_matrix(0, n + 1, s1, s2), e_matrix(1, n, s1, s2))
    C = lin((1, C), (-1, compose(e_matrix(1, n + 1, s1, s2), e_matrix(0, n, s1, s2))))
    good = lin((1, C), (-(1 - s1) * (1 - s2), e2_matrix(0, 1, n, s1, s2)))
    badm = lin((1, C), (-(1 - s1) * (1 - s2), e2_matrix(1, 0, n, s1, s2)))
    ex = sp.factor(badm[((2,), ())]) if n == 0 else None
    print(f"SYMBOLIC n={n}: [e0,e1]-D e_(0,1) == 0: {iszero(good, True)};  [e0,e1]-D e_(1,0) == 0: {iszero(badm, True)}"
          + (f"; coefficient <(2)|.|vac> of the latter = {ex}" if ex is not None else ""))

print("== C5 naive candidate: e_(d1,d2) from the plain derived fibre product Z_1 x_{M x S} Z_1 (no L_1 L_2^-1 w^-1 term) ==")
t1, t2 = NUMPTS[0]
def e2_naive(d1, d2, n):
    M = {}
    for lam in partitions(n):
        for mu, a in addable(lam):
            for nu, b in addable(mu):
                T = cadd(TZ2(lam, a, b), cscale({(b[0] - a[0] - 1, b[1] - a[1] - 1): 1}, -1))
                rest = cadd(T, cscale(Tan(lam), -1), cscale(TSd, -1))
                try:
                    c = mono(b, t1, t2) ** d1 * mono(a, t1, t2) ** d2 / Lam(rest, t1, t2)
                except ZeroDivisionError:
                    c = sp.nan
                M[(nu, lam)] = M.get((nu, lam), 0) + c
    return M
for n in range(3):
    C = lin((1, compose(e_matrix(0, n + 1, t1, t2), e_matrix(1, n, t1, t2))),
            (-1, compose(e_matrix(1, n + 1, t1, t2), e_matrix(0, n, t1, t2))))
    bad = lin((1, C), (-(1 - t1) * (1 - t2), e2_naive(0, 1, n)))
    print(f"n={n}: max |[e0,e1] - D e^naive_(0,1)| = {maxabs(bad)}")
print("elapsed %.1fs" % (time.time() - T0))
