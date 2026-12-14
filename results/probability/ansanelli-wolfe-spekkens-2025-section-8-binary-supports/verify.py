"""Enumerate supports for G and independently check the seven-event example."""
from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O.")
bits = (0, 1)
pairs = list(product(bits, repeat=2))
events = list(product(bits, repeat=4))  # B,A,C,D
flag = {e: 1 << k for k, e in enumerate(events)}


def table_supports():
    # A V type is the C-response pair. For a fixed U, enumerate
    # B as a function of V, A as a function of B, and D of (A,C).
    all_masks = set()
    for mask in range(1, 16):
        V = [v for k, v in enumerate(pairs) if mask >> k & 1]
        rows = set()
        for B in product(bits, repeat=len(V)):
            for A in pairs:
                for D in product(bits, repeat=4):
                    m = 0
                    for v, b in zip(V, B):
                        a, c = A[b], v[b]
                        m |= flag[b, a, c, D[2*a+c]]
                    rows.add(m)
        unions = {0}
        for r in rows:
            unions |= {s | r for s in unions}
        all_masks.update(unions - {0})
    return all_masks


def criterion(s):
    layers = [{(a, c, d) for b, a, c, d in s if b == k} for k in bits]
    if not all(layers):
        pairs_ac = {(a, c) for b, a, c, d in s}
        return len(pairs_ac) == len({a for a, _ in pairs_ac})*len({c for _, c in pairs_ac})
    layers.sort(key=lambda t: len({c for a, c, d in t}))
    small, large = layers
    cs = {c for a, c, d in small}
    if len(cs) == len({c for a, c, d in large}):
        return True
    for a, c, d in large:
        if any(a == x and c != y for x, y, _ in large):
            continue
        if not any((a, c) != (x, y) or d == t for x, y, t in small):
            return False
    return True


actual = table_supports()
for m in range(1, 1 << 16):
    s = [e for i, e in enumerate(events) if m >> i & 1]
    assert criterion(s) == (m in actual), s
print("65,535 nonempty supports tested.", len(actual), "realizable in G.")

counts = Counter()
for u, v, w in product(bits, repeat=3):
    b = 1-u*v
    a = u
    c = w if b == 0 else 1-v*w
    counts[b, a, c, w] += 7 if w else 1
assert sum(counts.values()) == 32
assert sum(flag[e] for e in counts) in actual
assert counts[1, 1, 1, 0] > 0
assert all(a == 1 and c == d for b, a, c, d in counts if b == 0)
assert all(c == 1 for b, a, c, d in counts if a == b == 1)
left = counts[0, 1, 0, 0]*32
right = counts[1, 0, 0, 1]*sum(n for (b, a, c, d), n in counts.items() if b == a == 1)
assert (left, right) == (32, 56)
print("Law of H in units of 1/32:", sorted(counts.items()))
print("Required inequality on the common support fails, 32 < 56.")
