"""Two-way check of the general characterization (paper.tex, Theorem 4) of Eqs. (5)-(9).

Arbitrary colours, spectral group Z/n, values in GF(p)^3 including zero and non-invertible triples.
Checker A: the five residual equations (completion rule F = G = H = L = 0).
Checker B: zero arrows are free; nonzero arrows obey the type table and the label equations.
Run:  python general_characterization.py
"""
import itertools, random

def make(p):
    pts = set()
    for v in itertools.product(range(p), repeat=3):
        if v == (0, 0, 0): continue
        i = next(j for j in range(3) if v[j]); inv = pow(v[i], p-2, p)
        pts.add(tuple(x*inv % p for x in v))
    return sorted(pts) + [(0, 0, 0)]

def residual_ok(U1, U2, U3, p):
    d1, e1, k1 = U1; d2, e2, k2 = U2; d3, e3, k3 = U3
    Pd, Pe, Pk = d2*d1, e2*e1, d1*k2 + e2*k1
    return all(t % p == 0 for t in (Pd*k3 - Pk*d3, Pd*e3 - Pe*d3, Pk*e3 - Pe*k3, d2*(k1*e3 - e1*k3) + d3*e1*k2))

def typ(u):
    d, e, k = u
    if (d, e, k) == (0, 0, 0): return '0'
    return 'A' if d and e else ('Bd' if d else ('Be' if e else 'N'))

def lab(u, p):
    d, e, k = u
    return k*pow(d, p-2, p) % p if d and not e else (k*pow(e, p-2, p) % p if e and not d else None)

def proj_eq(u, v, p):  # u proportional to v (both nonzero)
    return all((u[i]*v[j] - u[j]*v[i]) % p == 0 for i in range(3) for j in range(3))

def table_ok(U1, U2, U3, p):
    t1, t2, t3 = typ(U1), typ(U2), typ(U3)
    if '0' in (t1, t2, t3): return True                      # zero arrows are free
    d3, e3, k3 = U3
    if (t1, t2) == ('Bd', 'Be'):                              # Be(l2) Bd(k1): zero iff k1 + l2 = 0, else N
        if (lab(U1, p) + lab(U2, p)) % p == 0: return True
        return t3 == 'N'
    if (t1, t2) == ('Be', 'Bd'):                              # (z1): l1 e3 - k3 + k2 d3 = 0
        return (lab(U1, p)*e3 - k3 + lab(U2, p)*d3) % p == 0
    if (t1, t2) == ('N', 'N'): return True                    # (z3)
    if (t1, t2) == ('N', 'Bd'): return e3 % p == 0            # (z4)
    if (t1, t2) == ('Be', 'N'): return d3 % p == 0            # (z5)
    d1, e1, k1 = U1; d2, e2, k2 = U2                          # nonzero product: U3 proportional to M2 M1
    P = (d2*d1 % p, e2*e1 % p, (d1*k2 + e2*k1) % p)
    return proj_eq(P, U3, p)

ok_all = True
def compare(p, n, C, exhaustive, samples=0):
    global ok_all
    vals = make(p)
    arrows = [(x, u, v) for u in range(C) for v in range(C) for x in range(n)]
    idx = {a: i for i, a in enumerate(arrows)}
    cons = [(idx[(x, u, v)], idx[(y, v, w)], idx[((x+y) % n, u, w)])
            for x in range(n) for y in range(n) for u in range(C) for v in range(C) for w in range(C)]
    # triple-level equivalence over ALL value triples (this is the whole content of the theorem)
    trip = all(residual_ok(a, b, c, p) == table_ok(a, b, c, p) for a in vals for b in vals for c in vals)
    ok_all &= trip
    print(('PASS' if trip else 'FAIL'), f'GF({p}): residual rule == type/label rule on all {len(vals)**3} value triples')
    if exhaustive:
        nA = nB = mism = 0
        for m in itertools.product(vals, repeat=len(arrows)):
            A = all(residual_ok(m[i], m[j], m[k], p) for i, j, k in cons)
            Bv = all(table_ok(m[i], m[j], m[k], p) for i, j, k in cons)
            nA += A; nB += Bv; mism += A != Bv
        ok_all &= mism == 0
        print(('PASS' if mism == 0 else 'FAIL'), f'GF({p}), Z/{n}, {C} colours: {nA} solutions = {nB} characterized assignments (exhaustive)')

for p in (2, 3, 5, 7):
    compare(p, 1, 1, exhaustive=False)
compare(3, 1, 2, exhaustive=True)
compare(2, 2, 1, exhaustive=True)
compare(3, 3, 1, exhaustive=True)
print("ALL CHECKS PASSED" if ok_all else "SOME CHECKS FAILED")
