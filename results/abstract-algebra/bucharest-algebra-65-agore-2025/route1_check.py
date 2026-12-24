"""Route (1) identities (reform.md, Section 2), exact arithmetic on non-cocommutative examples.

lam_a(b) := S(a1) (a2 ∘ b).
 (I1)  a∘b = a1 · lam_{a2}(b)                                   [any 2-Hopf algebra]
 (I2)  Δ lam_a(b) = lam_{a2}(b1) ⊗ S(a1) a3 lam_{a4}(b2)         [any 2-Hopf algebra]
 (I3)  lam_a(1) = ε(a) 1                                         [any 2-Hopf algebra]
 (B')  lam_a(bc) = lam_{a1}(b) lam_{a2}(c)                       [equivalent to the brace identity]
 (M)   lam_{a∘b} = lam_a lam_b                                   [consequence of the brace identity]
 (C?)  Δ lam_a(b) = lam_{a1}(b1) ⊗ lam_{a2}(b2)                  [module coalgebra: fails in general]
 (T?)  lam_a(b) depends on a only through a "coalgebra map" H⊗H -> H: same as (C?).
Examples: op brace on H4, exact-factorization brace on H4 # kZ2, and a non-brace 2-Hopf algebra
(H4 with ∘ transported along the coalgebra automorphism x -> x + (1-g)).
"""
import itertools
from fractions import Fraction as Fr
from brace_engine import TwoHopf, with_counit
import ef_brace

def add(d, u, c=1):
    for k, v in u.items():
        d[k] = d.get(k, 0) + c * v
    return d

def clean(d):
    return {k: v for k, v in d.items() if v != 0}

def h4_data():
    mon = [(0, 0), (1, 0), (0, 1), (1, 1)]; idx = {m: i for i, m in enumerate(mon)}
    def mm(i, j):
        a, b = mon[i]; c, d = mon[j]
        if b + d > 1: return {}
        return {idx[((a + c) % 2, b + d)]: (-1) ** (b * c)}
    dot = [[mm(i, j) for j in range(4)] for i in range(4)]
    cop = [[(1, 0, 0)], [(1, 1, 1)], [(1, 2, 0), (1, 1, 2)], [(1, 3, 1), (1, 0, 3)]]
    S = [{0: 1}, {1: 1}, {3: -1}, {2: 1}]
    return dot, cop, S, [1, 1, 0, 0]

def op_brace():
    dot, cop, S, eps = h4_data()
    circ = [[dot[j][i] for j in range(4)] for i in range(4)]
    return with_counit(TwoHopf(4, dot, circ, cop, S), eps)

def transported_nonbrace():
    import sympy as sp
    dot, cop, S, eps = h4_data()
    # phi: 1->1, g->g, x -> x + (1-g), gx -> gx
    Phi = sp.Matrix([[1, 0, 1, 0], [0, 1, -1, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    Pinv = Phi.inv()
    def vec(u):
        return sp.Matrix([u.get(k, 0) for k in range(4)])
    def unvec(v):
        return {k: int(v[k]) for k in range(4) if v[k] != 0}
    def mulv(u, v):
        out = {}
        for i, a in u.items():
            for j, b in v.items():
                for k, c in dot[i][j].items():
                    out[k] = out.get(k, 0) + a * b * c
        return out
    circ = [[unvec(Pinv * vec(mulv(unvec(Phi * vec({i: 1})), unvec(Phi * vec({j: 1}))))) for j in range(4)] for i in range(4)]
    return with_counit(TwoHopf(4, dot, circ, cop, S), eps)

class Ops:
    def __init__(s, B):
        s.B = B; s.n = B.n
    def e(s, i): return {i: 1}
    def dot(s, u, v): return s.B.mul(s.B.dot, u, v)
    def circ(s, u, v): return s.B.mul(s.B.circ, u, v)
    def S(s, u): return s.B.anti(u)
    def cop(s, u):
        out = {}
        for k, a in u.items():
            for (c, i, j) in s.B.cop[k]:
                out[(i, j)] = out.get((i, j), 0) + a * c
        return clean(out)
    def copn(s, k, m):
        """iterated coproduct of basis k into m legs: list of (coeff, tuple)"""
        terms = [(1, (k,))]
        for _ in range(m - 1):
            new = []
            for c, t in terms:
                for (c2, i, j) in s.B.cop[t[-1]]:
                    new.append((c * c2, t[:-1] + (i, j)))
            terms = new
        return terms
    def lam(s, u, v):
        out = {}
        for i, a in u.items():
            for (c, p, q) in s.B.cop[i]:
                add(out, s.dot(s.S(s.e(p)), s.circ(s.e(q), v)), a * c)
        return clean(out)
    def tensor_add(s, d, u, v, c):
        for i, a in u.items():
            for j, b in v.items():
                d[(i, j)] = d.get((i, j), 0) + c * a * b

def run(name, B):
    O = Ops(B); n = O.n; e = O.e
    fails = {k: 0 for k in ['I1', 'I2', 'I3', "B'", 'M', 'C?', 'brace']}
    fails['brace'] = B.check_brace()
    for i, j in itertools.product(range(n), repeat=2):
        # I1
        rhs = {}
        for (c, p, q) in B.cop[i]:
            add(rhs, O.dot(e(p), O.lam(e(q), e(j))), c)
        if clean(rhs) != O.circ(e(i), e(j)): fails['I1'] += 1
        # I2 and C?
        lhs = O.cop(O.lam(e(i), e(j)))
        r2, rc = {}, {}
        for c, (a1, a2, a3, a4) in O.copn(i, 4):
            for (cb, b1, b2) in B.cop[j]:
                O.tensor_add(r2, O.lam(e(a2), e(b1)), O.dot(O.dot(O.S(e(a1)), e(a3)), O.lam(e(a4), e(b2))), c * cb)
        for (c, a1, a2) in B.cop[i]:
            for (cb, b1, b2) in B.cop[j]:
                O.tensor_add(rc, O.lam(e(a1), e(b1)), O.lam(e(a2), e(b2)), c * cb)
        if clean(r2) != lhs: fails['I2'] += 1
        if clean(rc) != lhs: fails['C?'] += 1
        # M
        for k in range(n):
            if O.lam(O.circ(e(i), e(j)), e(k)) != O.lam(e(i), O.lam(e(j), e(k))): fails['M'] += 1
    for i in range(n):
        eps = B._eps[i]
        if O.lam(e(i), e(0)) != ({0: eps} if eps else {}): fails['I3'] += 1
    for i, j, k in itertools.product(range(n), repeat=3):
        lhs = O.lam(e(i), O.dot(e(j), e(k)))
        rhs = {}
        for (c, p, q) in B.cop[i]:
            add(rhs, O.dot(O.lam(e(p), e(j)), O.lam(e(q), e(k))), c)
        if clean(rhs) != lhs: fails["B'"] += 1
    print(f'{name:38s}', '  '.join(f'{k}:{v}' for k, v in fails.items()))

if __name__ == '__main__':
    print('failure counts (0 = identity holds on all basis tuples)')
    run('op brace on H4', op_brace())
    run('exact-factorization brace H4#kZ2', ef_brace.H)
    run('non-brace 2-Hopf (H4, transported ∘)', transported_nonbrace())
