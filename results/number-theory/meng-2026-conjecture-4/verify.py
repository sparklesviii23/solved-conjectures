"""Check all residues of the five generators, with repetitions."""

from itertools import combinations_with_replacement
from math import comb, lcm


def subsums(entries, modulus):
    return {
        sum(x for i, x in enumerate(entries) if mask & (1 << i)) % modulus
        for mask in range(1, 1 << len(entries))
    }


forbidden = {0, 4, 12}
checked = 0
for entries in combinations_with_replacement(range(16), 5):
    assert subsums(entries, 16) & forbidden, entries
    checked += 1
assert checked == comb(20, 5)
print(f"Five-entry multisets modulo 16 checked: {checked}")

allowed = {x for x in range(80) if x % 16 not in forbidden}
assert len(allowed) == 65 > 64 == 80 * 4 // 5
assert all(any(j * x % 80 not in allowed for j in range(1, 5)) for x in range(80))
print("Modulo 80: 65 allowed residues, bound 64, all 80 diagonal tests passed.")

tested = 0
for d in range(5, 10001):
    t = d // 5
    if 3 * d >= 16 * t:
        assert d % 5 and d < 65
        continue
    n = lcm(d, 16 * t)
    assert n % d == 0 and n % (16 * t) == 0
    assert n - 3 * (n // (16 * t)) > n - n // d
    assert d - 4 * t >= t
    tested += 1
print(f"Admissible dimensions through 10000 checked: {tested}")
