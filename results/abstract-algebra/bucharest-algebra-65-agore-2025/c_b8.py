"""The 8-dimensional Hopf brace B8 (exact factorisation brace).

H8 = k<h, g, x | h^2 = g^2 = 1, hg = gh, x^2 = 0, gx = -xg, hx = -xh>,
Delta h = h(x)h, Delta g = g(x)g, Delta x = x(x)1 + g(x)x,  S(h)=h, S(g)=g, S(x) = -gx.
Hopf subalgebras A = k<h> (= kZ2) and K = k<g,x> (= H4), H8 = A.K (multiplication A(x)K -> H8 bijective),
but A and K do not commute (hx = -xh).  Brace:  (a k) o y := a y k   (a in A, k in K).
Equivalently (H8, o) is the transport of A (x) K^op along the coalgebra isomorphism A(x)K -> H8.
Basis e_(i,j,k) = h^i g^j x^k, index 4i + 2j + k.
"""
from itertools import product
from c_engine import Brace


def b8():
    idx = lambda i, j, k: 4 * i + 2 * j + k
    trip = {idx(i, j, k): (i, j, k) for i, j, k in product((0, 1), repeat=3)}
    n = 8
    MD = [[{} for _ in range(n)] for _ in range(n)]
    for u, v in product(range(n), repeat=2):
        (i, j, k), (i2, j2, k2) = trip[u], trip[v]
        if k + k2 > 1:
            continue
        sign = (-1) ** (k * (i2 + j2))
        MD[u][v] = {idx((i + i2) % 2, (j + j2) % 2, k + k2): sign}
    def mulD(a, b):
        w = {}
        for p, c in a.items():
            for q, d in b.items():
                for r, e in MD[p][q].items():
                    w[r] = w.get(r, 0) + c * d * e
        return {r: c for r, c in w.items() if c}
    MC = [[{} for _ in range(n)] for _ in range(n)]
    for u, v in product(range(n), repeat=2):
        i, j, k = trip[u]
        a = {idx(i, 0, 0): 1}
        kk = {idx(0, j, k): 1}
        MC[u][v] = mulD(mulD(a, {v: 1}), kk)
    # coproduct: Delta(h^i g^j x^k) = Delta(h)^i Delta(g)^j Delta(x)^k
    DEL = []
    for u in range(n):
        i, j, k = trip[u]
        base = (idx(i, j, 0), idx(i, j, 0))
        if k == 0:
            DEL.append({base: 1})
        else:
            # (h^i g^j (x) h^i g^j)(x(x)1 + g(x)x) = h^i g^j x (x) h^i g^j + h^i g^{j+1} (x) h^i g^j x
            DEL.append({(idx(i, j, 1), idx(i, j, 0)): 1, (idx(i, (j + 1) % 2, 0), idx(i, j, 1)): 1})
    # antipode of . : S(h^i g^j x^k) = S(x)^k S(g)^j S(h)^i,  S(x) = -gx
    S = []
    for u in range(n):
        i, j, k = trip[u]
        t = {0: 1}
        if k:
            t = mulD(t, {idx(0, 1, 1): -1})
        t = mulD(mulD(t, {idx(0, j, 0): 1}), {idx(i, 0, 0): 1})
        S.append(t)
    names = [('h' if i else '') + ('g' if j else '') + ('x' if k else '') or '1' for (i, j, k) in (trip[u] for u in range(n))]
    return Brace(n, MD, MC, DEL, S, names)


if __name__ == '__main__':
    B = b8()
    ok, bad = B.check()
    print('coalgebra-map + associativity + antipode ok:', ok, ' brace-identity failures on basis:', bad)
    def show(d):
        return ' + '.join(f'{c}*{B.names[k]}' for k, c in d.items())
    for u, v in [(4, 1), (1, 4), (4, 6), (6, 4), (1, 6)]:
        print(f'{B.names[u]}.{B.names[v]} = {show(B.MD[u][v])}   {B.names[u]} o {B.names[v]} = {show(B.MC[u][v])}')
