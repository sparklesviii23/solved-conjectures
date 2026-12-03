"""Independent re-derivation of rank J(Q) <= 2 for X: v^3 = u^5 + 2.

lambda = 1 - zeta_3 descent over F = Q(zeta), E = K F, K = Q(alpha), alpha^5 = 2.
Written from scratch; shares no code with rank_descent.py / rank_local.py.

Steps
 1. h_K = 1 (Minkowski bound < 14, explicit generators); e, f units spanning O_K^x / cubes.
 2. Cl(E)[3] = 0 WITHOUT a relation certificate:
      plus part  = Cl(K)[3] = 0;
      minus part: by Kummer reflection, a nonzero minus class gives x in K^x, x O_E = I^3,
      E(x^(1/3))/E unramified.  h_K = 1 forces x = unit*cube, so x in <e,f>; we check
      no nontrivial e^i f^k is 3-primary (x^(q-1) == 1 mod pi^3) at both primes over 3.
 3. Four norm-kernel units of E, independent mod cubes (cubic characters).
 4. Local image at 3 (dim 5 by Schaefer's formula: 1 + 4) from explicit local points;
    joint span with global units; Sel <= 4 + 5 - span... = 9 - span.
"""
import itertools
from fractions import Fraction

# ---------------- K = Q(alpha), alpha^5 = 2 ----------------
def kmul(a, b):
    r = [0] * 9
    for i in range(5):
        for j in range(5):
            r[i + j] += a[i] * b[j]
    return [r[i] + 2 * r[i + 5] if i + 5 < 9 else r[i] for i in range(5)]

def det(M):
    M = [[Fraction(x) for x in row] for row in M]
    n = len(M); d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return 0
        if p != c:
            M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n):
                M[r][k] -= f * M[c][k]
    return int(d)

def knorm(a):
    cols = []
    basis = [[1 if i == j else 0 for i in range(5)] for j in range(5)]
    for bvec in basis:
        cols.append(kmul(a, bvec))
    return det([[cols[j][i] for j in range(5)] for i in range(5)])

e = [-1, 1, 0, 0, 0]
f = [1, 1, 0, 1, 0]
print("== 1. K arithmetic")
gens = {"alpha": [0, 1, 0, 0, 0], "1+alpha": [1, 1, 0, 0, 0], "alpha-2": [-2, 1, 0, 0, 0],
        "1+a+a^2": [1, 1, 1, 0, 0], "1+a+a^2+a^4": [1, 1, 1, 0, 1]}
for k, v in gens.items():
    print(f"   N({k}) = {knorm(v)}")
import math
mink = (4 / math.pi) ** 2 * math.factorial(5) / 5 ** 5 * math.sqrt(50000)
print(f"   Minkowski bound {mink:.3f}; N(e)={knorm(e)}, N(f)={knorm(f)}")
assert knorm(gens["alpha"]) == 2 and abs(knorm(gens["1+alpha"])) == 3
assert abs(knorm(gens["alpha-2"])) == 30 and abs(knorm(gens["1+a+a^2"])) == 7
assert abs(knorm(gens["1+a+a^2+a^4"])) == 13 and mink < 14
assert abs(knorm(e)) == 1 and abs(knorm(f)) == 1
# 11: 2 not a fifth power mod 11 (no degree-one prime); unique roots mod 3,7,13
assert all(pow(x, 5, 11) != 2 for x in range(11))
for p in (3, 7, 13):
    assert sum(1 for x in range(p) if pow(x, 5, p) == 2 % p) == 1

def peval(a, x, p):
    return sum(c * pow(x, i, p) for i, c in enumerate(a)) % p

def cube_char_K(a, p, r, w):
    t = pow(peval(a, r, p), (p - 1) // 3, p)
    return {1: 0, w: 1, w * w % p: 2}[t]

def prim_cuberoot(p):
    for g in range(2, p):
        w = pow(g, (p - 1) // 3, p)
        if w != 1:
            return w

# e,f independent mod cubes
rows = []
for p in (7, 13, 19, 31, 37, 43):
    w = prim_cuberoot(p)
    for r in range(p):
        if pow(r, 5, p) == 2 % p:
            rows.append((cube_char_K(e, p, r, w), cube_char_K(f, p, r, w)))
def rank3(vecs):
    vecs = [list(v) for v in vecs]; rk = 0
    ncol = len(vecs[0]) if vecs else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(vecs)) if vecs[i][c] % 3), None)
        if piv is None:
            continue
        vecs[rk], vecs[piv] = vecs[piv], vecs[rk]
        inv = 1 if vecs[rk][c] % 3 == 1 else 2
        vecs[rk] = [x * inv % 3 for x in vecs[rk]]
        for i in range(len(vecs)):
            if i != rk and vecs[i][c] % 3:
                m = vecs[i][c]
                vecs[i] = [(x - m * y) % 3 for x, y in zip(vecs[i], vecs[rk])]
        rk += 1
    return rk
assert rank3(rows) == 2
print("   h_K = 1; e, f independent mod cubes => O_K^x/cubes = <e,f> (unit rank 2, torsion +-1)")

# ---------------- local rings at 3, mod 9 ----------------
# O1 = Z[zeta]/9 : (a,b) = a + b zeta ; O2 = Z[zeta][w]/(Phi5)/9 : 4x2 array
MOD = 9
def z_mul(x, y):  # Z[zeta]
    a, b = x; c, d = y
    return ((a * c - b * d), (a * d + b * c - b * d))

def o2_mul(x, y):
    # x[i] = (a,b) coefficient of w^i, i=0..3
    acc = [(0, 0)] * 5
    for i in range(4):
        for j in range(4):
            pr = z_mul(x[i], y[j])
            k = (i + j) % 5
            acc[k] = (acc[k][0] + pr[0], acc[k][1] + pr[1])
    # w^4 = -(1+w+w^2+w^3)
    a4 = acc[4]
    return [((acc[i][0] - a4[0]) % MOD, (acc[i][1] - a4[1]) % MOD) for i in range(4)]

def o2_pow(x, n):
    r = [(1, 0), (0, 0), (0, 0), (0, 0)]
    while n:
        if n & 1:
            r = o2_mul(r, x)
        x = o2_mul(x, x); n >>= 1
    return r

def o2_const(z):
    return [(z[0] % MOD, z[1] % MOD), (0, 0), (0, 0), (0, 0)]

def o2_add(x, y):
    return [((a[0] + b[0]) % MOD, (a[1] + b[1]) % MOD) for a, b in zip(x, y)]

def o2_frob(x):  # w -> w^3, fixes zeta
    acc = [(0, 0)] * 5
    for i in range(4):
        k = (3 * i) % 5
        acc[k] = ((acc[k][0] + x[i][0]), (acc[k][1] + x[i][1]))
    a4 = acc[4]
    return [((acc[i][0] - a4[0]) % MOD, (acc[i][1] - a4[1]) % MOD) for i in range(4)]

ONE = o2_const((1, 0))
T5 = next(t for t in range(9) if pow(t, 5, 9) == 2)  # 5th root of 2 in Z_3 mod 9
assert T5 == 5
W = [(0, 0), (1, 0), (0, 0), (0, 0)]
TW = [(0, 0), (T5, 0), (0, 0), (0, 0)]

def K_to_O2(a, zcoef=(1, 0)):
    """alpha -> t*w ; returns element of O2"""
    r = [(0, 0)] * 4
    pw = ONE
    for c in a:
        r = o2_add(r, [((c * q[0]) % MOD, (c * q[1]) % MOD) for q in pw])
        pw = o2_mul(pw, TW)
    return r

def E_to_O2(A, B):
    zeta = o2_const((0, 1))
    return o2_add(K_to_O2(A), o2_mul(zeta, K_to_O2(B)))

def K_to_O1(a):
    return sum(c * pow(T5, i, MOD) for i, c in enumerate(a)) % MOD

def is_one_mod_pi3_O2(y):
    # y == 1 mod 3*pi  <=>  y-1 = 3z, z == 0 mod pi  (z0+z1 == 0 mod 3 coefficientwise)
    d = [((y[i][0] - (1 if i == 0 else 0)) % 9, y[i][1] % 9) for i in range(4)]
    if any(a % 3 or b % 3 for a, b in d):
        return False
    return all(((a // 3) + (b // 3)) % 3 == 0 for a, b in d)

# brute-force the cube subgroup H of U^(1) mod pi^4 (= mod 9) in O2
PI = o2_const((-1, 1))
H = set()
for cs in itertools.product(range(3), repeat=4):
    a = [(c, 0) for c in cs]
    H.add(tuple(o2_pow(o2_add(ONE, o2_mul(PI, a)), 3)))
# also general a (with zeta parts and higher digits) must land in H
import random
random.seed(1)
for _ in range(300):
    a = [(random.randrange(9), random.randrange(9)) for _ in range(4)]
    assert tuple(o2_pow(o2_add(ONE, o2_mul(PI, a)), 3)) in H
assert len(H) == 27
TEICH = 80  # |F_81^x|

def loc2(y):
    """class of a unit of component 2, as an element of U^(1) mod 9 (x^80; 80 = 2 mod 3)."""
    return tuple(o2_pow(y, TEICH))

print("== 2. Cl(E)[3] = 0 via reflection")
def ek_pow(i, k):
    x = [1, 0, 0, 0, 0]
    for _ in range(i):
        x = kmul(x, e)
    for _ in range(k):
        x = kmul(x, f)
    return x
for i in range(3):
    for k in range(3):
        if (i, k) == (0, 0):
            continue
        x = ek_pow(i, k)
        c1 = K_to_O1(x)
        unram1 = (c1 * c1) % 9 == 1           # component Q_3(zeta): x^2 == 1 mod 3pi  <=> mod 9 in Z_3
        unram2 = is_one_mod_pi3_O2(o2_pow(K_to_O2(x), TEICH))
        print(f"   e^{i} f^{k}: unramified at pi1={unram1}, pi2={unram2}")
        assert not (unram1 and unram2), "3-primary unit found: minus class group may be nonzero"
print("   no nontrivial e^i f^k is 3-primary => Cl(E)[3]^- = 0; with Cl(K)=1 => Cl(E)[3] = 0")

# ---------------- E units ----------------
print("== 3. norm-kernel units of E")
def e_norm_EK(A, B):  # A^2 - AB + B^2 in K
    AA = kmul(A, A); AB = kmul(A, B); BB = kmul(B, B)
    return [x - y + z for x, y, z in zip(AA, AB, BB)]

def e_norm_EF(A, B):
    """N_{E/F}(A + zeta B) in Z[zeta] via Leibniz on 5x5 matrix over Z[zeta]."""
    basis = [[1 if i == j else 0 for i in range(5)] for j in range(5)]
    cols = []
    for bvec in basis:
        ca = kmul(A, bvec); cb = kmul(B, bvec)
        cols.append([(ca[i], cb[i]) for i in range(5)])
    M = [[cols[j][i] for j in range(5)] for i in range(5)]
    tot = (0, 0)
    for perm in itertools.permutations(range(5)):
        sgn = 1
        for i in range(5):
            for j in range(i + 1, 5):
                if perm[i] > perm[j]:
                    sgn = -sgn
        pr = (sgn, 0)
        for i in range(5):
            pr = z_mul(pr, M[i][perm[i]])
        tot = (tot[0] + pr[0], tot[1] + pr[1])
    return tot

ZETA_POW = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}
def E_char_primes(n):
    out = []
    p = 7
    while len(out) < n:
        p += 6
        if any(p % q == 0 for q in range(2, int(p ** 0.5) + 1)):
            continue
        roots = [r for r in range(p) if pow(r, 5, p) == 2 % p]
        w = prim_cuberoot(p)
        for r in roots:
            for wz in (w, w * w % p):
                out.append((p, r, wz, w))
    return out
CPE = E_char_primes(40)
def e_char(A, B):
    v = []
    for p, r, wz, w in CPE:
        val = (peval(A, r, p) + wz * peval(B, r, p)) % p
        t = pow(val, (p - 1) // 3, p)
        v.append({1: 0, w: 1, w * w % p: 2}[t])
    return v

def e_mul(x, y):
    A, B = x; C, D = y
    AC, BD, AD, BC = kmul(A, C), kmul(B, D), kmul(A, D), kmul(B, C)
    return ([a - b for a, b in zip(AC, BD)], [a + b - c for a, b, c in zip(AD, BC, BD)])

Z0 = [0, 0, 0, 0, 0]
units = [(e, Z0), (f, Z0)]
chars = [e_char(e, Z0), e_char(f, Z0)]
zeta_char = e_char(Z0, [1, 0, 0, 0, 0])
assert rank3(chars + [zeta_char]) == 3
found = 0
for co in itertools.product((-1, 0, 1), repeat=10):
    A, B = list(co[:5]), list(co[5:])
    if not any(B):
        continue
    if abs(knorm(e_norm_EK(A, B))) != 1:
        continue
    nef = e_norm_EF(A, B)
    # nef = +-zeta^j ; normalise by zeta^(-l), l = 2j mod 3
    j = next(j for j in range(3) for s in (1, -1) if nef == (s * ZETA_POW[j][0], s * ZETA_POW[j][1]))
    l = (2 * j) % 3
    x = (A, B)
    for _ in range((3 - l) % 3):  # multiply by zeta^(-l) = zeta^(3-l)
        x = e_mul(x, (Z0, [1, 0, 0, 0, 0]))
    n2 = e_norm_EF(*x)
    assert n2 in ((1, 0), (-1, 0)), n2
    ch = e_char(*x)
    if rank3(chars + [ch]) > len(chars):
        units.append(x); chars.append(ch)
        print(f"   unit {x}  N_E/F = {n2}")
        if len(units) == 4:
            break
assert len(units) == 4 and rank3(chars + [zeta_char]) == 5
print("   4 norm-kernel units independent mod cubes (with zeta: rank 5 = unit rank 4 + 1)")

# ---------------- local image at 3 ----------------
print("== 4. local image at 3 and Selmer bound")
def span_dim(ys):
    m = len(ys)
    pows = [[tuple(ONE), y, tuple(o2_mul(list(y), list(y)))] for y in ys]
    rel = 0
    for c in itertools.product(range(3), repeat=m):
        z = ONE
        for i, ci in enumerate(c):
            if ci:
                z = o2_mul(z, list(pows[i][ci]))
        if tuple(z) in H:
            rel += 1
    r = round(math.log(rel, 3))
    assert 3 ** r == rel
    return m - r

glob = [loc2(E_to_O2(*u)) for u in units]

def point_image_deg1(b):
    """b in Z_3[zeta] mod 9 (pair). u = (b^3-2)^(1/5) in Z_3[zeta]; image u + alpha."""
    bb = o2_const(b)
    c = o2_add(o2_pow(bb, 3), o2_const((-2, 0)))
    assert (c[0][0] % 3, c[0][1] % 3) != (0, 0) and ((c[0][0] + c[0][1]) % 3) != 0  # unit
    u = o2_pow(c, pow(5, -1, 54))
    assert o2_pow(u, 5) == c
    return o2_add(u, TW)

ETA = o2_add(W, [(0, 0), (0, 0), (0, 0), (0, 0)])
ETA = o2_add(ETA, o2_pow(W, 4))  # eta = w + w^-1

def point_image_deg2(bq):
    """bq in Z_3[eta,zeta] (element of O2). u = 5th root in Z_3[eta,zeta]; image N(u + alpha)."""
    c = o2_add(o2_pow(bq, 3), o2_const((-2, 0)))
    u = o2_pow(c, pow(5, -1, 5832))
    assert o2_pow(u, 5) == c
    assert o2_frob(o2_frob(u)) == u      # u lies in the quadratic subring
    return o2_mul(o2_add(u, TW), o2_add(o2_frob(u), TW))

cands = []
for b0 in range(9):
    for b1 in range(9):
        bb = o2_const((b0, b1))
        c = o2_add(o2_pow(bb, 3), o2_const((-2, 0)))
        if (c[0][0] + c[0][1]) % 3 == 0:   # residue (zeta=1) zero -> not a unit
            continue
        cands.append(("deg1", (b0, b1), point_image_deg1((b0, b1))))
for s0, s1 in itertools.product(range(3), repeat=2):
    for k0, k1 in itertools.product(range(3), repeat=2):
        # bq = s0 + s1 eta + (k0 + k1 eta) pi
        base = o2_add(o2_const((s0, 0)), [((s1 * q[0]) % 9, (s1 * q[1]) % 9) for q in ETA])
        hi = o2_add(o2_const((k0, 0)), [((k1 * q[0]) % 9, (k1 * q[1]) % 9) for q in ETA])
        bq = o2_add(base, o2_mul(PI, hi))
        if o2_frob(o2_frob(bq)) != bq:
            continue
        c = o2_add(o2_pow(bq, 3), o2_const((-2, 0)))
        if all((q[0] + q[1]) % 3 == 0 for q in c):
            continue
        try:
            cands.append(("deg2", (s0, s1, k0, k1), point_image_deg2(bq)))
        except AssertionError:
            pass

local = []
for kind, par, img in cands:
    y = loc2(img)
    if span_dim(local + [y]) > len(local):
        local.append(y)
        print(f"   local generator from {kind} point b={par}")
    if len(local) == 5:
        break
dl = span_dim(local)
dg = span_dim(glob)
dj = span_dim(glob + local)
print(f"   dim global-unit image = {dg}, dim local image = {dl} (Schaefer: 5), joint span = {dj}")
assert dl == 5
sel = (len(glob) - dg) + (dg + dl - dj)
print(f"   Sel^lambda(J/F) <= {sel}   =>   rank J(Q) <= {sel}")
# consistency: images of P and D1 lie in the local image
for name, x in (("P (e)", (e, Z0)), ("D1 (1+a^2-a^3)", ([1, 0, 1, -1, 0], Z0))):
    y = loc2(E_to_O2(*x))
    print(f"   {name}: in local image = {span_dim(local + [y]) == 5}")
