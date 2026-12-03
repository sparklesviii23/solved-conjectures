"""Replay: second generator of J(Q) and 2-adic Chabauty on the dyadic disk.

X : v^3 = u^5 + 2, J its Jacobian (genus 4).  Run:  python3 replay-disk-chabauty.py

1. Exact identity (1+u+u^2)^3 + (u^5+2) = (u^3+u^2+1)(u^3+3u^2+3u+3).
   So g = v + 1 + u + u^2 cuts out the rational cubic divisor
   D1 = {u^3+u^2+1 = 0, v = -(1+u+u^2)};  G2 = D1 - 3*inf.
2. Descent image of G2 in K^x/K^x3 (K = Q(alpha), alpha^5 = 2) is
   -r(-alpha) = 1 + alpha^2 - alpha^3.  A cubic character with chi(e) trivial,
   chi(image) nontrivial shows image not in <e>, e = alpha - 1 = image of P - inf.
3. 2-adic logs of G1 = P - inf and G2 (points of D1 lie over Q_8, |s| = 1, inside
   the infinity residue disk of the good model over Q_2(2^(1/15))).
4. Annihilating differential with zero s^2 coefficient; Strassmann on s in 2Z_2.
Uses rank J(Q) <= 2 from rank-and-disk.md (lambda = 1 - zeta_3 descent).
"""
from fractions import Fraction
import disk_chabauty_core as C
from disk_chabauty_core import Q2, NS, COEF, K

def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r

def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

# 1. identity (coefficients low -> high)
A = [1, 1, 1]
lhs = padd(pmul(pmul(A, A), A), [2, 0, 0, 0, 0, 1])
rhs = pmul([1, 0, 1, 1], [3, 3, 3, 1])
assert lhs == rhs, (lhs, rhs)
print("1. factorisation identity: OK", lhs)

# 2. cubic character separating image(G2) from <e>
def find_char():
    for p in range(7, 2000):
        if p % 3 != 1 or any(p % q == 0 for q in range(2, int(p ** 0.5) + 1)):
            continue
        for a in range(p):
            if pow(a, 5, p) != 2:
                continue
            ch = lambda x: pow(x % p, (p - 1) // 3, p)
            e = ch(a - 1)
            img = ch(1 + a * a - a ** 3)
            if (a - 1) % p and (1 + a * a - a ** 3) % p and e == 1 and img != 1:
                return p, a
    return None
p, a = find_char()
print(f"2. prime p={p}, alpha->{a}: chi(e)=1, chi(image G2)!=1  => image(G2) not in <e>: OK")

# 3. logs
L1 = C.H_rational(Fraction(-1))
s = C.z8cuberoot(C.z8inv([0, 1, 0]))
s15 = C.z8pow(s, 15)
w = C.z8cuberoot([(1 + 2 * s15[0]) % C.MOD, 2 * s15[1] % C.MOD, 2 * s15[2] % C.MOD])
assert C.z8mul(C.z8pow(C.z8inv(s), 5), w) == [C.MOD - 1] * 3, "branch of v on D1"
L2 = C.H_trace_z8(s)
print("3. v(log G1) n=1,2,4,7:", [x.v for x in L1], " v(log G2):", [x.v for x in L2])
det = L1[0] * L2[1] - L1[1] * L2[0]
print("   2x2 minor (n=1,2) valuation:", det.v, "(finite => G1, G2 independent)")

# 4. annihilator with c2 = 0
Z = Q2(10 ** 9, 0)
basis = []
for col in (2, 3):
    r1, r2 = -L1[col], -L2[col]
    c1 = (r1 * L2[1] - L1[1] * r2) / det
    c2 = (L1[0] * r2 - r1 * L2[0]) / det
    basis.append({1: c1, 2: c2, 4: Q2(0, 1) if col == 2 else Z, 7: Q2(0, 1) if col == 3 else Z})
x, y = basis[1][2], -basis[0][2]
c = {n: x * basis[0][n] + y * basis[1][n] for n in NS}
assert c[2].iszero()
for L in (L1, L2):
    chk = Z
    for i, n in enumerate(NS):
        chk = chk + c[n] * L[i]
    assert chk.v > 300, chk.v
co = {}
for n in NS:
    if c[n].iszero():
        continue
    for k in range(K):
        m = n + 15 * k
        co[m] = co.get(m, Z) + c[n] * COEF[(n, k)]
vals = {m: co[m].v + m for m in co if not co[m].iszero()}  # v(a_m 2^m), s = 2t
mn = min(vals.values())
Nidx = max(m for m in vals if vals[m] == mn)
print("4. F(s)=sum c_n H_n(s), terms m: v(a_m)+m ->", {m: vals[m] for m in sorted(vals) if m <= 40})
print("   Strassmann index on v(s)>=1:", Nidx)
# tail bound: for k>=1, v(c_n)+k-log2(n+15k)+n+15k > mn holds since v(c_n) >= -4
assert min(cv.v for cv in c.values() if not cv.iszero()) >= -4
assert Nidx == 1
print("=> only s=0 (the point at infinity) in the disk: no rational point with v_2(u) <= -3.")
print("=> no odd A, C with A^5 + 2^(15j+1) = C^3, j >= 1 (given rank J(Q) <= 2).")
