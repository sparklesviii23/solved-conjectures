"""Check the signed complete-intersection calculation before simplification."""
from math import comb
from functools import lru_cache

# Polynomial lists use increasing powers of the hyperplane class z.
def mul(a, b):
    out = [0]*len(a)
    for i, t in enumerate(a):
        if t:
            for j in range(len(out)-i):
                out[i+j] += t*b[j]
    return out

def scale(c, a):
    return [c*x for x in a]

@lru_cache(None)
def product_parts(m, r):
    # Work in Z[w,z]/(w^2,z^m). Retain the w^0 term and the
    # w^1 term for a single factor with first degree one.
    a = [comb(m, i) for i in range(m)]
    b = scale(2, a)
    inv = [(-2)**i for i in range(m)]
    u = [0] + [-x for x in inv[1:]]
    slope = [0]*m
    for i in range(r):
        if i == 0:
            slope = mul(mul(a, inv), inv)
        else:
            slope = mul(slope, u)
        a, b = mul(a, u), mul(b, u)
    return b[-1], slope[-1]

def H(l, r):
    if l < 1:
        return 0
    constant = product_parts(l, r)[0]
    assert constant % 2 == 0
    return constant//2

def calculate(m, k):
    n = m+k
    rows = [(1, [n-1]), (-1, [1, n-3]), (-1, [0, n-2]),
            (1, [0, 0, n-3])]
    value = 0
    for sign, degrees in rows:
        r = len(degrees)
        base, slope = product_parts(m, r)
        total = base + sum(degrees)*slope
        center = H(m-1, r)
        cut = H(m-1, r+1)
        value += sign*(total - n*(2*center-cut))
    return value if m % 2 else -value

count = 0
for m in range(1, 81):
    for k in range(2, 102):
        value = calculate(m, k)
        assert value == 2*m*m*k - m*(m+k-1)
        if m == 1:
            assert value == k
        if m == 2:
            assert value == 6*k-2
        count += 1
print("Signed complete intersection evaluations:", count)
print("Smallest k = 2, m = 1 through 8:", [calculate(m, 2) for m in range(1, 9)])
