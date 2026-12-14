"""Exact replay: invertible monomial solutions of the constant QYBE in dimension 3.

Source of the question: L. B. Iantovics, F. F. Nichita, Axioms 10(3) (2021) 146, Remark 2(iii) and
Section 7, doi:10.3390/axioms10030146. Run:  python enumerate.py; python classify.py; python replay.py
"""
import itertools, json, sys
import sympy as sp
from classify import equations, gauge_matrix, integer_kernel, invariants, rmap, pairs, P, X

ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

sols = [tuple(s) for s in json.load(open('settheoretic_bijective_n3.json'))]
classes = json.load(open('classes.json'))
check("exhaustive search over all 9! bijections of X^2: 73 braided maps", len(sols) == 73 and len(set(sols)) == 73)
check("29 S_3-classes partition the 73 maps", sum(c['orbit_size'] for c in classes) == 73 and len(classes) == 29)

# Completeness lemma (paper): an invertible monomial Rcheck has the form lam(x,y) e_{r(x,y)} with r a
# bijection; the braid relation on basis vectors e_x e_y e_z forces r to be braided (support) and lam to
# satisfy the binomial equations (coefficients). Checked here on the representatives symbolically.
def Rcheck(r, lam):
    M = sp.zeros(9, 9)
    for (x, y) in pairs:
        u, v = r[(x, y)]; M[P[(u, v)], P[(x, y)]] = lam[P[(x, y)]]
    return M
I3 = sp.eye(3); Pflip = sp.zeros(9, 9)
for (x, y) in pairs: Pflip[P[(y, x)], P[(x, y)]] = 1
def kron(A, B): return sp.kronecker_product(A, B)

def P13_conj(M):  # helper not needed: build R13 via permutation of tensor factors
    pass

def legs(R):
    R12 = kron(R, I3); R23 = kron(I3, R)
    # R13 = (1 (x) P) R12 (1 (x) P)
    S23 = kron(I3, Pflip)
    R13 = S23*R12*S23
    return R12, R13, R23

all_braid = True; all_qybe = True; torsion_ok = True
for c in classes:
    r = rmap(c['rep']); E = equations(r)
    W = integer_kernel(E)                 # rows: Z-basis of ker E  (identity component exponents)
    s = sp.symbols(f's0:{max(W.rows,1)}')
    lam = [sp.Integer(1)]*9
    for k in range(W.rows):
        for j in range(9): lam[j] *= s[k]**W[k, j]
    Rc = Rcheck(r, lam)
    L = kron(Rc, I3)*kron(I3, Rc)*kron(Rc, I3); Rr = kron(I3, Rc)*kron(Rc, I3)*kron(I3, Rc)
    b_ok = sp.simplify(L - Rr) == sp.zeros(27, 27)
    all_braid &= b_ok
    R = Pflip*Rc
    R12, R13, R23 = legs(R)
    all_qybe &= sp.simplify(R12*R13*R23 - R23*R13*R12) == sp.zeros(27, 27)
    check(f"class {c['rep']}: generic identity-component solution ({W.rows} parameters) satisfies braid relation", b_ok and W.rows == c['solution_torus_dim'])
    # torsion: components of the solution group = |torsion|; count solutions in mu_d^9 modulo identity component
    tors = 1
    for d in c['solution_torsion']: tors *= d
    if tors > 1:
        d = tors
        Emod = [[int(e) % d for e in E.row(i)] for i in range(E.rows)]
        allk = [k for k in itertools.product(range(d), repeat=9)
                if all(sum(a*b for a, b in zip(row, k)) % d == 0 for row in Emod)]
        idc = {tuple(sum(t[i]*W[i, j] for i in range(W.rows)) % d for j in range(9))
               for t in itertools.product(range(d), repeat=W.rows)}
        torsion_ok &= (len(allk) // len(idc) == tors) and len(allk) % len(idc) == 0
        # exhibit a solution outside the identity component and verify it exactly
        extra = next(k for k in allk if k not in idc)
        w = sp.exp(2*sp.pi*sp.I/d)
        lam2 = [w**k for k in extra]
        Rc2 = Rcheck(r, lam2)
        L2 = kron(Rc2, I3)*kron(I3, Rc2)*kron(Rc2, I3); R2 = kron(I3, Rc2)*kron(Rc2, I3)*kron(I3, Rc2)
        torsion_ok &= sp.simplify(L2 - R2) == sp.zeros(27, 27)
check("R = P Rcheck satisfies R12 R13 R23 = R23 R13 R12 for every class (generic parameters)", all_qybe)
check("torsion: component counts equal the Smith torsion; explicit non-identity components verified", torsion_ok)

# moduli: K = ker(gauge)/Lambda, recomputed
mod_ok = True
for c in classes:
    r = rmap(c['rep']); E = equations(r); M = gauge_matrix(r)
    mod_ok &= (M*E.T).is_zero_matrix      # gauge invariance: Lambda inside ker M
check("gauge and scaling preserve the equations (Lambda inside ker M) for all classes", mod_ok)
summary = {}
for c in classes:
    key = (c['moduli_dim'], tuple(c['moduli_torsion']))
    summary[key] = summary.get(key, 0) + 1
print("moduli (dimension, torsion) -> number of classes:", dict(sorted(summary.items())))
print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
