"""Slant products of the 8 standard 3-cocycles on V = Z2 x Z2 (answer.md, Step 8).

omega_p(a,b,c) = (-1)^(p1 a1 b1 c1 + p2 a2 b2 c2 + p12 a1 b2 c2),  p in {0,1}^3.
Checks: (i) each omega_p is a normalized 3-cocycle; (ii) the restriction invariants
omega(g,g,g) for the three involutions g separate the 8 cocycles (so they represent
8 distinct classes of H^3(V,U(1)), a group of order 8); (iii) for every g in V the
slant product theta_g(x,y) = omega(g,x,y) omega(x,y,g) / omega(x,g,y) is symmetric,
hence a coboundary on the abelian group V.  Conclusion printed at the end.
"""
import itertools

V = [(0, 0), (1, 0), (0, 1), (1, 1)]


def add(x, y):
    return ((x[0] + y[0]) % 2, (x[1] + y[1]) % 2)


def omega(p, a, b, c):
    e = p[0] * a[0] * b[0] * c[0] + p[1] * a[1] * b[1] * c[1] + p[2] * a[0] * b[1] * c[1]
    return -1 if e % 2 else 1


ok_cocycle, ok_sym, inv = True, True, set()
for p in itertools.product((0, 1), repeat=3):
    for a, b, c, d in itertools.product(V, repeat=4):
        lhs = omega(p, add(a, b), c, d) * omega(p, a, b, add(c, d))
        rhs = omega(p, a, b, c) * omega(p, a, add(b, c), d) * omega(p, b, c, d)
        if lhs != rhs:
            ok_cocycle = False
    inv.add(tuple(omega(p, g, g, g) for g in V[1:]))
    for g in V:
        th = {(x, y): omega(p, g, x, y) * omega(p, x, y, g) * omega(p, x, g, y) for x in V for y in V}
        if any(th[(x, y)] != th[(y, x)] for x in V for y in V):
            ok_sym = False
print("all 8 are 3-cocycles:", ok_cocycle)
print("distinct restriction invariants:", len(inv), "(8 needed)")
print("all slant products symmetric (cohomologically trivial):", ok_sym)
