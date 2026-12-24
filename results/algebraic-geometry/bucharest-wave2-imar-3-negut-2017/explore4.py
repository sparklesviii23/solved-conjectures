import sys, random, itertools, sympy as sp
sys.path.insert(0, '.')
from hilb_a2 import *
random.seed(1)
t1, t2 = sp.Rational(2, 7), sp.Rational(5, 3); q = t1 * t2
zeta = lambda x: (1 - x * t1) * (1 - x * t2) / ((1 - x) * (1 - x * q))
def Sym(f, k, pt):
    return sum(f(*[pt[i] for i in p]) for p in itertools.permutations(range(k)))
pts2 = [(sp.Rational(random.randint(2, 99), random.randint(2, 99)), sp.Rational(random.randint(2, 99), random.randint(2, 99))) for _ in range(40)]
R = range(-1, 3)
gens = []
for d1, d2 in itertools.product(R, R):
    gens.append((('E2', d1, d2), lambda z1, z2, d1=d1, d2=d2: z1**d1 * z2**d2 / (1 - z2 * q / z1) * zeta(z1 / z2)))
for a, b in itertools.product(R, R):
    gens.append((('EE', a, b), lambda z1, z2, a=a, b=b: z1**a * z2**b * zeta(z1 / z2)))
Mx = sp.Matrix([[Sym(f, 2, p) for (_, f) in gens] for p in pts2])
ker = Mx.nullspace()
print("deg-2 kernel dim", len(ker))
def op(g, n):
    if g[0] == 'E2': return e2_matrix(g[1], g[2], n, t1, t2)
    return compose(e_matrix(g[1], n + 1, t1, t2), e_matrix(g[2], n, t1, t2))
cache = {}
worst = 0
for v in ker:
    for n in range(3):
        tot = {}
        for c, (g, _) in zip(v, gens):
            if c != 0:
                key = (g, n)
                if key not in cache: cache[key] = op(g, n)
                tot = lin((1, tot), (c, cache[key]))
        worst = max([worst] + [abs(x) for x in tot.values()])
print("max |relation applied|, n<=2:", worst)
# sanity: geometric ops are not all zero / relations nontrivial
print("example: [e0,e1] - (1-q1)(1-q2) e_(1,0) on n=0,1,2:",
      [max(abs(x) for x in lin((1, compose(e_matrix(0, n+1, t1, t2), e_matrix(1, n, t1, t2))), (-1, compose(e_matrix(1, n+1, t1, t2), e_matrix(0, n, t1, t2))), (-(1-t1)*(1-t2), e2_matrix(1, 0, n, t1, t2))).values()) for n in range(3)])
