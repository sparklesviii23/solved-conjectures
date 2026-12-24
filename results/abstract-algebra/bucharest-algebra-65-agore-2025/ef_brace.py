"""Exact-factorization Hopf brace on H = H4 # kZ2 (8-dim), reform.md Section 5.

H = <g, h, x | g^2 = h^2 = 1, gh = hg, x^2 = 0, xg = -gx, xh = -hx>,
Δg = g⊗g, Δh = h⊗h, Δx = x⊗1 + g⊗x.  A = <g,x> ≅ H4, B = <h> ≅ kZ2, H = A·B exactly.
Brace: (a b) ∘ y = a y b  for a in A, b in B   (∘ ≅ A ⊗ B^op).
Basis: normal monomials g^a x^b h^c.
"""
import itertools
from brace_engine import TwoHopf, with_counit

MON = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
MON.sort(key=lambda m: (m[1], m[0], m[2]))   # (0,0,0) first
IDX = {m: i for i, m in enumerate(MON)}
n = len(MON)

def mono_mul(m1, m2):
    a, b, c = m1; a2, b2, c2 = m2
    if b + b2 > 1:
        return {}
    sign = (-1) ** (c * b2 + b * a2)
    return {IDX[((a + a2) % 2, b + b2, (c + c2) % 2)]: sign}

dot = [[mono_mul(MON[i], MON[j]) for j in range(n)] for i in range(n)]

def vmul(u, v):
    out = {}
    for i, x in u.items():
        for j, y in v.items():
            for k, z in dot[i][j].items():
                out[k] = out.get(k, 0) + x * y * z
    return {k: v for k, v in out.items() if v}

def circ_basis(i, j):
    a, b, c = MON[i]
    left = {IDX[(a, b, 0)]: 1}; right = {IDX[(0, 0, c)]: 1}
    return vmul(vmul(left, {j: 1}), right)

circ = [[circ_basis(i, j) for j in range(n)] for i in range(n)]

cop = []
for (a, b, c) in MON:
    if b == 0:
        cop.append([(1, IDX[(a, 0, c)], IDX[(a, 0, c)])])
    else:
        cop.append([(1, IDX[(a, 1, c)], IDX[(a, 0, c)]), (1, IDX[((a + 1) % 2, 0, c)], IDX[(a, 1, c)])])

def S_mono(m):
    a, b, c = m
    out = {IDX[(0, 0, c)]: 1}
    if b:
        out = vmul(out, {IDX[(1, 1, 0)]: -1})
    out = vmul(out, {IDX[(a, 0, 0)]: 1})
    return out

S = [S_mono(m) for m in MON]
eps = [1 if m[1] == 0 else 0 for m in MON]
H = with_counit(TwoHopf(n, dot, circ, cop, S), eps)

def comod(a0, c0):
    """2-dim right comodule span{v0 = g^a0 x h^c0, v1 = g^(a0+1) h^c0}:
       δ v0 = v0 ⊗ g^a0 h^c0 + v1 ⊗ g^a0 x h^c0 ;  δ v1 = v1 ⊗ g^(a0+1) h^c0."""
    return [[{IDX[(a0, 0, c0)]: 1}, {}],
            [{IDX[(a0, 1, c0)]: 1}, {IDX[((a0 + 1) % 2, 0, c0)]: 1}]]

if __name__ == '__main__':
    print('n =', n, 'basis', MON)
    print('Hopf(·) failures:', H.check_hopf(dot, H.anti))
    print('bialg(∘) failures:', H.check_hopf(circ))
    print('brace failures:', H.check_brace())
    # ∘ is not · and not ·^op
    print('∘ == · ?', circ == dot, ' ∘ == ·^op ?', circ == [[dot[j][i] for j in range(n)] for i in range(n)])
