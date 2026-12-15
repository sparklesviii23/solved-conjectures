"""Rank checks for Ma, Question 3. Use Python 3 without optimization.

All entries belong to the two-element field. Each integer encodes one
column with row 0 in the low bit. Addition is bitwise exclusive-or.
The action table is the dual example in Ma, Section 2.1.
"""

if not __debug__:
    raise RuntimeError("Run this check without -O.")

from itertools import combinations

rows = [
    ("b1", "0", "b3", "c1"),
    ("b2", "0", "b4", "c2"),
    ("0", "c1", "c6", "c4"),
    ("c5", "c2", "0", "c5"),
    ("c6", "c3", "0", "c6"),
    ("c1", "0", "c3", "0"),
    ("c2", "0", "c4", "0"),
    ("c3", "0", "c5", "0"),
    ("c4", "0", "c6", "0"),
] + [("0",) * 4] * 6
names = [a + str(i + 1) for a, n in [("a", 5), ("b", 4), ("c", 6)] for i in range(n)]
X, Y, Z, W = [
    [0 if name == "0" else 1 << names.index(name) for name in col] for col in zip(*rows)
]
ops = [X, Y, Z, W]


def mul(D, u):
    y = 0
    while u:
        l = u & -u
        y ^= D[l.bit_length() - 1]
        u ^= l
    return y


def comp(A, B):
    return [mul(A, v) for v in B]


def ker(D):
    """Reduce columns and return a basis of the kernel."""
    piv = {}
    null = []
    for i, c in enumerate(D):
        a, b = c, 1 << i
        while a:
            j = a.bit_length()
            if j not in piv:
                piv[j] = (a, b)
                break
            aa, bb = piv[j]
            a ^= aa
            b ^= bb
        else:
            null.append(b)
    return null


def rank(D):
    return len(D) - len(ker(D))


for x, y in combinations(ops, 2):
    assert comp(x, y) == comp(y, x)
assert comp(X, W) == comp(Y, Z)
assert all(not any(comp(a, comp(b, c))) for a in ops for b in ops for c in ops)


def blocks(pairs):
    """Stack two 15-row matrices for each block column."""
    return [a | b << 15 for A, B in pairs for a, b in zip(A, B)]


D1 = X + Z
D2 = blocks([(Z, X), (W, Y)])
D3 = blocks([(Y, X), (W, Z)])
assert all(not any(comp(a, b)) for a, b in [(D1, D2), (D2, D3), (D3, D2)])
assert [rank(D1), rank(D2), rank(D3)] == [10, 14, 16]
print("Restriction ranks:", [rank(a) for a in [D1, D2, D3]])
print(
    "Restriction homology:",
    15 - rank(D1),
    30 - rank(D1) - rank(D2),
    30 - rank(D2) - rank(D3),
)
zero = [0] * 15
for op in [Y, W]:
    assert rank(D1 + op) == 10
    assert rank(D2 + comp(blocks([(op, zero), (zero, op)]), ker(D1))) == 14
    print(
        "Annihilator checks:",
        rank(D1 + op),
        rank(D2 + comp(blocks([(op, zero), (zero, op)]), ker(D1))),
    )


def basis(i):
    return [
        (I, (i - len(I)) // 2)
        for r in range(5)
        if i >= r and (i - r) % 2 == 0
        for I in combinations(range(4), r)
    ]


def diff(i):
    """Columns of the Tate differential in homological degree i."""
    target = basis(i - 1)
    out = []
    for I, n in basis(i):
        for v in range(15):
            col = 0
            for j in I:
                col ^= ops[j][v] << (
                    15 * target.index((tuple(k for k in I if k != j), n))
                )
            if n:
                for j, q in [(0, 3), (2, 1)]:
                    if j not in I:
                        col ^= ops[q][v] << (
                            15 * target.index((tuple(sorted(I + (j,))), n - 1))
                        )
            out.append(col)
    return out


D = [diff(i) for i in range(6)]
assert all(not any(comp(D[i], D[i + 1])) for i in range(5))
dimensions = [len(d) for d in D]
ranks = [rank(d) for d in D]
assert dimensions == [15, 60, 105, 120, 120, 120]
assert ranks == [0, 10, 34, 54, 60, 60]
betti = [dimensions[i] - ranks[i] - ranks[i + 1] for i in range(5)]
assert betti == [5, 16, 17, 6, 0]
print("Tate ranks:", ranks)
print("Betti numbers:", betti)
print("Ranks with the Koszul summand:", [a + b for a, b in zip(betti, [1, 2, 1, 0, 0])])
