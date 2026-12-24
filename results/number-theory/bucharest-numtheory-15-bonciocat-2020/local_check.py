# local_check.py -- independent residue check of the congruence lemmas in answer.md.
# For a modulus M, a "quadruple mod M" is a multiset {a1..a4} of residues mod M with
# ai*aj + n a square mod M for all i<j.  Every D(n)-quadruple reduces to one, so a
# property of all quadruples mod M is a proved property of all D(n)-quadruples.
# Run: python -I local_check.py   (about a minute)
from itertools import combinations_with_replacement as cwr

def quads(n, M):
    sq = {(x * x) % M for x in range(M)}
    ok = [[((a * b + n) % M) in sq for b in range(M)] for a in range(M)]
    out = []
    for q in cwr(range(M), 4):
        a, b, c, d = q
        if ok[a][b] and ok[a][c] and ok[a][d] and ok[b][c] and ok[b][d] and ok[c][d]:
            out.append(q)
    return out

def v2(r, K):  # 2-adic valuation of a residue mod 2^K (K if r == 0)
    if r == 0: return K
    v = 0
    while r % 2 == 0: r //= 2; v += 1
    return v

def check(name, cond, Q):
    bad = [q for q in Q if not cond(q)]
    print(f"{name}: {len(Q)} quadruples mod M, violations {len(bad)}" + (f" e.g. {bad[0]}" if bad else ""))
    assert not bad

M = 64
# Theorem 1: n = 2 mod 4 -> nothing (sample n)
for n in (2, 6, -2, 10, 14, -6):
    Q = quads(n, M); print(f"n={n} mod {M}: {len(Q)} quadruples"); assert not Q
# Theorem 2: n = 12 mod 16 -> all even (sample n incl. -4, 12)
for n in (-4, 12, 28, -20, 44):
    check(f"n={n} all even", lambda q: all(x % 2 == 0 for x in q), quads(n, M))
# Theorem 3: n = 5 mod 8 -> all = 2 mod 4 (n=-3, 5)
for n in (-3, 5, 13, -11):
    check(f"n={n} all = 2 mod 4", lambda q: all(x % 4 == 2 for x in q), quads(n, M))
# Theorem 4: n = 3 mod 8 -> at most one even, it is = 2 mod 4; odd ones congruent mod 4
for n in (3, 11, -5):
    def c4(q):
        ev = [x for x in q if x % 2 == 0]; od = [x for x in q if x % 2]
        return len(ev) <= 1 and all(x % 4 == 2 for x in ev) and len({x % 4 for x in od}) <= 1
    check(f"n={n} <=1 even (=2 mod 4), odd congruent mod 4", c4, quads(n, M))
# Theorem 5: n = 8 -> >=3 odd, odd congruent mod 8, even one has v2 in {2,3}
for n in (8, 24, -8, 40):
    def c5(q):
        ev = [x for x in q if x % 2 == 0]; od = [x for x in q if x % 2]
        return len(od) >= 3 and len({x % 8 for x in od}) == 1 and all(v2(x, 6) in (2, 3) for x in ev)
    check(f"n={n} >=3 odd, odd congruent mod 8, even v2 in {{2,3}}", c5, quads(n, M))
# Theorem 6: n = 20 -> at most 2 odd; every even element = 4 mod 8
for n in (20,):
    def c6(q):
        od = [x for x in q if x % 2]; ev = [x for x in q if x % 2 == 0]
        return len(od) <= 2 and all(x % 8 == 4 for x in ev)
    check(f"n={n} <=2 odd, every even = 4 mod 8", c6, quads(n, M))
    Q = quads(n, M)
    pat = sorted({sum(x % 2 for x in q) for q in Q}); print(f"  n=20 numbers of odd elements occurring mod 64: {pat}")

# 3-adic and 5-adic lemmas
for n in (3, -3, 12):
    def c3(q):
        z = [x for x in q if x % 3 == 0]; nz = [x for x in q if x % 3]
        return len(z) <= 1 and all(x % 9 != 0 for x in z) and len({x % 3 for x in nz}) <= 1
    check(f"n={n} mod 27: <=1 element = 0 mod 3, none = 0 mod 9, rest congruent mod 3", c3, quads(n, 27))
for n in (5, 8, 20):
    check(f"n={n} mod 27: no element = 0 mod 3", lambda q: all(x % 3 for x in q), quads(n, 27))
for n in (5, 20):
    def c5b(q):
        z = [x for x in q if x % 5 == 0]; nz = [x for x in q if x % 5]
        cls = {min(x % 5, 5 - x % 5) for x in nz}
        return len(z) <= 1 and all(x % 25 for x in z) and len(cls) <= 1
    check(f"n={n} mod 25: <=1 element = 0 mod 5, none = 0 mod 25, rest in one class +-r", c5b, quads(n, 25))

# Theorem 7 (no congruence obstruction): u^2 + n = v^2 with u >= 1
for n, u in ((-4, 2), (-3, 2), (-1, 1), (3, 1), (5, 2), (8, 1), (12, 2), (20, 4)):
    import math
    v = math.isqrt(u * u + n); assert v * v == u * u + n
    for Mod in (64, 27, 25, 1001):
        assert all(((u + i * Mod) * (u + j * Mod) + n) % Mod == (v * v) % Mod for i in range(4) for j in range(4))
    print(f"n={n}: u={u}, u^2+n={v}^2; a_i = u + i*M is a quadruple mod every M")
print("ALL LOCAL CHECKS PASSED")
