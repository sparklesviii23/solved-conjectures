# Round 2. Dimension n, index i, coindex g = n+1-i and kappa = 2i-n-2 for
#  (a) Pasquier's smooth non-homogeneous horospherical varieties of Picard number 1, (G, w_s, w_t):
#      n = #{positive roots with c_s>0 or c_t>0} + 1, index from Serre symmetry of
#      h0(O(t)) = sum_{a+b=t} dim V(a w_s + b w_t)  (Weyl dimension formula);
#  (b) the homogeneous G(3,6)=A5/P3, G(2,7)=A6/P2, OG(2,7)=B3/P2: i = <sum of roots of the radical, a_s^vee>.
# A DD manifold with Pic = Z<H> has dual defect k = kappa (L5), so kappa <= 0 means "not DD".
# Exact rational arithmetic. Run: python -I r2_horo_table.py
from fractions import Fraction as Fr

def gram(typ, m):
    B = [[Fr(0)] * m for _ in range(m)]
    if typ == 'A':
        for i in range(m): B[i][i] = Fr(2)
        for i in range(m - 1): B[i][i + 1] = B[i + 1][i] = Fr(-1)
    elif typ == 'B':  # a_m short
        for i in range(m - 1): B[i][i] = Fr(2)
        B[m - 1][m - 1] = Fr(1)
        for i in range(m - 1): B[i][i + 1] = B[i + 1][i] = Fr(-1)
    elif typ == 'C':  # a_m long
        for i in range(m - 1): B[i][i] = Fr(1)
        B[m - 1][m - 1] = Fr(2)
        for i in range(m - 2): B[i][i + 1] = B[i + 1][i] = Fr(-1, 2)
        B[m - 2][m - 1] = B[m - 1][m - 2] = Fr(-1)
    elif typ == 'F':  # a1,a2 long, a3,a4 short
        for i, l in enumerate([2, 2, 1, 1]): B[i][i] = Fr(l)
        B[0][1] = B[1][0] = Fr(-1); B[1][2] = B[2][1] = Fr(-1); B[2][3] = B[3][2] = Fr(-1, 2)
    elif typ == 'G':  # a1 short, a2 long
        B[0][0] = Fr(1); B[1][1] = Fr(3); B[0][1] = B[1][0] = Fr(-3, 2)
    return B

def ip(B, u, v):
    return sum(u[i] * B[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))

def posroots(B):
    m = len(B)
    simple = [tuple(int(i == j) for j in range(m)) for i in range(m)]
    roots = set(simple); layer = list(simple)
    while layer:
        new = []
        for b in layer:
            for i in range(m):
                ai = simple[i]
                # p = max p with b - p a_i a root
                p = 0
                while True:
                    c = tuple(b[j] - (p + 1) * ai[j] for j in range(m))
                    if c in roots: p += 1
                    else: break
                q = p - 2 * ip(B, b, ai) / B[i][i]
                if q > 0:
                    c = tuple(b[j] + ai[j] for j in range(m))
                    if c not in roots: roots.add(c); new.append(c)
        layer = new
    return sorted(roots, key=lambda r: (sum(r), r))

def pair_weight(B, lam, beta):  # (lambda, beta), lambda in fundamental-weight coordinates
    return sum(Fr(beta[i]) * lam[i] * B[i][i] / 2 for i in range(len(B)))

def weyl(B, pos, lam):
    m = len(B); rho = [Fr(1)] * m
    num = Fr(1); den = Fr(1)
    for b in pos:
        num *= pair_weight(B, [l + r for l, r in zip(lam, rho)], b)
        den *= pair_weight(B, rho, b)
    return num / den

def horo(typ, m, s, t):
    B = gram(typ, m); pos = posroots(B)
    n = sum(1 for b in pos if b[s] > 0 or b[t] > 0) + 1
    ws = [Fr(int(j == s)) for j in range(m)]; wt = [Fr(int(j == t)) for j in range(m)]
    h = [sum(weyl(B, pos, [a * x + (T - a) * y for x, y in zip(ws, wt)]) for a in range(T + 1)) for T in range(n + 4)]
    def P(T):
        tot = Fr(0)
        for a in range(n + 1):
            term = h[a]
            for b in range(n + 1):
                if b != a: term *= Fr(T - b, a - b)
            tot += term
        return tot
    assert all(P(T) == h[T] for T in range(n + 1, n + 4)), "Hilbert function not polynomial of degree n"
    idx = [i for i in range(1, n + 2) if all(P(T) == (-1) ** n * P(-i - T) for T in range(-n - 2, n + 2))]
    return n, h[1], idx

def homog(typ, m, s):
    B = gram(typ, m); pos = posroots(B)
    rad = [b for b in pos if b[s] > 0]
    n = len(rad)
    tot = [sum(b[j] for b in rad) for j in range(m)]
    i = 2 * ip(B, tot, [int(j == s) for j in range(m)]) / B[s][s]
    return n, i

print("(a) Pasquier horospherical (G, w_s, w_t), nodes numbered from 1 (Bourbaki):")
cases = [('B', m, m - 2, m - 1) for m in (3, 4, 5, 6)] + [('B', 3, 0, 2)] + \
        [('C', m, i, i + 1) for m in (2, 3, 4, 5) for i in range(m - 1)] + [('F', 4, 1, 2), ('G', 2, 0, 1)]
for typ, m, s, t in cases:
    n, h1, idx = horo(typ, m, s, t)
    i = idx[0]
    print(f"  ({typ}{m},w{s+1},w{t+1}): n={n} h0(O(1))={h1} index={idx} coindex={n+1-i} kappa={2*i-n-2}")
print("(b) homogeneous of coindex 4:")
for name, typ, m, s in [("G(3,6)=A5/P3", 'A', 5, 2), ("G(2,7)=A6/P2", 'A', 6, 1), ("OG(2,7)=B3/P2", 'B', 3, 1)]:
    n, i = homog(typ, m, s)
    print(f"  {name}: n={n} index={i} coindex={n+1-i} kappa={2*i-n-2}")
