"""Search for Hopf braces on the 8-dim pointed coalgebra C8 (grouplikes 1,g,h,hg; skew-primitive arrows
x_gamma in P_{gamma g, gamma}), with (H,.) and (H,o) both among
   H8c = H4 (x) kZ2 (h central)      and      H8a = <h,g,x : hx = -xh>   (B8's algebra),
o = transport of one of them along a coalgebra automorphism phi of C8 with phi(1)=1:
   phi permutes {h, hg} (or fixes),  phi(gamma x) = l_gamma * gamma' x + m_gamma (gamma' g - gamma').
Basis: e_(i,j,k) = h^i g^j x^k (index 4i+2j+k).  Prints brace solutions found by solving the
brace identity (polynomial in l, m) with sympy.
"""
import sympy as sp
from itertools import product
import sys

idx = lambda i, j, k: 4 * i + 2 * j + k
trip = {idx(i, j, k): (i, j, k) for i, j, k in product((0, 1), repeat=3)}
n = 8


def table(anti):
    MD = [[[0] * n for _ in range(n)] for _ in range(n)]
    for u, v in product(range(n), repeat=2):
        (i, j, k), (i2, j2, k2) = trip[u], trip[v]
        if k + k2 > 1:
            continue
        sign = (-1) ** (k * j2 + (k * i2 if anti else 0))
        MD[u][v][idx((i + i2) % 2, (j + j2) % 2, k + k2)] = sign
    return MD


DEL = []
for u in range(n):
    i, j, k = trip[u]
    if k == 0:
        DEL.append({(u, u): 1})
    else:
        DEL.append({(idx(i, j, 1), idx(i, j, 0)): 1, (idx(i, (j + 1) % 2, 0), idx(i, j, 1)): 1})


def antipode(MD):
    # S(h^i g^j x^k) computed from S(x) = -g x (S(g)=g, S(h)=h), anti-multiplicative
    def mul(a, b):
        w = [0] * n
        for p in range(n):
            if a[p] == 0:
                continue
            for q in range(n):
                if b[q] == 0:
                    continue
                for r in range(n):
                    if MD[p][q][r]:
                        w[r] += a[p] * b[q] * MD[p][q][r]
        return w
    e = lambda p: [1 if r == p else 0 for r in range(n)]
    S = []
    for u in range(n):
        i, j, k = trip[u]
        t = e(0)
        if k:
            t = mul(t, [-c for c in e(idx(0, 1, 1))])
        t = mul(mul(t, e(idx(0, j, 0))), e(idx(i, 0, 0)))
        S.append(t)
    return S


def mulvec(MM, u, v):
    w = sp.zeros(n, 1)
    for i in range(n):
        if u[i] == 0:
            continue
        for j in range(n):
            if v[j] == 0:
                continue
            for k in range(n):
                if MM[i][j][k]:
                    w[k] += u[i] * v[j] * MM[i][j][k]
    return w


def phi_matrix(swap, L, Mu):
    P = sp.zeros(n, n)
    for u in range(n):
        i, j, k = trip[u]
        i2 = i
        jj = j
        if swap and i == 1:
            jj = (j + 1) % 2          # h <-> hg
        if k == 0:
            P[idx(i2, jj, 0), u] = 1
        else:
            a = 2 * i + j             # arrow label
            # arrow gamma x : gamma = h^i g^j ; image arrow at gamma' = h^i g^jj
            P[idx(i2, jj, 1), u] = L[a]
            P[idx(i2, (jj + 1) % 2, 0), u] += Mu[a]
            P[idx(i2, jj, 0), u] -= Mu[a]
    return P


def brace_eqs(MDdot, MCirc0, Pm):
    Pi = Pm.inv()
    vec = lambda i: sp.Matrix([1 if r == i else 0 for r in range(n)])
    circ = lambda u, v: Pm * mulvec(MCirc0, Pi * u, Pi * v)
    S = antipode(MDdot)
    Sv = lambda u: sum((u[j] * sp.Matrix(S[j]) for j in range(n)), sp.zeros(n, 1))
    dot = lambda u, v: mulvec(MDdot, u, v)
    eqs = set()
    for i, j, k in product(range(n), repeat=3):
        lhs = circ(vec(i), dot(vec(j), vec(k)))
        rhs = sp.zeros(n, 1)
        for (p, q), c1 in DEL[i].items():
            for (q1, q2), c2 in DEL[q].items():
                rhs += c1 * c2 * dot(dot(circ(vec(p), vec(j)), Sv(vec(q1))), circ(vec(q2), vec(k)))
        for e in (lhs - rhs):
            e = sp.numer(sp.together(sp.expand(e)))
            if e != 0:
                eqs.add(sp.expand(e))
    return eqs


if __name__ == '__main__':
    L = sp.symbols('l0:4')
    Mu = sp.symbols('m0:4')
    out = []
    for dotname, anti_dot in (('H8c', False), ('H8a', True)):
        for circname, anti_c in (('H8c', False), ('H8a', True)):
            for swap in (False, True):
                Pm = phi_matrix(swap, L, Mu)
                eqs = brace_eqs(table(anti_dot), table(anti_c), Pm)
                G = sp.groebner(list(eqs), *Mu, *L, order='lex')
                print(f'. = {dotname}, o ~ {circname}, swap={swap}: groebner basis:', flush=True)
                for g in G.exprs:
                    print('    ', sp.factor(g))
