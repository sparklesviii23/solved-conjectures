"""All Hopf braces (H4, ., o) on Sweedler's algebra H4 whose second structure is the transport of
H4 along a coalgebra automorphism phi fixing 1 and g:
    phi(x)  = l x + m (1-g),   phi(gx) = a gx + b (1-g)     (l, a nonzero)
    u o v := phi( phi^{-1}(u) . phi^{-1}(v) ).
Every Hopf algebra structure on the coalgebra H4 with unit 1 is of this form (see counter.md, Sec. 2).
Prints the solution set of the brace identity  a o (bc) = (a1 o b) S(a2) (a3 o c)  in (l,m,a,b).
Basis order: 1, g, x, gx.  Delta g = g(x)g, Delta x = x(x)1 + g(x)x, Delta gx = gx(x)g + 1(x)gx.
"""
import sympy as sp
from itertools import product

l, m, a, b = sp.symbols('l m a b')
N = 4
# multiplication of H4
idx = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (1, 1): 3}
inv = {v: k for k, v in idx.items()}
MD = [[[0] * N for _ in range(N)] for _ in range(N)]
for i, j in product(range(N), repeat=2):
    (p, q), (r, s) = inv[i], inv[j]
    if q + s > 1:
        continue
    MD[i][j][idx[((p + r) % 2, q + s)]] = (-1) ** (q * r)
DEL = [{(0, 0): 1}, {(1, 1): 1}, {(2, 0): 1, (1, 2): 1}, {(3, 1): 1, (0, 3): 1}]
ANT = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]   # S(e_j) = sum_k ANT[j][k] e_k


def vec(i):
    v = sp.zeros(N, 1); v[i] = 1; return v


def mul_matrix(MM):
    """returns function (u,v) -> u*v for coordinate vectors"""
    def f(u, v):
        w = sp.zeros(N, 1)
        for i, j in product(range(N), repeat=2):
            if u[i] == 0 or v[j] == 0:
                continue
            for k in range(N):
                if MM[i][j][k]:
                    w[k] += u[i] * v[j] * MM[i][j][k]
        return w
    return f


dot = mul_matrix(MD)
Phi = sp.Matrix([[1, 0, m, b], [0, 1, -m, -b], [0, 0, l, 0], [0, 0, 0, a]])  # columns = phi(e_j)
Phii = Phi.inv()


def circ(u, v):
    return Phi * dot(Phii * u, Phii * v)


def circ_table():
    return [[[sp.simplify((circ(vec(i), vec(j)))[k]) for k in range(N)] for j in range(N)] for i in range(N)]


def antip(u):
    w = sp.zeros(N, 1)
    for j in range(N):
        for k in range(N):
            w[k] += u[j] * ANT[j][k]
    return w


def brace_defects(circ):
    eqs = set()
    for i, j, k in product(range(N), repeat=3):
        A_, B_, C_ = vec(i), vec(j), vec(k)
        lhs = circ(A_, dot(B_, C_))
        rhs = sp.zeros(N, 1)
        # Delta^2 e_i
        for (p, q), c1 in DEL[i].items():
            for (q1, q2), c2 in DEL[q].items():
                rhs += c1 * c2 * dot(dot(circ(vec(p), B_), antip(vec(q1))), circ(vec(q2), C_))
        for e in (lhs - rhs):
            e = sp.factor(sp.simplify(e))
            if e != 0:
                eqs.add(e)
    return eqs


if __name__ == '__main__':
    eqs = brace_defects(circ)
    print('nonzero defect components:', eqs)
    sol = sp.solve(list(eqs), [m, b], dict=True)
    print('solutions (l, a free, nonzero):', sol)
    for s in sol:
        T = [[[sp.simplify(circ(vec(i), vec(j)).subs(s)[k]) for k in range(N)] for j in range(N)] for i in range(N)]
        names = ['1', 'g', 'x', 'gx']
        def show(v):
            return ' + '.join(f'({sp.simplify(v[k])}){names[k]}' for k in range(N) if sp.simplify(v[k]) != 0) or '0'
        for i, j in [(1, 2), (2, 1), (2, 2), (2, 3), (3, 2), (3, 3), (1, 3)]:
            print(f'  {names[i]} o {names[j]} =', show(circ(vec(i), vec(j)).subs(s)))
