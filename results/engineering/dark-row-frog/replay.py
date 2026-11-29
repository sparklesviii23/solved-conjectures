"""Exact Gaussian-rational replay; Python 3 and SymPy."""
import random
import sympy as sp

I = sp.I
conj = sp.conjugate
ex = sp.expand

def trace(x, include_zero):
    n = len(x)
    return tuple(tuple(ex(sum(g[j]*conj(g[j+l]) for j in range(len(g)-l)))
                       for l in range(len(g)))
                 for m in range(0 if include_zero else 1, n)
                 for g in [[x[j]*x[j+m] for j in range(n-m)]])

def reflected(x):
    return [conj(z) for z in reversed(x)]

def alternate(x):
    return [(-1)**j*z for j,z in enumerate(x)]

x = list(map(sp.sympify, [1,1,2,8]))
y = list(map(sp.sympify, [2,sp.Rational(1,2),4,4]))
assert trace(x,False) == trace(y,False)
assert trace(x,True) != trace(y,True)

for n in range(2,31):
    x = [1]+[0]*(n-2)+[2]
    y = [1]+[0]*(n-2)+[2*I]
    assert trace(x,False) == trace(y,False)
    assert trace(x,True) != trace(y,True)

r = random.Random(531)
for n in range(5,16):
    x = [r.randrange(1,12)+r.randrange(1,12)*I for j in range(n)]
    C = trace(x,False)
    assert trace(reflected(x),False) == C
    assert trace(alternate(x),False) == C
    K = n-1
    w = [x[j]/conj(x[K-j]) for j in range(n)]
    q = {m: ex((w[1]/w[0])*(w[m+1]/w[m]), complex=True)
         for m in range(1,K-1)}
    for m in q:
        L = K-m-1
        A = x[0]*x[m]*conj(x[L]*x[m+L])
        B = x[1]*x[1+m]*conj(x[1+L]*x[1+m+L])
        assert sp.cancel(B/A-q[m]) == 0
        assert sp.cancel(q[K-1-m]/conj(q[m])-(w[1]/w[0])/conj(w[1]/w[0])) == 0
    L = K-3
    A = x[0]*x[1]*conj(x[L]*x[L+1])
    B = x[2]*x[3]*conj(x[L+2]*x[L+3])
    assert sp.cancel(B/A-(w[2]/w[0])*(w[3]/w[1])) == 0

print("Exact: span-four ambiguity, spans 2–30 sparse ambiguities, and all coefficient identities in 11 dense fixtures.")
