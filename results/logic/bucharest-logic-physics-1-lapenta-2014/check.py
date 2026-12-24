# Replay checks for answer.md (numerical sanity checks, not proofs).
import random, sympy as sp
random.seed(1)
# (1) Lemma 2 identity: max(0,a)max(0,b) = max(0, min(ab, ab+(a+b)(1+a^2+b^2)))
bad = 0
for _ in range(200000):
    a = random.uniform(-50, 50) * random.choice([1, 1e-3, 1e-6])
    b = random.uniform(-50, 50) * random.choice([1, 1e-3, 1e-6])
    lhs = max(0, a) * max(0, b)
    rhs = max(0, min(a*b, a*b + (a+b)*(1+a*a+b*b)))
    if abs(lhs - rhs) > 1e-9 * (1 + abs(lhs)): bad += 1
print("identity failures:", bad)
# (2) Lemma 6 divisibility on a 2-simplex: polynomial vanishing on boundary of the
# standard simplex is divisible by l0*l1*l2 (l0 = 1-l1-l2).
l1, l2 = sp.symbols('l1 l2')
g = sp.expand(l1*l2*(1-l1-l2)*(3*l1**2 - l2 + 7))
q, r = sp.div(g, sp.expand(l1*l2*(1-l1-l2)), l1, l2)
print("remainder:", r)
# (3) Theorem 4 key identity: for y in R^n, Phi(y) lies on the sphere z0 = z0^2+|z|^2
y1, y2, y3 = sp.symbols('y1 y2 y3', real=True)
w = 1 + y1**2 + y2**2 + y3**2
z0, z = 1/w, [y1/w, y2/w, y3/w]
print("sphere relation:", sp.simplify(z0 - z0**2 - sum(t**2 for t in z)))
