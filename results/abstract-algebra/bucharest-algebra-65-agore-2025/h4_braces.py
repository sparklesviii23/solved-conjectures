"""Search Hopf braces on the coalgebra of Sweedler's H4 (reform.md, Section 3).

Every Hopf algebra structure on the H4 coalgebra with unit 1 is H4 transported by a
coalgebra automorphism phi fixing 1 and g:  a∘b = phi^{-1}(phi(a) phi(b)).
phi(x) = al x + be (1-g),  phi(gx) = ga gx + de (1-g).
We impose the brace identity  a∘(bc) = (a1∘b) S(a2) (a3∘c)  on basis triples.
Exact arithmetic (sympy).
"""
import sympy as sp
from itertools import product

al, be, ga, de = sp.symbols('al be ga de')
n = 4  # basis 1, g, x, gx
def mono(i):  # (a,b) for g^a x^b
    return [(0,0),(1,0),(0,1),(1,1)][i]
IDX = {(0,0):0,(1,0):1,(0,1):2,(1,1):3}
def mult_basis(i, j):
    a,b = mono(i); c,d = mono(j)
    v = sp.zeros(n,1)
    if b+d > 1: return v
    v[IDX[((a+c)%2, b+d)]] = (-1)**(b*c)
    return v
MT = [[mult_basis(i,j) for j in range(n)] for i in range(n)]
def dot(u, v):
    r = sp.zeros(n,1)
    for i in range(n):
        for j in range(n):
            if u[i] != 0 and v[j] != 0:
                r += u[i]*v[j]*MT[i][j]
    return r
# coproduct: list of (i,j,c)
COP = {0:[(0,0,1)], 1:[(1,1,1)], 2:[(2,0,1),(1,2,1)], 3:[(3,1,1),(0,3,1)]}
S = sp.Matrix([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,-1,0]])  # columns: S(1)=1,S(g)=g,S(x)=-gx,S(gx)=x
def e(i):
    v = sp.zeros(n,1); v[i] = 1; return v
PHI = sp.Matrix.hstack(e(0), e(1), al*e(2)+be*(e(0)-e(1)), ga*e(3)+de*(e(0)-e(1)))
PHIi = PHI.inv()
def circ(u, v):
    return sp.simplify(PHIi*dot(PHI*u, PHI*v))

def check_coalg_map(F):
    # verify phi is a coalgebra map: (phi⊗phi)Δ = Δ phi  -- by construction; skip
    return True

def brace_defect(circ):
    eqs = []
    for i, j, k in product(range(n), repeat=3):
        lhs = circ(e(i), dot(e(j), e(k)))
        rhs = sp.zeros(n,1)
        # Δ^2(e_i)
        for (p, q, c1) in COP[i]:
            for (q1, q2, c2) in COP[q]:
                rhs += c1*c2*dot(dot(circ(e(p), e(j)), S*e(q1)), circ(e(q2), e(k)))
        eqs += list(sp.expand(lhs - rhs))
    return [q for q in eqs if q != 0]

if __name__ == '__main__':
    # test: ∘ is a Hopf structure (coalgebra map property of ∘)
    eqs = brace_defect(circ)
    eqs = list({sp.factor(sp.numer(sp.together(q))) for q in eqs})
    print('nonzero defect components:', len(eqs))
    for q in eqs[:20]: print('  ', q)
    sol = sp.solve(eqs, [be, de], dict=True)
    print('solutions in (be,de):', sol)
