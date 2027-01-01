"""Independent post-integration HS.33 verifier using only the standard library.

All interval endpoints are integers in units of 2**-320. No jet producer,
normal-form library or third-party arithmetic is imported. Input consists
of the enclosed return map and centre residual, not the twist computation.
"""
from fractions import Fraction
from itertools import product
from math import isqrt, prod
from pathlib import Path
import json
import sys

U = 1 << 320
R = range(4)


def demand(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


class Real:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        demand(type(lo) is int and type(hi) is int and lo <= hi, "interval endpoints")
        self.lo, self.hi = lo, hi

    def __neg__(self):
        return Real(-self.hi, -self.lo)

    def __add__(self, other):
        if isinstance(other, Complex):
            return NotImplemented
        z = real(other)
        return Real(self.lo + z.lo, self.hi + z.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        if isinstance(other, Complex):
            return NotImplemented
        z = real(other)
        vals = [a*b for a in (self.lo, self.hi) for b in (z.lo, z.hi)]
        return Real(min(vals)//U, -((-max(vals))//U))

    __rmul__ = __mul__

    def reciprocal(self):
        demand(self.hi < 0 or self.lo > 0, "division by an interval containing zero")
        return Real(U*U//self.hi, -((-U*U)//self.lo))

    def __truediv__(self, other):
        return self * real(other).reciprocal()

    def sqrt(self):
        demand(self.lo >= 0, "negative radicand")
        return Real(isqrt(U*self.lo), isqrt(U*self.hi)+1)

    def mag(self):
        return max(abs(self.lo), abs(self.hi))

    def contains_zero(self):
        return self.lo <= 0 <= self.hi

    def between(self, left, right):
        return Fraction(left)*U < self.lo and self.hi < Fraction(right)*U


def real(x):
    if isinstance(x, Real):
        return x
    if isinstance(x, (tuple, list)):
        a, b = [Fraction(t)*U for t in x]
        demand(a <= b, "unordered inputs")
    else:
        a = b = Fraction(x)*U
    return Real(a//1, -((-b)//1))


class Complex:
    __slots__ = ("x", "y")

    def __init__(self, x, y=0):
        self.x, self.y = real(x), real(y)

    def bar(self):
        return Complex(self.x, -self.y)

    def __add__(self, other):
        z = complex_box(other)
        return Complex(self.x+z.x, self.y+z.y)

    __radd__ = __add__

    def __neg__(self):
        return Complex(-self.x, -self.y)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        z = complex_box(other)
        return Complex(self.x*z.x-self.y*z.y, self.y*z.x+self.x*z.y)

    __rmul__ = __mul__

    def __truediv__(self, other):
        z = complex_box(other)
        return self * z.bar() * (z.x*z.x+z.y*z.y).reciprocal()


def complex_box(z):
    return z if isinstance(z, Complex) else Complex(z)


def atan_inverse(d, n=66):
    terms = [Fraction((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(n+1)]
    a = sum(terms)
    return real(sorted([a, a-terms[-1]]))


# The tangent addition formula gives pi/4 = 4 atan(1/5) - atan(1/239).
PI = 16*atan_inverse(5) - 4*atan_inverse(239)


def cosine(x):
    demand(x.between(0, 3), "cosine argument")
    s = t = real(1)
    for k in range(1, 25):
        t = -t*x*x / ((2*k-1)*(2*k))
        s += t
    # The next term is negative and successive magnitudes decrease.
    return Real((s-t*x*x/(49*50)).lo, s.hi)


def fixed_point(data, L):
    c = [real(t) for t in data["centre"]]
    domain = [real(t) for t in data["X"]]
    demand(all(x.lo < z.lo <= z.hi < x.hi for z, x in zip(c, domain, strict=True)),
           "centre not interior")
    pre = [[real(t) for t in row] for row in data["C"]]
    demand(all(x.lo == x.hi for row in pre for x in row), "preconditioner precision")
    f = [real(t) for t, in data["F"]]
    jac = [[L[i][j] - int(i == j) for j in R] for i in R]
    defect = [[int(i == j) - sum(pre[i][k]*jac[k][j] for k in R) for j in R] for i in R]
    maximum = max(sum(t.mag() for t in r) for r in defect)
    demand(maximum*10**28 < U, "contraction")
    z = [c[i] - sum(pre[i][j]*f[j] for j in R)
         + sum(defect[i][j]*(domain[j]-c[j]) for j in R) for i in R]
    rev = [z[0], z[0]-z[1], -z[2]-z[3], z[3]]
    for i, d in enumerate(domain):
        for a in (z[i], rev[i]):
            demand(d.lo < a.lo <= a.hi < d.hi, "contraction or reversor inclusion")
    print("Fixed point and reversor inclusion verified. Contraction norm below 10^-28.")


def spectrum(L):
    tr = sum(L[i][i] for i in R)
    t2 = sum(L[i][j]*L[j][i] for i in R for j in R)
    delta = (2*t2 - tr*tr + 8).sqrt()
    roots = [(tr+delta)/2, (tr-delta)/2]
    targets = [1993513, 407848903]
    bounds = [("1.999843111122", "1.999843111126"), ("-1.674017867458", "-1.674017867454")]
    for s, centre, pair in zip(roots, targets, bounds, strict=True):
        demand(s.between(*pair), "elliptic root")
        # cos(2 pi a) is decreasing on (0,1/2).
        lower = 2*cosine((centre+1)*2*PI/10**9)
        upper = 2*cosine((centre-1)*2*PI/10**9)
        demand(lower.hi < s.lo and s.hi < upper.lo, "angle enclosure")
    print("Both trace-root bounds verified. Rotation centres at scale 10^9:", targets,
          "with errors below 1.")
    return [Complex(s/2, (1-s*s/4).sqrt()) for s in roots]


def det3(A):
    return sum(A[0][j]*(A[1][(j+1)%3]*A[2][(j+2)%3] -
                        A[2][(j+1)%3]*A[1][(j+2)%3]) for j in range(3))


def form(v, w):
    return sum(v[i]*w[i+2] - w[i]*v[i+2] for i in range(2))


def normalized(L, lam):
    # Cofactor columns of the adjugate at an exact characteristic root.
    M = [[L[i][j] - (lam if i == j else 0) for j in R] for i in R]
    for row in R:
        v = [(-1)**(row+k)*det3([[M[i][j] for j in R if k != j]
                                for i in R if row != i]) for k in R]
        s = form(v, [a.bar() for a in v])
        if s.y.lo > 0:
            demand(s.x.contains_zero(), "skew form")
            return [a / s.y.sqrt() for a in v]
    raise ArithmeticError("Krein sign")


def twist(jet, L, roots):
    eig = roots + [x.bar() for x in roots]
    vectors = [normalized(L, x) for x in roots]
    vectors.extend([[t.bar() for t in v] for v in vectors])
    words = [a for a in product(R, repeat=4) if 2 <= sum(a) <= 3]
    polys = [{a: Complex(0) for a in words} for _ in R]
    zero = (0,)*4
    for b in words:
        expansion = {zero: Complex(1)}
        for i in R:
            for _ in range(b[i]):
                new = {}
                for power, coeff in expansion.items():
                    for r in R:
                        a = tuple(y + int(k == r) for k,y in enumerate(power))
                        new[a] = new.get(a, 0) + vectors[r][i]*coeff
                expansion = new
        for i in R:
            for a, coeff in expansion.items():
                polys[i][a] += jet[i][b]*coeff
    # Express both homogeneous parts in the eigenbasis. The other
    # eigenvectors pair to zero since the map is symplectic.
    coeffs = []
    for i in R:
        pair = vectors[(i+2)%4]
        scale = Complex(0, 1 if i < 2 else -1)
        coeffs.append({a: form([p[a] for p in polys], pair)/scale for a in words})
    h = {}
    quadratic = [a for a in words if sum(a)==2]
    for a in quadratic:
        val = prod(eig[i] for i in R for _ in range(a[i]))
        for i in R:
            h[i, a] = coeffs[i][a] / (val-eig[i])
    D = []
    for i in range(2):
        row = []
        for j in range(2):
            target = tuple((i,j,j+2).count(k) for k in R)
            g = coeffs[i][target]
            for a in quadratic:
                for r in R:
                    if not a[r]:
                        continue
                    b = tuple(target[k]-a[k]+int(k == r) for k in R)
                    if min(b) >= 0:
                        g += a[r]*coeffs[i][a]*h[r, b]
            entry = g / (eig[i]*Complex(0, 2*PI))
            demand(entry.y.contains_zero(), "twist reality")
            row.append(entry.x)
        D.append(row)
    demand((D[0][1] - D[1][0]).contains_zero(), "twist symmetry")
    det = D[0][0]*D[1][1] - D[1][0]*D[0][1]
    demand(det.between("-30053185.09558", "-30053185.09555"), "twist determinant")
    print("Independent dyadic arithmetic gives -30053185.09558 < det D < -30053185.09555.")


def main(path):
    data = json.loads(path.read_text())
    demand((data["row"], data["steps"], data["prec"], data["N"]) == (33,5917,288,42),
           "incorrect orbit or integration parameters")
    keys = {m for m in product(R, repeat=4) if 1 <= sum(m) <= 3}
    jet = [{tuple(map(int, key)): real(vals) for key,vals in r.items()} for r in data["jet"]]
    demand(len(jet) == 4 and all(set(r)==keys for r in jet), "jet support")
    L = [[r[tuple(int(i==j) for j in R)] for i in R] for r in jet]
    fixed_point(data, L)
    twist(jet, L, spectrum(L))
    print("PASS independent dyadic verification of the enclosed jet")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("jet33.json"))
