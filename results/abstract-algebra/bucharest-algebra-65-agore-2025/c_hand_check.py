"""Exact check of the hand computation in counter.md, Sec. 4 (the four terms of Omega(D) in O ⊗ T).

O ⊗ T carries  . = (.)⊗(.)  and  o = (o_O)⊗(o_T) = (op)⊗(.).  Elements of H4 ⊗ H4 as dicts {(i,j): c}.
Omega(a) = g⊗x,  Omega(beta) = 1⊗g,  Omega(xi) = x⊗1,  Omega(gamma) = g⊗g,  Omega(S a) = -(1⊗gx).
Expected: Omega(D) = T1 - T2 - T3 - T4 = 4 (gx⊗gx).
"""
from c_braces_h4 import MD as MD4

N = 4
NAMES = ['1', 'g', 'x', 'gx']


def m1(i, j):          # product in H4, returns dict
    return {k: c for k, c in enumerate(MD4[i][j]) if c}


def mul(A, B, circ=False):
    out = {}
    for (a1, a2), c in A.items():
        for (b1, b2), d in B.items():
            left = m1(b1, a1) if circ else m1(a1, b1)     # first factor O: o = op of .
            right = m1(a2, b2)                            # second factor T: o = .
            for k1, e1 in left.items():
                for k2, e2 in right.items():
                    out[(k1, k2)] = out.get((k1, k2), 0) + c * d * e1 * e2
    return {k: v for k, v in out.items() if v}


def add(*terms):
    out = {}
    for s, t in terms:
        for k, v in t.items():
            out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v}


e = lambda i, j, c=1: {(i, j): c}
Oa, Ob, Ox, Og = e(1, 2), e(0, 1), e(2, 0), e(1, 1)
OSa = e(0, 3, -1)
Ogb = mul(Og, Ob, circ=True)                       # Omega(gamma o beta)
T1 = mul(Oa, mul(Ob, Ox), circ=True)
T2 = mul(mul(Oa, Ob, circ=True), Ox)
T3 = mul(mul(Ogb, OSa), Ox)
T4 = mul(mul(Ogb, Og), mul(Oa, Ox, circ=True))     # S(gamma) = gamma^{-1} = gamma
show = lambda d: ' + '.join(f'{v}*({NAMES[i]}⊗{NAMES[j]})' for (i, j), v in d.items()) or '0'
print('Omega(gamma o beta) =', show(Ogb))
for nm, t in [('T1', T1), ('T2', T2), ('T3', T3), ('T4', T4)]:
    print(nm, '=', show(t))
print('Omega(D) = T1 - T2 - T3 - T4 =', show(add((1, T1), (-1, T2), (-1, T3), (-1, T4))))
