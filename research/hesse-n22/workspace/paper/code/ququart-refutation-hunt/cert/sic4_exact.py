"""Rational interval SIC4 calibration with exact basis and matrix checks."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement, product

from exact_candidate import (
    Gaussian, I, ZERO, add, adjoint, cayley, matrix, multiply, positive, scale, trace,
)
from tetra_landmarks import Interval


def weyl():
    return [matrix([[Gaussian.read([[1, 0], [0, 1], [-1, 0], [0, -1]][z*j % 4])
                     if i == (j+x) % 4 else Gaussian()
                    for j in range(4)] for i in range(4)])
            for x in range(4) for z in range(4)]


def translate(pat, a):
    x, z = divmod(a, 4)
    return tuple(sorted(((label//4+x) % 4)*4+(label%4+z) % 4 for label in pat))


def pattern_classes():
    return {min(translate(p, a) for a in range(16)) for p in combinations_with_replacement(range(16), 4)}


def cmul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def conjugate(a):
    return a[0], -a[1]


def fiducial_projector():
    sqrt2 = Interval(2).sqrt()
    phi = (1+Interval(5).sqrt())/2
    phi32 = phi*phi.sqrt()
    z = (sqrt2/2, sqrt2/2)
    z1mz = cmul(z, (1-z[0], -z[1]))
    f = [(sqrt2, Interval(0)),
         cmul(z1mz, plus((phi32, Interval(0)), conjugate(z))),
         (Interval(0), 2-sqrt2),
         cmul(z1mz, (phi32-z[0], z[1]))]
    norm = sum(cmul(z, conjugate(z))[0] for z in f)
    assert norm.lo > 0
    return [[tuple(x/norm for x in cmul(z, conjugate(w))) for w in f] for z in f]


def verify_equiangularity(D):
    # Coordinates in Q(i,a,b) for a=sqrt(2), b=phi^(3/2).
    # Reduce a²=2, b⁴=4b²+1. The norm checks are polynomial identities.
    zero = (ZERO,)*8

    def combine(*xs):
        return tuple(sum(col) for col in zip(*xs))

    def scaled(x, scalar):
        return tuple(value*scalar for value in x)

    def monomial(coefficient, a=0, b=0):
        result = list(zero)
        result[4*a+b] = Gaussian.read(coefficient)
        return tuple(result)

    def mult(x, y):
        accum = [[ZERO]*7 for _ in range(2)]
        for (a,b), (c,d) in product(product(range(2),range(4)), repeat=2):
            exponent = a+c
            accum[exponent%2][b+d] += x[4*a+b]*y[4*c+d]*2**(exponent//2)
        for row in accum:
            for j in (6,5,4):
                row[j-2] += 4*row[j]
                row[j-4] += row[j]
        return tuple(value for row in accum for value in row[:4])

    def conj(x):
        return tuple(value.conjugate() for value in x)

    a2 = monomial(2,a=1)
    plus_z = monomial([1,1],a=1)
    c = combine(monomial([1,1],a=1,b=1),monomial([0,-2],b=1))
    e = combine(monomial(2),scaled(plus_z,-1))
    f = (a2,combine(c,e),combine(monomial([0,4]),monomial([0,-2],a=1)),combine(c,scaled(e,-1)))
    norm = combine(*(mult(conj(value),value) for value in f))
    norm2 = mult(norm,norm)
    assert norm != zero
    for U in D[1:]:
        overlap = combine(*(scaled(mult(conj(f[i]),f[j]),U[i][j])
                            for i in range(4) for j in range(4)))
        assert scaled(mult(overlap,conj(overlap)),5) == norm2



def verify(data):
    D = weyl()
    verify_equiangularity(D)
    P = fiducial_projector()
    Y = matrix(data["witness"])
    assert Y == adjoint(Y)
    W = [multiply(multiply(U, Y), adjoint(U)) for U in D]
    cap = Q(data["cap"])
    classes = pattern_classes()
    assert len(classes) == 252
    for record in data["majorants"]:
        pat = tuple(record["labels"])
        assert pat in classes
        classes.remove(pat)
        A = matrix(record["matrix"])
        shifts = list(map(Q, record["shifts"]))
        labels = sorted(set(pat))
        assert len(shifts) == len(labels)
        assert trace(A) + sum(pat.count(a)*t for a, t in zip(labels, shifts)) <= cap
        assert all(positive(add(A, scale(I,t), scale(W[a],-1))) for a,t in zip(labels, shifts))
    assert not classes
    ray_score = sum(cmul((Y[i][j].re, Y[i][j].im), P[j][i])[0]
                    for i in range(4) for j in range(4))
    slope = 4*ray_score-trace(Y)
    assert slope.lo > 0
    v_upper = Q(data["upper"])
    assert (trace(Y)+slope*v_upper).lo > cap

    v_lower = Q(data["lower"])
    mixture = Q(data["scale"])
    assert 0 < v_lower < v_upper <= 1 and 0 < mixture < 1
    assert v_upper-v_lower < Q(1,100000)
    B = add()
    weights = Q(0)
    for entry in data["strategies"]:
        U = cayley(entry["chart"], data["chart_denominator"])
        assert multiply(adjoint(U),U) == I
        labels = entry["labels"]
        assert len(labels) == 4 and all(type(a) is int and 0 <= a < 16 for a in labels)
        weight = Q(entry["weight"])
        assert weight >= 0
        weights += weight
        for k, a in enumerate(labels):
            q = [sum(D[a][j][i].conjugate()*U[j][k] for j in range(4)) for i in range(4)]
            B = add(B, scale([[x*y.conjugate() for y in q] for x in q], weight))
    assert weights == 1 and trace(B) == 4
    # Exact WH twirl of B/16. The residual's trace per label, after scaling by 16,
    # is 4(1-mixture). Uniform Pauli postprocessing realizes the remainder
    # if each traceless residual entry's real and imaginary magnitude is
    # at most (1-mixture)/45, using ||R||_F < 6 max component and ||Pauli||_F=2.
    for i in range(4):
        for j in range(4):
            r = 4*v_lower*P[i][j][0] + mixture*(I[i][j].re-B[i][j].re) - v_lower*I[i][j].re
            s = 4*v_lower*P[i][j][1] - mixture*B[i][j].im
            assert min(r.lo,s.lo) >= -(1-mixture)/45 and max(r.hi,s.hi) <= (1-mixture)/45
    print(f"Ququart SIC exact rational bracket: [{float(v_lower):.8f}, {float(v_upper):.8f}]")
    return v_lower, v_upper
