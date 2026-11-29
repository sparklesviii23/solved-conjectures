"""Exact Gaussian-rational checks of the two-stage design and lower witnesses."""
from itertools import combinations
from random import Random
from sympy import I, Matrix, Poly, cancel, expand, symbols, sympify

rng = Random(42)
t = symbols('t')
period = 4
zset = [I, -1, -I]

def recover_rational(k, values):
    points = [i * period for i in range(2*k+1)]
    y = [values(n) for n in points]
    M = Matrix([[n**i for i in range(k+1)] +
                [-a*n**i for i in range(k)] for n,a in zip(points,y)])
    s = M.inv(method="DM")*Matrix([a*n**k for n,a in zip(points,y)])
    B = sum(s[i]*t**i for i in range(k+1))
    Q = t**k + sum(s[k+1+i]*t**i for i in range(k))
    A = cancel(B/Q, extension=I)
    return cancel(A-s[k], extension=I), s[k]

def vandermonde(zs, n):
    return Matrix([[z**j for z in zs] for j in range(n)])

upper = 0
for k in range(4):
    for support in ((), (I,), (-I, -1), (I, -I, -1)):
        k1 = len(support)
        R = sympify(sum((rng.randint(1,4)+2*I)/(t-(j+1-I))
                         for j in range(k)))
        weights = [rng.randint(1,4)+I*rng.randint(1,4) for _ in range(k1+1)]
        phases = [1, *support]
        def values(n):
            return cancel(R.subs(t,n)+sum(b*z**n for z,b in zip(phases,weights)),
                          extension=I)
        rr,c0 = recover_rational(k, values)
        assert cancel(rr-R, extension=I)==0
        assert expand(c0-sum(weights))==0
        s = lambda n: cancel(values(n)-rr.subs(t,n), extension=I)
        V = vandermonde(phases, k1+1)
        assert all(expand(a-b)==0 for a,b in
                   zip(V.inv()*Matrix([s(n) for n in range(k1+1)]), weights))
        m = min(2*k1,period-1)
        good = []
        for count in range(k1+1):
            for trial in combinations(zset,count):
                v = vandermonde([1,*trial],m+1)
                w = v[:count+1,:].inv()*Matrix([s(n) for n in range(count+1)])
                if all(expand(x-s(n))==0 for n,x in enumerate(v*w)):
                    d = {z: expand(b) for z,b in zip([1,*trial],w) if expand(b)!=0}
                    good.append(d)
        assert good and all(g==dict(zip(phases, weights)) for g in good)
        upper += 1

# Arbitrarily chosen below-threshold acquisition points. A fixed set of
# 2K poles and m phase nodes forms the linear space of model differences.
lower = 0
for k in range(3):
    for m in range(1,4):
        nread = 2*k+m
        poles = [n-I for n in range(1,2*k+1)]
        def row(n):
            return [1]+[1/(n-p) for p in poles]+[z**n for z in zset[:m]]
        V = Matrix([row(n) for n in range(1,nread+1)])
        w = V.nullspace(simplify=True)[0].applyfunc(lambda x: cancel(x,extension=I))
        assert all(cancel(a,extension=I)==0 for a in V*w)
        # A nonzero continuation certifies the two differences are distinct.
        assert any(cancel((Matrix([row(n)])*w)[0],extension=I)!=0 for n in range(3*(2*k+m)+1))
        lower += 1
print(f'{upper} exact staged recovery fixtures and {lower} sharpness null witnesses passed.')
