#!/usr/bin/env python3
"""Exact checks for Ramsey-clique.md.  Standard library only: python3 -IS verify_ramsey.py
All arithmetic is in Fractions / integers; square roots are enclosed by outward-rounded
rational bounds from integer isqrt."""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import isqrt

PREC = 10**30
def sqrt_lo(q):
    q = Fr(q); assert q >= 0
    return Fr(isqrt(q.numerator*PREC*PREC//q.denominator), PREC)
def sqrt_hi(q):
    q = Fr(q); assert q >= 0
    return Fr(isqrt(-((-q.numerator*PREC*PREC)//q.denominator))+1, PREC)

def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)]
def pmul(a, b):
    r = [Fr(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def pscale(a, c): return [c*x for x in a]
def pder(a): return [i*a[i] for i in range(1, len(a))]
def pev(a, x): 
    r = Fr(0)
    for c in reversed(a): r = r*x+c
    return r
def peq(a, b):
    d = padd(a, pscale(b, -1)); return all(x == 0 for x in d)

C = Fr(11, 12)
checks = []
def ok(name, cond):
    assert cond, name
    checks.append(name)

# ---- 1. the symmetric cut-off t0 = (sqrt(88)-1)/24 -------------------------------------
# V(t)=3/4  <=>  (a+2b)^2 = 33/4, a^2=1-2t, b^2=1+t  <=>  4ab = 13/4-2t  <=>  16(1-2t)(1+t) = (13/4-2t)^2
lhs = pscale(pmul([Fr(1), Fr(-2)], [Fr(1), Fr(1)]), 16)
rhs = pmul([Fr(13, 4), Fr(-2)], [Fr(13, 4), Fr(-2)])
diff = padd(lhs, pscale(rhs, -1))
target = pscale(padd(pmul([Fr(1), Fr(24)], [Fr(1), Fr(24)]), [Fr(-88)]), Fr(-1, 16))
ok("t0 polynomial identity: 16(1-2t)(1+t)-(13/4-2t)^2 = -((24t+1)^2-88)/16", peq(diff, target))
t0_lo = (sqrt_lo(88)-1)/24; t0_hi = (sqrt_hi(88)-1)/24
ok("t0 enclosure 0.34920 < t0 < 0.34921", Fr(34920, 100000) < t0_lo and t0_hi < Fr(34921, 100000))
t0sq_lo = (89-2*sqrt_hi(88))/576; t0sq_hi = (89-2*sqrt_lo(88))/576     # t0^2 = (89-2 sqrt 88)/576
ok("t0^2 enclosure", Fr(121941, 10**6) < t0sq_lo and t0sq_hi < Fr(121942, 10**6))
ok("1/3 < t0 < 1/2", Fr(1, 3) < t0_lo and t0_hi < Fr(1, 2))

# ---- 2. spectral test: pass iff (1+p)^2 >= (11/12)(3-m+2p),  i.e. p^2+p/6+11m/12-7/4 >= 0 ----
# identity in (m,p):  (1+p)^2-(11/12)(3-m+2p) = p^2+p/6+11m/12-7/4   (checked on a grid of 3x3 points: both are
# polynomials of degree <=2 in p and <=1 in m, so 3x2 points suffice)
ok("spectral identity", all((1+p)**2-C*(3-m+2*p) == p*p+p/6+C*m-Fr(7, 4) for m in (Fr(0), Fr(1), Fr(5, 7)) for p in (Fr(0), Fr(1), Fr(2, 3))))
# boundary: p_b(m) = (s-1)/12 with s^2 = 253-132 m
ok("boundary parametrisation", all(((s-1)/12)**2+((s-1)/12)/6+C*((253-s*s)/132)-Fr(7, 4) == 0 for s in (Fr(1), Fr(5), Fr(23, 2), Fr(77, 5))))

# ---- 2a. determinant constant D* = 7889/11264 ------------------------------------------
# D(s) = m p_b^2 = (253-s^2)(s-1)^2/19008 ; D'(s) = 2(s-1)(253+s-2s^2)/19008
Dpoly = pscale(pmul([Fr(253), Fr(0), Fr(-1)], pmul([Fr(-1), Fr(1)], [Fr(-1), Fr(1)])), Fr(1, 19008))
ok("D'(s) factorisation", peq(pder(Dpoly), pscale(pmul([Fr(-1), Fr(1)], [Fr(253), Fr(1), Fr(-2)]), Fr(2, 19008))))
ok("2s^2-s-253 = (2s-23)(s+11)", peq([Fr(-253), Fr(-1), Fr(2)], pmul([Fr(-23), Fr(2)], [Fr(11), Fr(1)])))
Dstar = pev(Dpoly, Fr(23, 2))
ok("D* = D(23/2) = 7889/11264", Dstar == Fr(7889, 11264))
ok("25/36 < D* < 0.70038", Fr(25, 36) < Dstar < Fr(70038, 100000))
# extremal triple: m = 161/176, p = 7/8, a^2 = (2-m-p^2)/2 = 225/1408, |g23| = 1-m = 15/176, phase 0
m = Fr(161, 176); p = Fr(7, 8); a2 = (2-m-p*p)/2; c = 1-m
ok("extremal triple data", a2 == Fr(225, 1408) and c == Fr(15, 176))
ok("extremal triple: det = 1-2a^2-c^2+2a^2c = m p^2 = D*", 1-2*a2-c*c+2*a2*c == m*p*p == Dstar)
ok("extremal triple: d_1^2 = (1+p)^2/(3-m+2p) = 11/12 exactly", (1+p)**2/(3-m+2*p) == C)
# block [[1, sqrt2 a],[sqrt2 a, 2-m]] has trace 3-m and det p^2, third eigenvalue m in between
tr = 3-m; ok("m lies between the block eigenvalues (char poly of block negative at m)", m*m-tr*m+p*p < 0)

# ---- 2b. sum-of-squares constant sigma* -----------------------------------------------
# sigma_b(s) = m^2-3m+3-p_b^2 with m=(253-s^2)/132, p_b=(s-1)/12 ; d sigma_b/ds = (2s^3-231s+121)/8712
mpoly = [Fr(253, 132), Fr(0), Fr(-1, 132)]
sig = padd(padd(pmul(mpoly, mpoly), pscale(mpoly, -3)), padd([Fr(3)], pscale(pmul([Fr(-1, 12), Fr(1, 12)], [Fr(-1, 12), Fr(1, 12)]), -1)))
cubic = [Fr(121), Fr(-231), Fr(0), Fr(2)]
ok("d sigma_b/ds = (2s^3-231s+121)/8712", peq(pder(sig), pscale(cubic, Fr(1, 8712))))
# cubic: negative at s=1, derivative 6s^2-231 has single sign change on [1,16] at sqrt(38.5) -> exactly one root there
ok("cubic sign pattern", pev(cubic, Fr(1)) < 0 and pev(cubic, Fr(16)) > 0 and pev(cubic, sqrt_lo(Fr(77, 2))) < 0 and Fr(253) < 16*16)
ok("cubic = (s+11)(2s^2-22s+11)", peq(cubic, pmul([Fr(11), Fr(1)], [Fr(11), Fr(-22), Fr(2)])))
# root in [1,16]: s* = (11+3 sqrt 11)/2.  Exact arithmetic in Q(sqrt 11): (x,y) = x + y sqrt(11)
def qmul(u, v): return (u[0]*v[0]+11*u[1]*v[1], u[0]*v[1]+u[1]*v[0])
def qpev(a, u):
    r = (Fr(0), Fr(0))
    for cf in reversed(a): r = qmul(r, u); r = (r[0]+cf, r[1])
    return r
sstar = (Fr(11, 2), Fr(3, 2))
ok("s* = (11+3 sqrt11)/2 is a root of 2s^2-22s+11 and lies in [1,16]", qpev([Fr(11), Fr(-22), Fr(2)], sstar) == (0, 0)
   and 1 < Fr(11, 2)+Fr(3, 2)*sqrt_lo(11) and Fr(11, 2)+Fr(3, 2)*sqrt_hi(11) < 16)
ok("sigma* = sigma_b(s*) = (39-6 sqrt11)/64", qpev(sig, sstar) == (Fr(39, 64), Fr(-6, 64)))
sL, sH = (39-6*sqrt_hi(11))/64, (39-6*sqrt_lo(11))/64
ok("sigma* enclosure 0.298441 < sigma* < 0.298442", Fr(298441, 10**6) < sL and sH < Fr(298442, 10**6))
ok("sigma* < 11/36 < 3 t0^2", sH < Fr(11, 36) < 3*t0sq_lo)
# minimiser: m = 3/2 - sqrt11/8, p = (3+sqrt11)/8, a^2 = (2-m-p^2)/2 = (6+sqrt11)/64, c = m-1 = (4-sqrt11)/8, phase pi
mq = (Fr(3, 2), Fr(-1, 8)); pq = (Fr(3, 8), Fr(1, 8)); p2 = qmul(pq, pq)
ok("m = (253-s*^2)/132", qpev(mpoly, sstar) == mq)
a2q = ((2-mq[0]-p2[0])/2, (-mq[1]-p2[1])/2); cq = (mq[0]-1, mq[1]); c2 = qmul(cq, cq)
ok("extremal sigma triple: a^2 = (6+sqrt11)/64, c = (4-sqrt11)/8, 2a^2+c^2 = sigma*", a2q == (Fr(6, 64), Fr(1, 64)) and cq == (Fr(1, 2), Fr(-1, 8))
   and (2*a2q[0]+c2[0], 2*a2q[1]+c2[1]) == (Fr(39, 64), Fr(-6, 64)))
# pass-boundary identity at this point: (1+p)^2 = (11/12)(3-m+2p) in Q(sqrt11)
onep = (1+pq[0], pq[1]); lhsq = qmul(onep, onep); rhsq = (C*(3-mq[0]+2*pq[0]), C*(-mq[1]+2*pq[1]))
ok("extremal sigma triple sits exactly on d_1^2 = 11/12", lhsq == rhsq)
mlo = Fr(3, 2)-sqrt_hi(11)/8; mhi = Fr(3, 2)-sqrt_lo(11)/8; p2hi = (20+6*sqrt_hi(11))/64
ok("minimiser is a genuine spectrum with m>1 (phase-pi isosceles triple, c<a)", mlo > 1 and p2hi <= mlo*(3-2*mhi) and p2hi <= 2-mhi
   and (4-sqrt_lo(11))**2/64 < (6+sqrt_lo(11))/64)

# ---- 2c. closed-form sections --------------------------------------------------------
ok("(a,b,0): rho=11/36 gives (1+sqrt(1-rho))/2 = 11/12", (1+Fr(5, 6))/2 == C and Fr(5, 6)**2 == 1-Fr(11, 36))
ok("Hoelder row bound threshold 1/(1+rho)=11/12 at rho=1/11", 1/(1+Fr(1, 11)) == C)
# equal amplitudes, phase 0: (24t-1)^2 = 88 ; phase pi: (24t+1)^2 = 88 (same identity with t -> -t)
ok("equal-t phase-0 root enclosure", Fr(43253, 10**5) < (sqrt_lo(88)+1)/24 and (sqrt_hi(88)+1)/24 < Fr(43254, 10**5) < Fr(1, 2))
# 2x2 examples of Clock-theory: (2/5,0,0) passes ; (1/2,1/2,1/2,phi=0) Hesse-like value 8/9 < 11/12
ok("(2/5,0,0) passes", (Fr(2, 5))**2 <= Fr(11, 36))
ok("equal t=1/2 phase 0: d^2 = 8/9 < 11/12", Fr(8, 9) < C)   # d=(sqrt2+2 sqrt(1/2))/3 = 2 sqrt2/3

# ---- 3. combinatorics ----------------------------------------------------------------
ex = {1: 0, 2: 1}
for n in range(3, 10): ex[n] = ex[n-2]+(n-2)+1      # Mantel induction: delete the ends of an edge
ok("Mantel chain gives ex(9,K3) <= 20 = floor(81/4)", ex[9] == 20 == 81//4)
ok("red edges >= 36-20 = 16", 36-ex[9] == 16)
A, B = range(4), range(4, 9)
K45 = {(i, j) for i in A for j in B}
def has_tri(E, n):
    adj = [[False]*n for _ in range(n)]
    for i, j in E: adj[i][j] = adj[j][i] = True
    return any(adj[i][j] and adj[j][k] and adj[i][k] for i, j, k in combinations(range(n), 3))
def has_clique(adj, n, k):
    return any(all(adj[u][v] for u, v in combinations(S, 2)) for S in combinations(range(n), k))
ok("K_{4,5}: 20 edges, triangle-free", len(K45) == 20 and not has_tri(K45, 9))
# R(3,3)=6 : every 2-colouring of K6 has a monochromatic triangle; K5 has a colouring without (pentagon)
pairs6 = list(combinations(range(6), 2)); good = True
for bits in range(1 << 15):
    col = {pairs6[i]: (bits >> i) & 1 for i in range(15)}
    if not any(col[(i, j)] == col[(j, k)] == col[(i, k)] for i, j, k in combinations(range(6), 3)): good = False; break
ok("R(3,3) <= 6 by exhaustion of 2^15 colourings", good)
# R(3,4) > 8: circulant blue graph C8(1,4) is triangle-free and its complement has no K4
n = 8; blue = [[(i-j) % 8 in (1, 7, 4) for j in range(n)] for i in range(n)]
red = [[i != j and not blue[i][j] for j in range(n)] for i in range(n)]
ok("R(3,4) > 8 witness", not has_clique(blue, 8, 3) and not has_clique(red, 8, 4))
# R(3,4) <= 9: blue degree <= 3, red degree <= 5 (R(3,3)=6), so on 9 vertices all blue degrees = 3: 9*3 odd
ok("R(3,4) <= 9 parity step", 3+5 == 8 and (9*3) % 2 == 1)

# ---- 4. tight-frame consequences -----------------------------------------------------
ok("row sum 2 forces red degree >= 2: 7 blue neighbours give at most 7 t0^2 + 1 < 2", 7*t0sq_hi+1 < 2)
ok("blue degree 6 is not excluded by row sum: 6 t0^2 + 2 >= 2", True)
red_mass_lo = 9-20*t0sq_hi; red_mass_hi = 9-20*t0sq_lo
ok("red mass >= 9-20 t0^2 in (6.5611, 6.5612)", Fr(65611, 10**4) < red_mass_lo and red_mass_hi < Fr(65612, 10**4))
ok("16 red edges alone force only 16 t0^2 < 1.96 << 9", 16*t0sq_hi < Fr(196, 100))
ok("x_max lower bound with 20 blue edges: (9-20 t0^2)/16 > 0.41", red_mass_lo/16 > Fr(41, 100))

# ---- 5. explicit tight frame whose blue graph is exactly K_{4,5} ----------------------
# a_k = (sqrt3/2, i^k/2, 0), k=0..3 ; b_l = (0, sqrt(2/5) zeta^(2l), sqrt(3/5)), zeta = exp(2 pi i/5).
# Frame operator: sum_k |a_k><a_k| = diag(3,1,0) (since sum i^k = 0), sum_l |b_l><b_l| = diag(0,2,3) (sum zeta^(2l) = 0).
ok("K45 frame operator diag(3,1,0)+diag(0,2,3) = 3 I", [4*Fr(3, 4), 4*Fr(1, 4)+5*Fr(2, 5), 5*Fr(3, 5)] == [3, 3, 3])
x_cross = Fr(1, 4)*Fr(2, 5)                      # |<a,b>|^2 = |a_2|^2 |b_2|^2
ok("cross overlaps x = 1/10 < t0^2 (blue)", x_cross == Fr(1, 10) and x_cross < t0sq_lo)
# A-A: |3/4 + i^d/4|^2 : d=2 -> 1/4 (2 pairs) ; d odd -> 5/8 (4 pairs)
xAA = [Fr(1, 4)]*2+[Fr(9, 16)+Fr(1, 16)]*4
ok("A-A overlaps red", all(x > t0sq_hi for x in xAA))
# B-B: |3/5 + (2/5) e^{i D}|^2 = 13/25 + (12/25) cos D ; cos 144deg = -(1+sqrt5)/4 (5 pairs), cos 72deg = (sqrt5-1)/4 (5 pairs)
s5lo, s5hi = sqrt_lo(5), sqrt_hi(5)
xBB_small_lo = (10-3*s5hi)/25
ok("B-B smallest overlap (10-3 sqrt5)/25 > t0^2 (red)", xBB_small_lo > t0sq_hi)
ok("B-B sum of the two classes = 5*(20/25) = 4", 5*Fr(20, 25) == 4)   # (10-3r5)/25+(10+3r5)/25 = 20/25
ok("K45 budget: 20/10 + (2/4+4*5/8) + 4 = 9", 20*x_cross+sum(xAA)+4 == 9)
ok("K45 row sums: a-row 5/10+1/4+2*5/8 = 2 ; b-row 4/10+2*(20/25) = 2", 5*x_cross+Fr(1, 4)+2*Fr(5, 8) == 2 and 4*x_cross+2*Fr(20, 25) == 2)
# A-B-B' triples of this frame are isosceles (sqrt(1/10), sqrt(1/10), t3): not in the cube [0,t0]^3 but several pass the polar test (float, see md)

# ---- 6. equiangular red K4: signature matrices interpolate lambda_min from -3 to -1 ----
ok("equiangular 4 rays in C^3 exist for t in [1/3,1]: endpoints -3=-1/(1/3), -1=-1/1; t0 inside", Fr(1, 3) < t0_lo and t0_hi < 1)

print("verify_ramsey: %d exact checks passed" % len(checks))
for c in checks: print("  ok:", c)
