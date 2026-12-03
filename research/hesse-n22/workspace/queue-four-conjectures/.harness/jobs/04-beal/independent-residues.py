"""Independent re-derivation: A^5 + 2^h = C^3 (A, C odd) has no solution for
h mod 15 in {2,4,7,8,11,13,14}.  Shares no code with residue_classes.py.

Setup (written argument, see second-generator-and-disk.md section 5):
  theta^3 = 2, O = Z[theta] (class number 1), units = +-eta^n, eta = theta - 1.
  h = 3k + r, r in {1,2}.  C^3 - (2^k theta^r)^3 = A^5.  3 does not divide A (cubes
  mod 9 are 0,+-1 while 2^h = +-1 mod 9 forces 3 | h), C is odd, so the two factors
  are coprime and C - 2^k theta^r = eta^i gamma^5, i in 0..4, gamma in O.
  Write h = h0 + 15j, k = k0 + 5j; at odd moduli divide by 2^(5j):
      C' - 2^k0 theta^r = eta^i gamma'^5   (mod 25 and mod 31).
  A pair (h0, i) is excluded if no C' works at 25 or no C' works at 31.
"""
from itertools import product

def tmul(x, y, m):
    """(a0+a1 t+a2 t^2)(b0+...) with t^3 = 2, mod m."""
    a0, a1, a2 = x; b0, b1, b2 = y
    c0 = a0 * b0 + 2 * (a1 * b2 + a2 * b1)
    c1 = a0 * b1 + a1 * b0 + 2 * a2 * b2
    c2 = a0 * b2 + a1 * b1 + a2 * b0
    return (c0 % m, c1 % m, c2 % m)

def tpow(x, n, m):
    r = (1, 0, 0)
    while n:
        if n & 1:
            r = tmul(r, x, m)
        x = tmul(x, x, m); n >>= 1
    return r

ETA = (-1, 1, 0)

# sanity: class number 1 (Minkowski bound < 3, (theta) prime of norm 2), eta a unit, not a 5th power
assert tmul(ETA, (1, 1, 1), 10 ** 9) == (1, 0, 0)          # (theta-1)(1+theta+theta^2) = 1
assert pow((4 - 1) % 31, 30 // 5, 31) != 1                  # eta(4) = 3 not a 5th power mod 31

# fifth powers mod 25 depend only on gamma mod 5
FIFTH25 = {tpow(g, 5, 25) for g in product(range(5), repeat=3)}
assert all(tpow(g, 5, 25) in FIFTH25 for g in product(range(0, 25, 7), repeat=3))

def survivors_mod25(h0, i):
    k0, r = divmod(h0, 3)
    tw = tpow(ETA, i, 25)
    want = [0, 0, 0]
    want[r] = (-pow(2, k0, 25)) % 25
    cs = set()
    for g5 in FIFTH25:
        c0, c1, c2 = tmul(tw, g5, 25)
        if (c1, c2) == (want[1], want[2]):
            cs.add(c0)
    return sorted(cs)

ROOTS31 = [a for a in range(31) if pow(a, 3, 31) == 2]
FIFTH31 = {pow(x, 5, 31) for x in range(31)}
assert len(ROOTS31) == 3 and len(FIFTH31) == 7

def survivors_mod31(h0, i):
    k0, r = divmod(h0, 3)
    out = []
    for c in range(31):
        ok = True
        for a in ROOTS31:
            lhs = (c - pow(2, k0, 31) * pow(a, r, 31)) % 31
            tw = pow(a - 1, i, 31)
            # lhs must be tw * (fifth power)
            if not any((tw * x5 - lhs) % 31 == 0 for x5 in FIFTH31):
                ok = False
                break
        if ok:
            out.append(c)
    return out

table = {}
for h0 in range(1, 15):
    if h0 % 3 == 0:
        continue
    for i in range(5):
        s25, s31 = survivors_mod25(h0, i), survivors_mod31(h0, i)
        table[(h0, i)] = (s25, s31)
surv = {key: v for key, v in table.items() if v[0] and v[1]}
for h0 in sorted({k[0] for k in table}):
    row = ", ".join(f"i={i}: 25->{table[(h0, i)][0] or '-'} 31->{table[(h0, i)][1] or '-'}" for i in range(5))
    print(f"h0={h0:2d}: {row}")
print("surviving (h0, i):", sorted(surv))
left = sorted({h0 for h0, _ in surv if h0 % 5})
print("residues h mod 15 with 3,5 not dividing h that survive:", left)
assert left == [1]
