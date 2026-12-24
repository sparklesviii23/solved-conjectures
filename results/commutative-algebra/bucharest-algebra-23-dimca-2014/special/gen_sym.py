# Targeted hypersurfaces with small mdr (a nonzero syzygy of degree 1 = a linear vector field killing f).
# Family TOR: f is a sum of weight-0 monomials for a torus weight vector w (vector field sum w_i x_i d/dx_i).
# Family NIL: f in the kernel of a nilpotent linear derivation D (unipotent group action).
# Usage: python gen_sym.py SEED COUNT N CHARP > file.sing   (N = projective dimension n)
import sys, random, itertools
import sympy as sp
seed, count, n, ch = map(int, sys.argv[1:5])
DMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 3
DMAX = int(sys.argv[6]) if len(sys.argv) > 6 else None
WB = int(sys.argv[7]) if len(sys.argv) > 7 else 3
random.seed(seed)
names = 'xyzwuv'[:n + 1]
X = sp.symbols(' '.join(names))

def monos(d):
    for e in itertools.product(range(d + 1), repeat=n + 1):
        if sum(e) == d:
            yield e

def mono_str(e):
    s = '*'.join(f'{names[i]}^{k}' for i, k in enumerate(e) if k > 0)
    return s if s else '1'

def tor_case(d):
    while True:
        w = [random.randint(-WB, WB) for _ in range(n + 1)]
        if len(set(w)) > 1:
            break
    ms = [e for e in monos(d) if sum(a * b for a, b in zip(w, e)) == 0]
    if len(ms) < n + 1:
        return None
    k = len(ms) if random.random() < 0.5 else random.randint(n + 1, len(ms))
    ms = random.sample(ms, k)
    f = '+'.join(f'{random.randint(1, 30000)}*{mono_str(e)}' for e in ms)
    return f'TOR_w{"_".join(map(str, w))}', f

NILS = {3: [[(1, 0)], [(1, 0), (2, 1)], [(1, 0), (2, 1), (3, 2)], [(1, 0), (3, 2)]],
        4: [[(1, 0)], [(1, 0), (2, 1)], [(1, 0), (2, 1), (3, 2)], [(1, 0), (3, 2)], [(1, 0), (2, 1), (3, 2), (4, 3)], [(1, 0), (2, 1), (4, 3)]],
        5: [[(1, 0), (2, 1)], [(1, 0), (3, 2), (5, 4)]]}
kercache = {}
def nil_kernel(d, D):
    key = (d, tuple(D))
    if key in kercache:
        return kercache[key]
    # D = sum over (i,j) of x_j * d/dx_i  (maps x_i -> x_j): nilpotent for the chains above
    ms = list(monos(d))
    polys = [sp.prod([X[i] ** e[i] for i in range(n + 1)]) for e in ms]
    def Dp(p):
        return sp.expand(sum(X[j] * sp.diff(p, X[i]) for i, j in D))
    images = [sp.Poly(Dp(p), *X) for p in polys]
    tgt = sorted({m for P in images for m in P.monoms()})
    if not tgt:
        kercache[key] = [dict(zip(ms, [1 if a == b else 0 for b in ms])) for a in ms]
        return kercache[key]
    idx = {m: i for i, m in enumerate(tgt)}
    Mx = sp.zeros(len(tgt), len(ms))
    for c, P in enumerate(images):
        for m, co in zip(P.monoms(), P.coeffs()):
            Mx[idx[m], c] = co
    basis = Mx.nullspace()
    out = []
    for v in basis:
        den = sp.ilcm(*[sp.fraction(x)[1] for x in v])
        out.append({ms[i]: int(v[i] * den) for i in range(len(ms)) if v[i] != 0})
    kercache[key] = out
    return out

def nil_case(d):
    D = random.choice(NILS[n])
    B = nil_kernel(d, D)
    if len(B) < 2:
        return None
    co = {}
    for b in B:
        c = random.randint(-30000, 30000)
        for e, v in b.items():
            co[e] = co.get(e, 0) + c * v
    f = '+'.join(f'({v})*{mono_str(e)}' for e, v in co.items() if v != 0)
    tag = '_'.join(f'{a}{b}' for a, b in D)
    return f'NIL_{tag}', f

dmax = DMAX or {3: 7, 4: 5, 5: 3}[n]
print('LIB "ana.lib";')
print(f'ring r = {ch},({",".join(names)}),dp;')
made = 0
while made < count:
    d = random.randint(DMIN, dmax)
    c = tor_case(d) if random.random() < 0.5 else nil_case(d)
    if c is None or not c[1]:
        continue
    name, f = c
    print(f'poly f = {f}; ana(f,{n},{d},"{name}_{made}");')
    made += 1
print('quit;')
